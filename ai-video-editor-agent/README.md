# AI Video Editor Agent (5-Step Open-Source Pipeline)

**From the video: "Comment EDIT"** · [Back to all resources](../README.md)

Editing short-form video manually eats hours of repetitive work: scrubbing timelines, cutting dead air, building lower thirds, and timing captions. Instead of clicking through every cut by hand, you can wire a coding agent (Claude Code, Cursor, Codex, or similar) to a repeatable **5-step open-source pipeline** that takes raw footage from a single intake folder to a finished vertical MP4—or hands off a clean rough cut for manual polish.

- **Step 1 — Intake:** Drop raw camera clips into a watched `raw/` folder with consistent naming.
- **Step 2 — Rough Cut (faster-whisper + auto-editor):** Transcribe speech with word-level timestamps and automatically trim silences, dead air, and false starts.
- **Step 3 — Motion Graphics (Remotion):** Render clean, reusable React-based title cards, lower thirds, and overlays straight from code.
- **Step 4 — Captions & Music (FFmpeg):** Burn in word-synced subtitles and mix a subtle background audio bed under the voice track.
- **Step 5 — Export:** Render a ready-to-post `final.mp4` (1080x1920) or export a clean rough cut to finish in your preferred editor.

---

## Fastest way to start

Paste this into Claude Code, Cursor, Codex, or your coding agent:

```text
Help me set up a local 5-step AI video editing pipeline in a new folder called video-pipeline/.
Check whether ffmpeg, python3, and node are installed on my machine. Then walk me through:
1. Creating raw/, rough/, graphics/, music/, and out/ folders
2. Installing faster-whisper and auto-editor for transcription and silence removal
3. Initializing a Remotion project for reusable motion graphics overlays
4. Writing a single pipeline script that cuts dead air, renders graphics, burns in word-synced captions, mixes a soft music bed, and exports a 1080x1920 MP4 (or stops at a clean rough cut when I pass --rough-only).
```

---

## The 4 free open-source tools

### 1. FFmpeg — Video cutting, caption burn-in, audio mixing, and export
- **Repo:** [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) · **Site:** [ffmpeg.org](https://ffmpeg.org/)
- **Role:** Core media engine for trimming, concatenating, burning subtitles, ducking/mixing music beds, and exporting final MP4s.
- **Install:**
  ```bash
  # macOS (Homebrew)
  brew install ffmpeg

  # Ubuntu / Debian
  sudo apt-get update && sudo apt-get install -y ffmpeg
  ```

### 2. faster-whisper — Fast local transcription & word-level timestamps
- **Repo:** [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper)
- **Role:** Generates accurate word-level JSON timestamps locally so your agent knows exactly where pauses, filler words, and caption beats fall.
- **Install:**
  ```bash
  pip install faster-whisper
  ```

### 3. auto-editor — Automated silence & dead-air cutting
- **Repo:** [WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor)
- **Role:** Automatically cuts silent gaps and dead air from raw footage—and can also export timelines for Premiere, DaVinci Resolve, or Final Cut if you prefer manual final polish.
- **Install:**
  ```bash
  pip install auto-editor
  ```

### 4. Remotion — Code-driven motion graphics & overlays
- **Repo:** [remotion-dev/remotion](https://github.com/remotion-dev/remotion)
- **Role:** Builds repeatable title cards, callouts, and kinetic overlays in React so your coding agent can render on-brand graphics programmatically.
- **Install:**
  ```bash
  npx create-video@latest
  ```

---

## Recommended folder blueprint

```text
video-pipeline/
├── raw/          # Drop unedited camera clips here
├── rough/        # Silence-trimmed rough cuts + transcript JSON
├── graphics/     # Remotion templates & rendered transparent overlays
├── music/        # Royalty-free background tracks (mixed at -22 to -26 dB)
└── out/          # Final 1080x1920 MP4 exports ready to post
```

---

## Quick workflow tips

- **Start with rough-cut mode first:** Run `auto-editor` + `faster-whisper` on one 60-second test clip before wiring motion graphics so you can tune your silence threshold and padding.
- **Keep your brand tokens in one config file:** Store colors, fonts, and safe margins in a single JSON/TS file so every Remotion graphic and FFmpeg caption matches automatically.
- **Inspect before posting:** Always check a quick contact sheet and listen to the first 5 seconds and CTA tail before scheduling.

---

*Free resource shared with the [@KennethYoungBuilds](https://github.com/BetterCoding369/ai-agent-workflows) community.*
