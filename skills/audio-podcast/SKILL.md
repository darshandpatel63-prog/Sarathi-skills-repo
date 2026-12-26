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
