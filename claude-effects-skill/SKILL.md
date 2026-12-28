---
name: video-effects
description: Add one polished editing effect to a talking-head video with FFmpeg, without a timeline editor. Effects are spotlight, orbit, glass, checklist, timeline, matchcut, and switches. Use when the user asks to add editing effects, a spotlight, orbiting thumbnails, glass panels, a checklist, a timeline, a match cut, or phone-style switches to a clip.
---

# Video effects

Use `effects.py` in this skill folder. It needs `ffmpeg`, `ffprobe`, Python 3, and Pillow.

## 1. Check tools
```bash
ffmpeg -version
python3 -c "import PIL; print('ok')"
```
If something is missing, help the user install it (macOS: `brew install ffmpeg`; Ubuntu: `sudo apt install ffmpeg`; `python3 -m pip install pillow`).

## 2. Pick ONE effect
Ask what the clip is trying to do, then suggest one:
- Draw attention to the speaker → `spotlight`
- Add motion → `orbit`
- Add polish → `glass`
- Teach steps → `checklist`
- Show an edit → `timeline`
- Move between ideas around one word → `matchcut`
- Simple on/off beat → `switches`

Don't stack effects unless the user asks.

## 3. Run it
```bash
python3 effects.py checklist input.mp4 -o output.mp4 --items "Plan|Film|Edit|Post" --at 2,4,6,8
```
Run `python3 effects.py <effect> --help` for options. Match the `--at` times to when the speaker says each point; use the transcript if available.

## 4. Check the result
Extract a few frames and look at them:
```bash
ffmpeg -y -ss 3 -i output.mp4 -frames:v 1 check.png
```
Check that text is readable, panels don't cover the speaker's face, and audio is present (`ffprobe output.mp4`). Adjust positions (`--y`, `--side`, `--cx`, `--cy`) if needed, then show the user.

## Rules
- Never overwrite the input file.
- Keep the original audio.
