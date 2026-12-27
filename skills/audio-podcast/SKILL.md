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

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.
- https://github.com/SYSTRAN/faster-whisper (last scan: NOT SCANNED)
- https://github.com/elevenlabs/skills (last scan: DO_NOT_INSTALL)

More repositories and templates: the "Audio and sound effects" section (sections/audio-and-sound/README.md in the Sarathi repository).
