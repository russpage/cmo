# Evaluation protocol

**Goal:** compare naturalness, intelligibility, accent retention and perceived resemblance without overclaiming identity equivalence.

1. Obtain informed consent from the speaker and listeners.
2. Reserve unseen test sentences **before** training. Include questions, declarations, emotionally neutral and warm passages, uncommon words and speaker-specific accent contrasts.
3. Record natural versions from the speaker and generate the same sentences from the model where feasible.
4. Normalize volume for comparisons; randomize order; hide file names and which clips are real.
5. Ask listeners for separate 1–5 ratings of naturalness, intelligibility, resemblance and accent fit, with open-ended error notes.
6. Report sample counts and spread of scores; avoid claims of perfect reproduction or a single "voice accuracy %" score.
7. To test VoicePrint against generic reading, compare same-length recordings with equal audio quality, similar model settings and blinded evaluators.
8. Target missing observed sound patterns or unsuccessful styles in later recordings, with renewed speaker consent.

## Computational benchmark

Run `python tools/benchmark.py --budget 80` from the VoicePrint directory after installing `requirements.txt`. It compares the same master passage plus a fixed-budget greedy supplement versus first-fit candidate order, on the explicit optimization target and a separate held-out reference passage. Both methods use the same candidate pool and maximum word budget; actual added words are reported (they may differ). The held-out passage is not used by the selector. This is a deterministic **dictionary-based coverage** benchmark, not a test of speaker likeness. Report counts for all three n-gram sizes, OOVs, budget/actual words, dictionary/model versions, and any accent mapping. The target corpus defines the denominator; never report a percent of all theoretically possible sequences.

## Acoustic and perceptual benchmark (proposed; not yet run)

Randomize consenting speakers across collection orders in a within-speaker design. Record equal **actual usable speech duration** with matched mic/room, matched platform configuration, and separate held-out neutral, question and expressive passages. Compare VoicePrint against ordinary reading and natural speech; optionally add Harvard or CMU Arctic passages under applicable licenses. For each speaker, compare estimated aligned phones/transition coverage, OOV/unaligned shares, speech duration and listening ratings. Audit a sample of phone boundaries and labels manually; mark disputed tokens missing or uncertain. Use repeated blinded paired comparisons with familiar and unfamiliar raters; report paired effect sizes and uncertainty intervals, separate speaker-level scores, and the fraction of failures. Pre-register primary outcomes and do not tune prompts on the held-out sentences. No claim of better synthesis or exhaustive individual accent coverage follows from the computational benchmark. Perceptual similarity does not establish consent or identity.

## v0.2 reference results (CMUdict 1.1.1, 80-word maximum)

| Condition | Added words | Target diphones | Target triphones | Held-out diphones | Held-out triphones |
|---|---:|---:|---:|---:|---:|
| Master | 0 | 159/209 (76.08%) | 87/266 (32.71%) | 133/171 (77.78%) | 78/224 (34.82%) |
| First fit | 78 | 197/209 (94.26%) | 229/266 (86.09%) | 137/171 (80.12%) | 89/224 (39.73%) |
| Greedy | 80 | 205/209 (98.09%) | 246/266 (92.48%) | 139/171 (81.29%) | 88/224 (39.29%) |

All three cover 39/39 canonical phone categories. The greedy method wins on its optimization reference, but not on held-out triphones; it does not demonstrate superior generalization. The candidate pool overlaps the optimization reference by design. A larger independent reference corpus and real speaker experiment are necessary to establish robust gains.
