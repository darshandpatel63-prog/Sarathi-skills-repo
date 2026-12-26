---
name: video-production
description: "Plan and edit videos with transitions, captions, effects and sound effects. Use for reels, shorts, explainers and long videos."
metadata:
  category: files
  version: "1.0"
---

# Video Production

## Inputs
Goal, audience, size or duration, brand assets and intended use (personal or commercial). Ask only for what is missing.

## Workflow
1. Write a short edit plan and get agreement.
2. Probe every clip and keep originals.
3. Cut, join and caption.
4. Add effects and sound sparingly.
5. Render a short preview, then the final.

## Tested FFmpeg recipes
Each ran on generated sample clips (FFmpeg 6.1). Adjust the transition offset to the first clip length minus the transition duration.

### Join two clips with a transition
```
ffmpeg -y -i a.mp4 -i b.mp4 -filter_complex "[0:v][1:v]xfade=transition=fade:duration=1:offset=2[v];[0:a][1:a]acrossfade=d=1[a]" -map "[v]" -map "[a]" out.mp4
```
### Add a sound effect at 1.5 seconds
```
ffmpeg -y -i a.mp4 -i sfx.wav -filter_complex "[1:a]adelay=1500:all=1[s];[0:a][s]amix=inputs=2:duration=first:normalize=0[a]" -map 0:v -map "[a]" -c:v copy out.mp4
```
### Vertical 9:16 with padding
```
ffmpeg -y -i a.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2" -c:a copy out.mp4
```
### Burn in subtitles
```
ffmpeg -y -i a.mp4 -vf subtitles=captions.srt -c:a copy out.mp4
```
### Normalize loudness
```
ffmpeg -y -i a.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11 -c:v copy out.mp4
```

## Quality checks
- Open or render the result and inspect it; say what was not checked.

## Safety
- Use only media and sounds the user has rights to.
- Follow the user's permission mode; downloads and installs need approval.

## Expert bar (must meet, or say which item was not met)
- Hook in the first 2 seconds.
- Cut on action or speech.
- Music well below voice.
- Export at the platform size.


## Required sources (mandatory, not optional)
Before producing the answer, read the first source below and apply what fits. Read only; installing or running anything needs permission. If you cannot open it, start the answer with `SOURCES NOT CONSULTED` and the reason. End with a source receipt: link, file read, what you applied. Never list a source you did not open.
- https://github.com/browser-use/video-use at commit `43cfc5668335`
- https://github.com/remotion-dev/skills at commit `2d814248b820`
- https://github.com/heygen-com/hyperframes at commit `dd41524422f2`

