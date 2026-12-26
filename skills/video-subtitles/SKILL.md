---
name: video-subtitles
description: "Cut, join, caption and export video; write SRT, VTT and ASS subtitles."
metadata:
  category: files
  version: "1.0"
---

# Video Subtitles

## Inputs
Clips, order, aspect ratio. Ask only for what is missing.

## Workflow
1. Probe each clip.
2. Agree on an edit list.
3. Render with ffmpeg.
4. Add captions.
5. Check frames and duration.

## Quality checks
- Audio sync and aspect ratio checked.
- If a tool is missing or a file is unsupported or damaged, say so. Never claim work that did not run.

## Safety
- Use licensed music only; keep originals.
- Follow the user's permission mode. High-risk actions (delete, pay, upload private data, publish, run unreviewed code) always need a fresh yes.

## Expert bar (must meet, or say which item was not met)
- At most two lines of about 42 characters.
- Comfortable reading speed.
- Captions clear of platform interface areas.


## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/digitalsamba/claude-code-video-toolkit at commit `8395c26aedc4`
- https://github.com/m-bain/whisperX at commit `46a4714dd56f`

