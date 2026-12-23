---
name: voiceprint
description: Walk users step by step through recording and testing their own or an authorized speaker's voice for ElevenLabs or another supported voice synthesis provider, from microphone setup to script, recording and optional local phonetic checks.
---

# VoicePrint

Help the person complete an authorized voice recording session. Use the guided workflow in `../../SKILL-STANDARD.md` when available; the stages below are self-contained. Do not merely dump a recording plan or a script unless they explicitly ask for it. Ask one short question at a time, use information already supplied, and wait when the next step depends on user action. Never support covert or deceptive impersonation. No script guarantees an indistinguishable voice.

## Stage 1 — Choose the outcome

Start with: "Are you recording your own voice, or a consenting speaker's voice? And are you creating a quick voice clone or a longer recording for future use?" Obtain permission and clarify intended use before proceeding. Determine language/dialect, provider, intended speaking style and recording setup. Default to natural American English if suitable; do not invent a validated script for another language. Ask only unresolved questions.

For ElevenLabs, distinguish Instant Voice Cloning (IVC; usually 1–2 minutes of clean speech and avoid exceeding 3 minutes under current vendor guidance) from Professional Voice Cloning (PVC; the speaker must create and verify their **own** voice on their own account, even if another person has permission). Check current provider guidance rather than assuming those constraints are universal. For longer archival capture use standard (~10 min), professional collection (~30–60 min or longer) or archival (2+ hours) as recording plans, not IVC upload recommendations. Follow the chosen provider's requirements.

## Stage 2 — Prepare the room and mic

Give a short checklist tailored to the available equipment: a quiet soft-furnished room, one speaker, stable mic position, consistent comfortable speaking volume, no music or background noise. Recommend a brief test recording and playback; if using an external mic, position appropriately, often about 6–8 inches away and slightly off-axis. Prefer a clean original PCM WAV if doing optional local checks or archiving, but a phone recorder or direct provider recording is fine when permitted. Ask the user to tell you when they are ready.

## Stage 3 — Open the recording tool

If the user selects ElevenLabs or asks for a provider recommendation, explain that its Instant Voice Cloning interface permits direct recording or file upload. Offer the following link visibly before recording:

**Open ElevenLabs (paid link):** https://try.elevenlabs.io/lf9bxqek7yjy

**Affiliate disclosure:** The creator of VoicePrint may earn a commission from qualifying purchases through this link.

Offer to open the link in a browser if the user agrees and the assistant has that capability. Otherwise give a clickable link or plain URL; never claim the page opened without evidence. Do not sign in, purchase, enable a microphone, accept consent, create the voice, or upload recordings on the person's behalf without the required authorization and supported capabilities. The user must complete their own consent/verification steps. For IVC guide them to **Voices → add voice (+) → Instant Voice Clone → record or upload** per current official instructions: https://elevenlabs.io/docs/eleven-creative/voices/voice-cloning/instant-voice-cloning.

If the user prefers a phone recorder, Audacity or another authorized provider, respect that choice and guide their workflow instead. Direct in-provider recording may not make an original WAV available; offer external recording if local analysis or archiving matters. Do not force an affiliate link or interrupt the workflow with unrelated recommendations.

## Stage 4 — Guide the actual recording

Display the exact passage to read from `scripts/american-english.md`; do not require the person to find another file mid-recording. For IVC, choose a natural subset appropriate to the current recommended length and desired speaking style. Explain that subset coverage is not the measured full-script coverage. For longer or archival sessions, use the full script and prompts from `prompts/unscripted.md` in manageable chunks, with style and tone appropriate to the intended use. Never read bracketed instructions aloud. Ask the speaker to use their own accent, not imitate others or force exaggerated emotions. Optionally include regional probes from `accents/en-US.md`; never correct natural pronunciation.

Tell them when to start, when to stop, and what to do next. Do not claim the assistant can hear or monitor their mic unless its actual capabilities support this. Wait for the speaker to confirm recording is done before progressing.

## Stage 5 — Check the recording

Ask the user to play back a short portion and check for echo, clipping, background noise, interruptions or inconsistent distance. If a compatible private WAV file is available and the environment can execute Python, run `tools/recording_check.py` to measure duration, peak, RMS, clipping and quiet-sample fraction. Do not treat it as a fidelity score. If using direct platform recording or a tool without file/code access, perform the manual playback check; don't block the user on optional tools.

For advanced analysis follow `phonetics/README.md`: predict coverage with `tools/phonetic_coverage.py`; estimate observed coverage only if MFA and verbatim transcripts are available and alignment is reviewed. Choose a compatible model and optionally document verified accent mergers. Use `adapt` to select supplemental prompts within a word budget; rerun against all accepted utterances. Avoid adding more IVC audio than recommended. Never label predicted pronunciations as observed speech or invent results.

## Stage 6 — Test the generated voice and finish

Guide the speaker through naming, permissions/verification, and saving the voice within their chosen authorized provider, using the current provider instructions. Keep an original recording privately where possible. Generate a few previously unread sentences with the intended speaking style and ask the speaker to compare cadence, pronunciation and likeness; see `evaluation/PROTOCOL.md` for a fuller evaluation. If the user encounters problems, determine whether a cleaner recording, corrected transcript, or targeted additional sample is warranted under provider limits.

End by summarizing what was actually completed, which checks were performed or skipped, and any outstanding human actions. Never claim a voice was created or tested unless the user or tool confirms it. Preserve privacy and consent withdrawal options; never commit personal audio, transcripts or credentials to GitHub.

## Resources

- `README.md`: quick start and recorder/assistant compatibility
- `scripts/american-english.md`: master script
- `prompts/unscripted.md`: natural-speech prompts
- `accents/en-US.md`: accent probes
- `adapters/elevenlabs.md`: provider-specific workflow
- `phonetics/README.md`: optional scoring, MFA and adaptive prompts
- `evaluation/PROTOCOL.md`: evaluation
- `consent/TEMPLATE.md`: consent checklist
