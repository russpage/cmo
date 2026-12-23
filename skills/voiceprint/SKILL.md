---
name: voiceprint
description: Guide authorized voice capture for ElevenLabs or other speech models, combining natural scripts, spontaneous prompts, accent contrasts and local quality checks.
---

# VoicePrint

VoicePrint helps people record their own voice, or that of an explicitly consenting speaker, for faithful voice synthesis and preservation. The goal is to capture timbre, pronunciation, prosody, idiolect and emotional variability. **No one-page passage guarantees an indistinguishable voice.**

## Workflow

1. Confirm informed speaker consent and the allowed use. Never facilitate covert impersonation.
2. Determine language, dialect, target voice platform, mic/setup and duration. Default: American English, 10 minutes.
3. Choose: minimal (~3 min, script); standard (~10 min, script plus spontaneous conversation); professional (~30–60 min, broader natural samples); archival (2+ hours, original recordings preserved).
4. Give the speaker `scripts/american-english.md` and instruct them to speak naturally, including local accent, pauses and contractions. The bracketed instructions should not be spoken.
5. Record spontaneous tasks from `prompts/unscripted.md`. Don't force emotional performance or private disclosures.
6. Optionally use `accents/en-US.md` for diagnostic contrasts. Never teach the speaker to replace natural pronunciation.
7. Record in a quiet, non-reverberant room at consistent mic position and gain. Prefer unprocessed PCM WAV; follow current provider upload specifications.
8. Run `tools/recording_check.py` on the WAV. Diagnose clipping, duration, RMS and silence fraction. This is not a fidelity score.
9. Run `tools/text_inventory.py` for script word counts and orthographic probes if useful. It does **not** measure phoneme coverage.
10. Assess recordings by listening and, where possible, reserve unseen sentences for a blind naturalness/resemblance test (see `evaluation/PROTOCOL.md`).
11. Upload the recordings privately to a provider that permits the intended cloning use, following its current requirements. Do not place voice data or access tokens on GitHub.
12. Keep the speaker's original audio separately and retain a documented withdrawal/deletion process.

## Output to user

Provide the recording plan, script, spontaneous prompts, equipment/room checklist, likely limitations and optional follow-up segments. Never imply that the person's full emotional range or all American English phonemes have been conclusively captured from one reading.

## Reference files

- `README.md`: quick start
- `scripts/american-english.md`: master script
- `prompts/unscripted.md`: natural-speech session
- `accents/en-US.md`: accent checks
- `adapters/elevenlabs.md`: provider considerations
- `evaluation/PROTOCOL.md`: evaluation
- `consent/TEMPLATE.md`: consent checklist
