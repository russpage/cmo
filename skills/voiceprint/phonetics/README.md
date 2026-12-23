# Phonetics and adaptive loop (v0.2)

## Installation and quick use

From this folder's parent (the VoicePrint directory), run:

```sh
python -m pip install -r requirements.txt
python tools/phonetic_coverage.py predict scripts/american-english.md
```

This uses CMUdict 1.1.1 (https://pypi.org/project/cmudict/). It strips lexical stress digits and uses the first listed pronunciation for each word. A custom CMU-format dictionary (`WORD PHONE1 PHONE2 ...`, optional `WORD(2)` variants) is supported via `--lexicon`. Unknown words are reported, never guessed or bridged. Stage directions in brackets and Markdown headings are excluded; provide plain spoken text for other inputs. Treat numbers as spoken words. The inventory is 39 canonical ARPAbet categories; diphones and triphones are contiguous sequences defined by the explicit `target.txt` corpus, not the theoretical Cartesian product. Text segments break at sentence/line boundaries and OOV tokens; within a sentence they include cross-word sequences. Coverage is unique target items seen / unique target items, not a likelihood or voice similarity score. Other sequences may also be observed.

## Align real recordings locally

Install Montreal Forced Aligner 3.x using its documented environment setup, and obtain the matching US ARPAbet model and dictionary. MFA is optional and **not** installed by requirements.txt. See https://montreal-forced-aligner.readthedocs.io/en/stable/user_guide/workflows/alignment.html and https://montreal-forced-aligner.readthedocs.io/en/latest/first_steps/.

```sh
mfa model download dictionary english_us_arpa
mfa model download acoustic english_us_arpa
python tools/phonetic_coverage.py align /private/clip.wav /private/clip.txt /private/clip.TextGrid
python tools/phonetic_coverage.py observed /private/clip.TextGrid
python tools/phonetic_coverage.py adapt /private/clip.TextGrid --budget 80
```

Use a verbatim transcript of what the consenting speaker actually said (including corrected words, not instructions), preferably split into short utterances; align each pair separately. The wrapper invokes `mfa align_one` locally with the chosen dictionary and acoustic model. Existing MFA long-format TextGrids can also be imported directly, including multiple files in one command. Select an alternate phone tier with `--tier 'speaker - phones'`. The wrapper expects one `phones` interval tier with ARPAbet labels. Audio or transcript is never uploaded. Choose compatible local models via `--dictionary` and `--model` when needed. Review the alignment against the audio; if transcript or model mismatches, do not count that result. MFA infers phones conditional on transcript and dictionary; it is not unconstrained phonetic recognition and may impose a pronunciation despite audible variations. Silence, unknown intervals and timestamp gaps greater than 20 ms break sequences; invalid/overlapping times or non-ARPAbet labels fail rather than silently count. Use short files so sentence-boundary treatment is comparable to text predictions.

## Accent-aware accounting

Select an appropriate compatible acoustic model/dictionary and explicitly verify local contrasts with `accents/en-US.md`. To represent a self-reported, audibly verified merger, supply a JSON mapping file to `predict`, `observed`, or `adapt`. For instance, `{"AO":"AA"}` collapses the cot/caught distinction in both target and evidence. This is an optional reporting choice, not accent detection, a recommendation to change speech, or a claim that this merger applies to all contexts. Context-dependent phenomena (pin/pen, flapping, vowel shifts, stress patterns) are not adequately represented by global mappings; use a suitable lexicon/model and manual review. For speaker-specific pronunciations provide a custom dictionary with first-listed variants reflecting that speaker. The MFA model vocabulary and prediction lexicon must be compatible; v0.2 does not convert IPA or verify the model acoustically. Keep an unmerged report for comparison.

## Supplemental prompts

`adapt` greedily selects natural existing candidate sentences by weighted new target coverage per word (phoneme 12, diphone 3, triphone 1), with a word-budget cap. It returns estimated new items for each prompt, subtracting previously selected items. The library of candidates is editable via `--candidates` (one spoken sentence per line); candidates with unknown words are skipped. It cannot guarantee a prompt's speaker realization. After recording selected prompts, align the new audio and rerun against **all** accepted TextGrids. Listen for cadence, pronunciation and affect; stop when incremental gains are small or the speaker wishes to stop. Never force a pronunciation or a different accent merely to reach 100%.

Keep recordings, transcripts, alignments, consent and reports private, outside the repository. MFA may store intermediate files in its own local cache; manage those under the same retention policy.
