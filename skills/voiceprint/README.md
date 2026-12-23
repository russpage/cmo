# VoicePrint

**Know what to record before you clone a voice.**

What should you actually say when you sit down to record a voice sample for AI? VoicePrint gives you a ready-to-read script, prompts for natural conversation, and optional tools to check recorded speech and choose the next lines to read. It's an open-source recording skill for your own voice or a consenting speaker, not a voice-cloning engine.

The American English master script covers all 39 canonical stress-stripped ARPAbet phone categories in CMUdict 1.1.1 (dictionary prediction, not a guarantee of actual pronunciation). Optional local alignment estimates which sounds occurred in a recording and selects supplemental sentences for missing target sequences. Improved clone resemblance has not yet been demonstrated.

## Use with ElevenLabs

Get started with ElevenLabs: https://try.elevenlabs.io/lf9bxqek7yjy

**Affiliate disclosure:** I may earn a commission from qualifying purchases made through this link. VoicePrint is platform-independent; you can use another authorized voice synthesis provider instead.

See `adapters/elevenlabs.md` for setup and recording guidance.

## Guided session with your AI assistant

Give the assistant `SKILL.md` and the referenced resources. Ask it to guide you through the process one step at a time. It should help you choose a recording mode, check your setup, offer to open the appropriate recording tool, present the exact reading passage, check playback, and guide you through testing the result. If it cannot open websites or analyze audio, it will provide links and manual checks instead. You can also follow the manual path below.

## Quick start — no code required

1. Open [the recording script](scripts/american-english.md) in your browser.
2. Use a phone recorder, a desktop recording app such as Audacity or GarageBand, or a dedicated audio recorder. Record in a quiet room, in your natural voice.
3. Read the script, then spend a few minutes answering the [conversation prompts](prompts/unscripted.md) if the intended voice style and provider support that approach.
4. Listen to the recording, and keep a private original. Upload a compatible copy to your chosen authorized voice synthesis platform.

### Use it with an AI assistant

Use the [skill instructions](SKILL.md) and referenced files in an assistant that can read uploaded files or repository contents. For example, use a compatible skill-aware agent, or provide the instructions manually to ChatGPT, Claude or Gemini. Ask: “Use VoicePrint to guide me through recording my own voice.” The assistant's ability to run code, access files or analyze audio depends on its environment. No AI assistant is needed to follow the recording script yourself.

### Recording formats and compatibility

Common voice recorders can capture the initial sample. The optional local recording checker expects uncompressed integer PCM WAV; if your recorder exports M4A or MP3, you can convert a copy to PCM WAV for analysis, but conversion cannot recover lost audio detail. For upload, use the voice provider's supported formats and recording guidance. ElevenLabs currently recommends 192 kbps MP3 for upload; see https://elevenlabs.io/docs/help-center/product/voices/voice-cloning/what-files-do-you-accept-for-voice-cloning. Preserve your original separately.

You do not need Python for the manual recording workflow. Install the optional Python tools for dictionary coverage reporting, and Montreal Forced Aligner for estimated phone alignment and adaptive prompts.

## Guided recording workflow

1. Download this folder, or point an AI assistant that supports skills to `SKILL.md`. Ask: "Use VoicePrint to walk me through recording my own voice, one step at a time."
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
