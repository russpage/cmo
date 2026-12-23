#!/usr/bin/env python3
"""Local ARPAbet coverage, MFA alignment import, and budgeted supplemental prompts."""
import argparse
import collections
import json
import math
import re
import subprocess
from pathlib import Path

PHONES = frozenset('AA AE AH AO AW AY B CH D DH EH ER EY F G HH IH IY JH K L M N NG OW OY P R S SH T TH UH UW V W Y Z ZH'.split())
BREAKS = {'', 'sil', 'sp', 'spn', '<unk>', '<eps>'}
WORD = re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)*")
ROOT = Path(__file__).resolve().parents[1]


def normalized(phone, merges):
    phone = re.sub(r'[012]$', '', phone.upper())
    if phone not in PHONES:
        raise ValueError(f'Unexpected phone {phone!r}; use an ARPAbet model/dictionary')
    return merges.get(phone, phone)


def load_merges(path):
    if not path:
        return {}
    mapping = json.loads(Path(path).read_text())
    if not isinstance(mapping, dict) or any(k not in PHONES or v not in PHONES for k, v in mapping.items()):
        raise ValueError('Accent map must map canonical ARPAbet phones to canonical phones')
    if any(mapping.get(v, v) != v for v in mapping.values()):
        raise ValueError('Accent mappings must be direct and idempotent')
    return mapping


def load_lexicon(path=None):
    if path is None:
        try:
            import cmudict
        except ImportError as exc:
            raise ValueError('Install cmudict or provide --lexicon PATH') from exc
        return cmudict.dict()
    result = collections.defaultdict(list)
    for line in Path(path).read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line or line.startswith(('#', ';;;')):
            continue
        word, *phones = line.split()
        if not phones:
            raise ValueError(f'Empty pronunciation for {word}')
        result[re.sub(r'\(\d+\)$', '', word.lower())].append(phones)
    return result


def speech_lines(text):
    # Remove Markdown headings, bracketed stage directions, and blank lines.
    text = re.sub(r'\[[^\]]*\]', '', text)
    text = '\n'.join(line for line in text.splitlines() if not line.lstrip().startswith('#'))
    return [s.strip() for s in re.split(r'[.!?;\n]+', text) if WORD.search(s)]


def predict(text, lexicon, merges=None):
    """First listed pronunciation per word; never bridge unknown words or sentence breaks."""
    merges = merges or {}
    segments, unknown = [], collections.Counter()
    for sentence in speech_lines(text):
        current = []
        for word in WORD.findall(sentence.lower().replace('’', "'")):
            variants = lexicon.get(word)
            if not variants:
                unknown[word] += 1
                if current:
                    segments.append(current)
                    current = []
            else:
                current.extend(normalized(p, merges) for p in variants[0])
        if current:
            segments.append(current)
    return segments, dict(unknown)


def counts(segments):
    return {n: collections.Counter(tuple(s[i:i+n]) for s in segments for i in range(len(s)-n+1)) for n in (1, 2, 3)}


def target_counts(text, lexicon, merges):
    segs, unknown = predict(text, lexicon, merges)
    if unknown:
        raise ValueError(f'Target contains unknown words: {unknown}')
    targets = counts(segs)
    targets[1].update({(normalized(p, merges),): 0 for p in PHONES})
    return targets


def report(observed, targets):
    result = {}
    for n, label in [(1, 'phonemes'), (2, 'diphones'), (3, 'triphones')]:
        target, seen = set(targets[n]), set(observed[n])
        result[label] = {'covered': len(target & seen), 'target': len(target),
                         'unique_observed': len(seen), 'percent': round(100*len(target & seen)/len(target), 2) if target else None,
                         'missing': [' '.join(x) for x in sorted(target-seen)]}
    return result


def textgrid_segments(path, merges=None, tier='phones'):
    """Read MFA long TextGrid interval tier; split at silence, unknown phones, and gaps."""
    merges = merges or {}
    raw = Path(path).read_text(encoding='utf-8-sig')
    blocks = re.split(r'^\s*item \[\d+\]:\s*$', raw, flags=re.M)
    matching = [b for b in blocks[1:] if re.search(r'^\s*name\s*=\s*"'+re.escape(tier)+r'"\s*$', b, re.M)]
    if len(matching) != 1:
        raise ValueError(f'Expected exactly one interval tier named {tier!r} in {path}')
    block = matching[0]
    if not re.search(r'^\s*class\s*=\s*"IntervalTier"\s*$', block, re.M):
        raise ValueError('Phone tier is not an IntervalTier')
    intervals = re.split(r'^\s*intervals \[\d+\]:\s*$', block, flags=re.M)[1:]
    if not intervals:
        raise ValueError('No intervals in phone tier')
    segments, current, last = [], [], None
    excluded = collections.Counter()
    for interval in intervals:
        match = re.search(r'xmin\s*=\s*([^\s]+)\s+xmax\s*=\s*([^\s]+)\s+text\s*=\s*"([^"]*)"', interval)
        if not match:
            raise ValueError('Invalid TextGrid interval')
        start, end = map(float, match.group(1, 2))
        label = match[3].strip()
        if not all(map(math.isfinite, (start, end))) or start < 0 or end <= start or (last is not None and start < last-1e-6):
            raise ValueError('Invalid or overlapping TextGrid timestamps')
        if label.lower() in BREAKS or (last is not None and start-last > 0.02):
            if current:
                segments.append(current)
                current = []
        if label.lower() in BREAKS:
            excluded[label or '(blank)'] += 1
        else:
            current.append(normalized(label, merges))
        last = end
    if current:
        segments.append(current)
    if not segments:
        raise ValueError('No aligned speech phones')
    return segments, dict(excluded)


def adaptive(observed, targets, candidates, lexicon, merges, budget):
    """Greedy weighted marginal target coverage per estimated spoken word."""
    remaining = {n: set(targets[n])-set(observed[n]) for n in (1, 2, 3)}
    pool = []
    for sentence in candidates:
        segs, unknown = predict(sentence, lexicon, merges)
        if unknown:
            continue
        cost = len(WORD.findall(sentence))
        if cost:
            pool.append((sentence, cost, counts(segs)))
    chosen = []
    while pool and budget > 0:
        options = []
        for i, (sentence, cost, c) in enumerate(pool):
            if cost <= budget:
                hits = {n: remaining[n] & set(c[n]) for n in (1, 2, 3)}
                gain = sum(len(hits[n])*{1: 12, 2: 3, 3: 1}[n] for n in hits)
                options.append((gain/cost, gain, -i, hits))
        if not options:
            break
        _, gain, neg_i, hits = max(options, key=lambda x: x[:3])
        if not gain:
            break
        sentence, cost, _ = pool.pop(-neg_i)
        chosen.append({'text': sentence, 'words': cost, 'predicted_new': {str(n): [' '.join(x) for x in sorted(hits[n])] for n in hits}})
        for n in hits:
            remaining[n] -= hits[n]
        budget -= cost
    return chosen


def align_one(audio, transcript, dictionary, model, output):
    """Run user-installed MFA 3.x locally; never download or upload voice data."""
    if not Path(audio).is_file() or not Path(transcript).is_file():
        raise ValueError('Audio and verbatim plain-text transcript must both exist')
    output = Path(output)
    if output.suffix.lower() != '.textgrid' or output.exists():
        raise ValueError('Choose a new .TextGrid output path')
    output.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(['mfa', 'align_one', str(audio), str(transcript), dictionary, model, str(output), '--output_format', 'long_textgrid'], check=True)
    textgrid_segments(output)  # fail loudly on unusable output


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='command', required=True)
    for mode in ('predict', 'observed', 'adapt'):
        q = sub.add_parser(mode)
        q.add_argument('--lexicon', type=Path)
        q.add_argument('--merges', type=Path)
        q.add_argument('--target', type=Path, default=ROOT/'phonetics/target.txt')
        q.add_argument('--tier', default='phones')
        if mode == 'predict':
            q.add_argument('text', type=Path)
        else:
            q.add_argument('grids', type=Path, nargs='+')
        if mode == 'adapt':
            q.add_argument('--candidates', type=Path, default=ROOT/'phonetics/candidates.txt')
            q.add_argument('--budget', type=int, default=80)
    q = sub.add_parser('align')
    q.add_argument('audio'); q.add_argument('transcript'); q.add_argument('output')
    q.add_argument('--dictionary', default='english_us_arpa'); q.add_argument('--model', default='english_us_arpa')
    a = p.parse_args()
    try:
        if a.command == 'align':
            align_one(a.audio, a.transcript, a.dictionary, a.model, a.output)
            return
        lex = load_lexicon(a.lexicon)
        merges = load_merges(a.merges)
        targets = target_counts(a.target.read_text(encoding='utf-8'), lex, merges)
        if a.command == 'predict':
            segs, unknown = predict(a.text.read_text(encoding='utf-8'), lex, merges)
            result = {'evidence': 'dictionary_prediction', 'unknown_words': unknown}
        else:
            segs, excluded = [], collections.Counter()
            for grid in a.grids:
                s, e = textgrid_segments(grid, merges, a.tier)
                segs.extend(s); excluded.update(e)
            result = {'evidence': 'forced_alignment_estimate', 'excluded_intervals': dict(excluded)}
        result['coverage'] = report(counts(segs), targets)
        result['accent_merges'] = merges
        if a.command == 'adapt':
            if a.budget < 0:
                raise ValueError('Budget must be nonnegative')
            result['supplemental_prompts'] = adaptive(counts(segs), targets, speech_lines(a.candidates.read_text(encoding='utf-8')), lex, merges, a.budget)
        print(json.dumps(result, indent=2))
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        p.error(str(exc))


if __name__ == '__main__':
    main()
