# Editing Style Skill (Analyze & Rebuild Any Reference Edit)

**From the video: "Comment STYLE"** · [Back to all resources](../README.md)

Turn any public reference video into a reusable editing preset without rebuilding the timeline by hand. This folder holds a free, model-agnostic **editing-style skill** (`SKILL.md`) that works with Claude Code, Cursor, Codex, or any AI coding agent that can run terminal commands.

Instead of skimming a video and guessing the look, the skill runs a structured four-stage workflow:

1. **Frame-Level Audit:** Downloads a public video link anonymously with `yt-dlp`, extracts keyframes and audio beats with `ffmpeg`, and logs every cut, transition, caption treatment, color token, and pacing shift into `edit-map.json`.
2. **Code-Based Rebuild:** Translates each logged visual beat into a programmable video template (HTML/CSS/SVG + Playwright/Chromium, HyperFrames, or FFmpeg filtergraphs) so every effect is reproducible in code.
3. **Reusable Preset Export:** Saves the finished layout, typography, timing rules, and motion primitives into a self-contained folder under `presets/<style-name>/`.
4. **Brand Swap:** Separates visual tokens (colors, fonts, corner radii, margins) into `theme.json` so you can swap in your own palette and footage without touching the layout code.

> **Note on runtime:** A frame-level breakdown does real analysis and rendering work, so it takes longer than a quick text summary. Kick it off in the background and review the generated preset when it completes.

---

## Fastest way to set it up (let your AI coding agent do it)

Download this folder, open your AI coding agent inside it, and paste:

```text
Install this editing-style skill: copy this folder to ~/.claude/skills/editing-style/ (or your agent's skills directory). Check that yt-dlp, ffmpeg, and Python 3 are installed and tell me what is missing. Then ask me for one public video link and a name for the preset.
```

Then run it in plain English:

```text
/editing-style Analyze https://www.youtube.com/watch?v=EXAMPLE_ID frame by frame, rebuild the visual layout in code, and save it as presets/clean-editorial/.
```

---

## Manual setup

### 1. Install the tools
- **FFmpeg:** Mac `brew install ffmpeg`, Ubuntu `sudo apt install ffmpeg`, Windows [ffmpeg.org](https://ffmpeg.org/download.html).
- **yt-dlp:** `python3 -m pip install -U yt-dlp` (used strictly for public, anonymous video links — no account login required).
- **Python 3** (3.10+) and a code-based video renderer of your choice:
  - **HTML/CSS + Playwright + FFmpeg** (zero paid dependencies)
  - **HyperFrames** or **Remotion** (optional, if you already use them in your stack)

Verify your environment:

```bash
ffmpeg -version && yt-dlp --version && python3 --version
```

### 2. Add the skill to your workspace
Copy `SKILL.md` into your agent's skills folder:
- **Claude Code:** `~/.claude/skills/editing-style/SKILL.md`
- **Cursor / Codex / other agents:** `./.agents/skills/editing-style/SKILL.md` (or paste `SKILL.md` into your project instructions)

### 3. Folder layout created for each preset

```text
presets/
└── <style-name>/
    ├── edit-map.json      # Frame-by-frame cuts, transitions, caption rules, pacing beats
    ├── theme.json         # Swappable brand colors, fonts, spacing, and safe-zone margins
    ├── template.html      # Programmable visual components (or HyperFrames/FFmpeg script)
    └── render.py          # Renders new footage with your theme.json tokens
```

---

## Swapping in your own brand

Never copy a reference creator's exact brand identity. Once the preset renders cleanly, edit `presets/<style-name>/theme.json` to make the visual system yours:

```json
{
  "background": "#FAF7F2",
  "ink": "#161616",
  "accent": "#C85A32",
  "font_sans": "Inter",
  "font_mono": "JetBrains Mono",
  "caption_position": "center_split",
  "aspect_ratio": "9:16"
}
```

Re-run `python3 presets/<style-name>/render.py --input your-clip.mp4 --theme presets/<style-name>/theme.json` to apply your visual system to new footage.

---

## Tips for clean results

- **Start with a 30–60 second public clip.** Shorter clips keep frame-level analysis fast and focused on repeatable patterns.
- **Keep original structure, change the identity.** Use the reference to learn pacing, hierarchy, and motion timing — then swap colors, typography, copy, and footage so your videos stay unmistakably yours.
- **Run in the background.** Let the agent finish extracting frames, generating `edit-map.json`, and verifying the first test render before you review the output.
- **Public links only.** Never pass private URLs or browser cookies into `yt-dlp`.
