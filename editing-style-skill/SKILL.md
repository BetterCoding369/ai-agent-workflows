---
name: editing-style
description: Analyze a public reference video frame by frame, map its cuts, transitions, caption treatment, and pacing into edit-map.json, rebuild the visual components in code, and save a reusable preset with swappable brand tokens.
---

# Editing Style Analyzer & Preset Builder

## Inputs
- One public video URL (YouTube, Instagram, TikTok, or a local MP4)
- Target preset name (slug, e.g. `clean-editorial`)
- Optional brand tokens (`background`, `ink`, `accent`, `font_sans`, `font_mono`)

## Guardrails
- Download public links anonymously only (`yt-dlp --no-cookies`). Never log into social accounts or read browser cookies.
- Never copy the reference creator's script, footage, logo, or brand palette into the final preset — isolate layout, pacing, and motion primitives only, and put all visual tokens in `theme.json`.
- Do not skim the video in one pass; extract frames at fixed intervals plus scene-change boundaries so every cut and visual transition is measured.

## Workflow
1. **Fetch & Probe:** Download the reference clip to a temporary folder with `yt-dlp --no-cookies`, inspect resolution, FPS, and duration with `ffprobe`.
2. **Extract Keyframes & Scene Cuts:** Use `ffmpeg` scene detection (`select='gt(scene,0.25)'`) plus a 1–2 fps uniform contact sheet to capture every cut, overlay, caption style, and transition.
3. **Write `edit-map.json`:** Document timestamps for each beat: shot type, cut interval, transition style, caption placement/size/highlight behavior, graphic overlays, and pacing rhythm.
4. **Rebuild Visual Components in Code:** Implement the reusable visual system inside `presets/<style-name>/template.html` and `render.py` (or the user's chosen programmable renderer such as HyperFrames/FFmpeg), reading all colors and fonts from `theme.json`.
5. **Verify & Export Preset:** Render a short sample clip using placeholder text and the user's `theme.json`, inspect a contact sheet to confirm clean layout and readable captions, and report the saved preset path.
