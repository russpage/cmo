#!/usr/bin/env python3
"""Reproducible text-only benchmark; not a voice-similarity experiment."""
import argparse
import json
from pathlib import Path
import phonetic_coverage as pc


def run(budget):
    root = pc.ROOT
    lex = pc.load_lexicon()
    master, unknown = pc.predict((root/'scripts/american-english.md').read_text(), lex)
    if unknown:
        raise ValueError(f'Master OOV: {unknown}')
    target = pc.target_counts((root/'phonetics/target.txt').read_text(), lex, {})
    heldout = pc.target_counts((root/'evaluation/heldout.txt').read_text(), lex, {})
    candidates = pc.speech_lines((root/'phonetics/candidates.txt').read_text())
    chosen = pc.adaptive(pc.counts(master), target, candidates, lex, {}, budget)
    greedy = [x['text'] for x in chosen]
    baseline, remaining = [], budget
    for line in candidates:
        words = len(pc.WORD.findall(line))
        if words <= remaining:
            baseline.append(line)
            remaining -= words
    def summarize(lines):
        extra, oov = pc.predict('\n'.join(lines), lex)
        if oov:
            raise ValueError(f'Candidate OOV: {oov}')
        c = pc.counts(master+extra)
        def compact(r):
            return {k:{x:v[x] for x in ('covered','target','percent')} for k,v in r.items()}
        return {'added_words':sum(len(pc.WORD.findall(line)) for line in lines),
                'optimization_target':compact(pc.report(c,target)), 'heldout_target':compact(pc.report(c,heldout))}
    return {'evidence':'dictionary_prediction_only', 'budget_words':budget, 'master':summarize([]),
            'first_fit':summarize(baseline), 'greedy':summarize(greedy)}


if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--budget',type=int,default=80); a=p.parse_args()
    if a.budget < 0: p.error('Budget must be nonnegative')
    print(json.dumps(run(a.budget),indent=2))
