# Free Effects Skill for Claude Code

**From the video: "Comment EFFECTS"** · [Back to all resources](../README.md)

Make a talking-head clip look edited without opening a timeline by hand. This folder holds a free **effects skill** for Claude Code and the small tool it runs, `effects.py`. Each command adds **one** effect to your clip:

- **`spotlight`**: dims and softly blurs the background and keeps the speaker lit, for attention.
- **`orbit`**: sends small thumbnails from your clip circling around the speaker's head, for motion.
- **`glass`**: places up to 3 floating frosted-glass panels around the frame, for polish.
- **`checklist`**: puts a checklist beside the speaker that ticks off as your points land, for teaching steps.
- **`timeline`**: shows an edit timeline with a moving playhead, for showing an edit.
- **`matchcut`**: cuts between designed "pages" while one word stays locked in the same spot.
- **`switches`**: flips phone-style on/off switches under the speaker, for a simple on-off beat.

Pick the one effect that matches the point of the clip. Stacking all of them usually looks busy.

The look is clean and minimal: cream and charcoal panels, soft shadows, simple type.

---

## Fastest way to set it up (let Claude Code do it)

Download this folder, open Claude Code in it, and paste:

```text
Install this effects skill: copy this folder to ~/.claude/skills/video-effects/. Check that ffmpeg and Python 3 with Pillow are installed, and tell me what's missing. Then ask me for my clip and which one effect I want.
```

Then ask in plain words, for example:

```text
/video-effects Add the checklist effect to my clip talking.mp4 with the items "Plan, Film, Edit, Post", ticking at 2, 4, 6 and 8 seconds.
```

---

## Manual setup

### 1. Install the tools
- **FFmpeg**: Mac `brew install ffmpeg`, Ubuntu `sudo apt install ffmpeg`, Windows [ffmpeg.org](https://ffmpeg.org/download.html).
- **Python 3** with **Pillow**: `python3 -m pip install pillow`

Check: `ffmpeg -version` and `python3 -c "import PIL; print('ok')"`

### 2. Add the skill
Copy this whole folder to `~/.claude/skills/video-effects/` so `SKILL.md` and `effects.py` sit together. Restart Claude Code.

### 3. Run an effect yourself (no Claude needed)

```bash
python3 effects.py spotlight talking.mp4 -o spotlight.mp4
python3 effects.py orbit talking.mp4 -o orbit.mp4 --count 6
python3 effects.py glass talking.mp4 -o glass.mp4 --widgets "Step;01;Plan the shot|Focus;02;Say the hook|Result;03;Post it"
python3 effects.py checklist talking.mp4 -o checklist.mp4 --items "Plan|Film|Edit|Post" --at 2,4,6,8
python3 effects.py timeline talking.mp4 -o timeline.mp4 --clips "Hook|Problem|Demo|CTA"
python3 effects.py matchcut talking.mp4 -o matchcut.mp4 --word FOCUS --pages "Start here|Then this|Now this|Done"
python3 effects.py switches talking.mp4 -o switches.mp4 --labels "Captions|B-roll|Music" --at 1,3,5
```

To preview every effect at once (to choose one, not to stack them):

```bash
python3 effects.py all talking.mp4 --outdir effects-preview --word FOCUS
```

Every command keeps your original audio. Run `python3 effects.py <command> --help` to see all options, like position, size, and timing.

---

## Tips

- **Vertical clips (9:16) work best**, but any size works.
- **Checklist and switches:** set `--at` to the seconds when you say each point.
- **Spotlight:** if your face isn't centered, move it with `--cx` and `--cy` (0 to 1).
- **Match cut:** it replaces the picture with designed pages and keeps your voice, so use it for a short section or a full clip built around one word.
- **Orbit:** the thumbnails are frames taken from your own clip.

---

## Optional: add the Agent Skill

The skill is [`SKILL.md`](./SKILL.md). Once the folder is in `~/.claude/skills/video-effects/`, type `/video-effects` in Claude Code.

---

Want more AI workflows like this? Get my free [1-Page AI Guide](https://beacons.ai/kennethyoungbuilds).
