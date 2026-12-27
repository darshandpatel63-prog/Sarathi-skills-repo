---
name: motion-graphics
description: Create animated titles, lower thirds, kinetic text, animated charts, counters, intros and sound effects, and render real video files. Use for motion graphics, animation, reels, explainers and intros.
metadata:
  category: files
  version: "1.0"
---

# Motion Graphics

## Inputs
Message, size (9:16, 16:9, 1:1), length, brand colors and font, sound preference. Ask only for what is missing.

## Workflow
1. Write a storyboard table: time, scene, on-screen text, movement, sound.
2. Pick the engine: the bundled renderer for quick work; HyperFrames or Remotion (see required sources) for complex design.
3. For the bundled renderer, write a spec like scripts/demo.json and run `python scripts/motion.py spec.json out.mp4`.
4. Make sounds with `python scripts/sfx.py whoosh whoosh.wav` (also pop, ding, riser, hit).
5. Mix at the right times: `ffmpeg -i out.mp4 -i whoosh.wav -filter_complex "[1:a]adelay=2500:all=1[a]" -map 0:v -map "[a]" -c:v copy final.mp4`.
6. Extract frames and inspect them before delivery.

## Cinematic quality (default for reels, intros and promos)
Use `python scripts/cinematic.py spec.json out.mp4` (copy scripts/cinematic-demo.json). It adds spring letter animation, glow gradient text, glass cards, particles, zoom transitions and a synced synthesized soundtrack. Scenes: hero, cards (up to 3 items), ring, outro. Palettes: aurora, ember, emerald. Preview with `--scale 0.4`, then render full size.

Delivery bar: a hook in the first 2 seconds, sound on the file, every scene animated, frames inspected. Do not deliver a static text slide as motion graphics. For 3D, footage or brand-specific design, use HyperFrames or Remotion from the required sources.

## Scene types
title (text, sub), lower_third (text, sub), kinetic (text), bars (text, data), counter (value, prefix, suffix, text). Themes: midnight, sunrise, paper. Gujarati, Hindi, Arabic and other complex scripts need a matching font file and Pillow with libraqm.

## Expert bar (must meet, or say which item was not met)
- Ease every movement.
- One focal element at a time.
- Readable for at least 1.5 seconds.
- Consistent palette.
- Sound on key hits only.

## Repositories for this skill (mandatory)
Use at least one of these for a better result. Scan first with SkillSpector and use only SAFE content. End with a source receipt, or write `REPOSITORIES NOT USED` and why.
- https://github.com/remotion-dev/skills (last scan: SAFE)
- https://github.com/greensock/gsap-skills (last scan: SAFE)
- https://github.com/LottieFiles/motion-design-skill (last scan: CAUTION)
- https://github.com/heygen-com/hyperframes (last scan: DO_NOT_INSTALL)

More repositories and templates: the "Video and motion graphics" section (sections/video-and-motion/README.md in the Sarathi repository).
