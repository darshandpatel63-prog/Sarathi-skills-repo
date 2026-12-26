---
name: audio-podcast
description: "Transcribe, clean, cut and export audio; plan podcasts and show notes."
metadata:
  category: files
  version: "1.0"
---

# Audio Podcast

## Inputs
Audio or script. Ask only for what is missing.

## Workflow
1. Probe with ffprobe.
2. Transcribe locally with faster-whisper.
3. Edit a copy with ffmpeg.
4. Normalize loudness.
5. Verify duration.

## Quality checks
- Separate planning from real processing.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- No voice cloning without consent.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- Target about -16 LUFS for podcasts.
- No clipping.
- Trim long silences.
- Include a transcript.


## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/elevenlabs/skills at commit `0b96c4747da2`
- https://github.com/SYSTRAN/faster-whisper at commit `619594221564`

