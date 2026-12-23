# VoicePrint

**An open-source AI skill for recording a consenting speaker's natural voice**, with scripts, conversational prompts, accent checks and local recording diagnostics. Designed for use with ElevenLabs and other authorized voice synthesis platforms.

**Status: v0.2.** Dictionary-based phoneme coverage, local MFA forced-alignment integration, adaptive prompts and benchmarking. No guaranteed resemblance or automatic voice-model training.

## Use with ElevenLabs

Get started with ElevenLabs: https://try.elevenlabs.io/lf9bxqek7yjy

**Affiliate disclosure:** I may earn a commission from qualifying purchases made through this link. VoicePrint is platform-independent; you can use another authorized voice synthesis provider instead.

See `adapters/elevenlabs.md` for setup and recording guidance.

## How someone uses it

1. Download this folder, or point an AI assistant that supports skills to `SKILL.md`. Ask: "Use VoicePrint to prepare a 10-minute American English recording session for my own voice."
2. Choose a mode: **minimal** (~3 min), **standard** (~10 min), **professional** (30–60 min) or **archival** (2+ hours). Times are collection targets, not provider guarantees.
3. Follow the recording setup below. Record the master script in `scripts/american-english.md` in your everyday voice.
4. For standard or longer sessions, speak freely using `prompts/unscripted.md`, then add any applicable `accents/en-US.md` probes.
5. Play back the full recording on headphones. Check for pops, echoes, interruptions, clipping and inconsistent microphone distance.
6. If using an uncompressed WAV, run the local diagnostics below, and re-record any bad passages.
7. Keep an **original private copy** of the recording. Upload a separate copy only to a synthesis provider that supports your purpose and after understanding its consent requirements. Listen to the resulting voice on **unseen** text and gather targeted supplemental audio if needed.

## Equipment checklist

**Good enough:** a quiet, carpeted or soft-furnished bedroom or closet; a decent phone or USB microphone; a stable holder; headphones for review; a voice recorder able to export WAV. You do **not** need a professional studio.

**Better:** a reliable cardioid USB/XLR microphone with a stand/pop filter, acoustic treatment, and uncompressed mono PCM recording. Record at 44.1 or 48 kHz and 16- or 24-bit *when supported*, while following the provider's current upload specifications. Keep a consistent 6–8 inch (15–20 cm) mouth-to-mic distance if appropriate for your mic, speak slightly off-axis to reduce plosives, and maintain a comfortable input level with headroom.

**Avoid:** fans, air conditioning, traffic, TV, background music, hard reflective rooms, automatic gain pumping, aggressive denoising, echo cancellation or heavy compression. Do not change microphones halfway through a session.

**Read naturally.** Accent, habitual pauses, contractions, laughter and spontaneous storytelling are valuable. Do not put on an announcer voice.

## Local quality checks (Python 3.10+; standard library)

```sh
python skills/voiceprint/tools/recording_check.py /private/path/speaker.wav
python skills/voiceprint/tools/text_inventory.py skills/voiceprint/scripts/american-english.md
python -m unittest discover -s skills/voiceprint/tests -v
```

The recording checker handles uncompressed integer PCM WAV audio, identifies sample clipping, RMS level, peak level, duration and approximate quiet-sample fraction. It does not certify room quality, speech intelligibility or voice likeness. The text tool counts orthographic probes, **not** phonemes or triphones.

## Privacy, rights and accuracy

Only record and clone voices with explicit informed permission; avoid deceptive impersonation. Never commit speaker recordings, biometric material, consent documents bearing personal data, transcripts containing secrets or API keys to a public repo. MIT covers the code/text, not ownership of a person's voice. See `consent/TEMPLATE.md`.

## Phonetic validation and adaptive recording

Install the pinned dictionary and run the predictor from this directory:

```sh
python -m pip install -r requirements.txt
python tools/phonetic_coverage.py predict scripts/american-english.md
python tools/benchmark.py --budget 80
```

The master script's predicted inventory covers all 39 canonical stress-stripped ARPAbet categories in CMUdict 1.1.1. It does not cover every transition, every English accent or the speaker's actual pronunciation. To align real audio locally with optional Montreal Forced Aligner and select a short supplemental script, follow `phonetics/README.md`. To test whether this improves voice synthesis, follow `evaluation/PROTOCOL.md`.

Python tests cover dictionary coverage, accent mapping, alignment parsing, adapter invocation (mocked), prompt selection, and the original audio diagnostics. Acoustic-model inference requires MFA and consented audio; not included in the test suite.
