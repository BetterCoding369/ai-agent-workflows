# Freefall Setup Guide

**From the video: "Comment OPEN"** · [Back to all resources](../README.md)

Freefall is a free, open-source AI agent for your computer: you hold one shortcut, say what you want done, and it watches your screen and does the clicking and typing in your apps for you. It was built as an open-source alternative to OpenAI's Skydive, and it works with Claude (Anthropic), ChatGPT/OpenAI, Gemini, or a free model running on your own computer, with no subscription from Freefall itself.

- **Official repo:** [github.com/walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) (MIT license)
- **Official site:** [freefall.run](https://freefall.run)
- **Official downloads:** [releases page](https://github.com/walidboulanouar/freefall/releases/latest) (latest release: v0.3.1, Dec 23, 2026)

> **Compatibility:** The full Mac app needs **macOS 14 or later on an Apple silicon Mac** (M1 or newer). Intel Macs are not supported. Windows and Linux versions exist but are **in preview**, so expect rough edges.

---

## Fastest way to set it up (let your AI agent do it)

Paste this into any AI coding agent (Claude Code, Cursor, Codex, etc.) on your Mac:

```text
Install Freefall from the official repo github.com/walidboulanouar/freefall by running: curl -fsSL https://walidboulanouar.github.io/freefall/install.sh | sh
Then tell me which macOS permissions I still need to turn on for Freefall.
```

The agent can download and install Freefall. **Only you** can grant the macOS permissions, and they must be given to **Freefall** itself, not to your terminal or editor.

---

## Manual setup (Mac, about 5 minutes)

### 1. Install

Easiest: open **Terminal** and paste the official one-line installer. It checks the download's SHA-256 checksum before installing anything and doesn't need sudo:

```bash
curl -fsSL https://walidboulanouar.github.io/freefall/install.sh | sh
```

Or download the app yourself: [Freefall-macOS.dmg](https://github.com/walidboulanouar/freefall/releases/latest/download/Freefall-macOS.dmg). Drag Freefall to Applications and open it. Because the app isn't signed with an Apple Developer ID yet, macOS may block the first open: go to **System Settings > Privacy & Security** and click **Open Anyway**. (The one-line installer skips this step.)

> Only download Freefall from the official release assets above or the official installer. The Freefall maintainers warn about look-alike copies.

### 2. Try it with no key

On the first screen, click **See it work first**. It runs "scroll down" as a dry run: no model, no key, no permissions, and nothing leaves your Mac.

### 3. Pick a model

Onboarding asks you to choose one:

| Option | What you need |
|---|---|
| **Anthropic (Claude)**, **OpenAI**, **Google Gemini**, or **OpenRouter** | An API key from that provider (one OpenRouter key gives you most models) |
| **Your ChatGPT plan** | No API key. Settings > Models > Use my ChatGPT plan (uses the Codex CLI you're signed in with) |
| **Local** | [Ollama](https://ollama.com) running a model on your Mac, no key. Keeps everything on your computer |
| **Demo** | Nothing. A scripted offline model just for trying it out |

Keys you paste are saved in your Mac's login Keychain.

### 4. Turn on the permissions

Onboarding walks you through each one:

- **Screen & System Audio Recording**: so it can see your screen (choose **Quit & Reopen** after turning it on)
- **Accessibility**: so it can click and type
- **Microphone**: so it can hear you while you hold the talk shortcut

### 5. Talk to it

**Hold ⌃Space (Control + Space)** from any app, say what you want, and let go. On a Mac with more than one keyboard layout, the default is ⌃⇧Space instead. You can also click the Freefall menu bar icon and type.

**To stop it at any time: press Esc twice** (within one second).

Start in **Dry-run** mode if you want to watch where it *would* click before it acts for real. By default the app works in **Background** mode, acting in your apps while your pointer stays put.

---

## 3 starter prompts (your first quick wins)

Hold ⌃Space and say one of these:

1. **"Scroll down."** A simple instant command. It runs with no model call, so it's a good first test.
2. **"Open Safari and search for the weather this weekend."** Shows it opening an app and typing for you.
3. **"Open Notes and write a short to-do list for today with three items."** Shows it creating content inside an app.

Tip: start small and watch what it does. Freefall asks you to confirm before things you can't undo, like sending a message or email, deleting, paying, or entering a password.

---

## Windows and Linux (preview)

Downloads are on the [releases page](https://github.com/walidboulanouar/freefall/releases/latest): `Freefall-windows-x64.msi` (not signed yet) and `Freefall-linux-x86_64.AppImage`. These are still being tested on real machines. See the [official README](https://github.com/walidboulanouar/freefall#install) for preview instructions.

## Privacy in one line

While Freefall runs, it sends your screen (and your voice while you hold the shortcut) to the model you picked. There's no telemetry. Pick a local model (Ollama) if you don't want anything to leave your computer. Details: [What leaves your computer](https://github.com/walidboulanouar/freefall#what-leaves-your-computer).

## Troubleshooting

- **Nothing happens when I ask:** The answer card names the missing permission and where to turn it on. If you installed with an AI agent, make sure the permissions were given to **Freefall**, not the terminal.
- **Permissions stopped working after rebuilding from source:** Each source build gets a new signature. Use `make app-stable` (see the official README).
- **More help:** [Freefall issues](https://github.com/walidboulanouar/freefall/issues)

## Optional: add the Agent Skill

Copy this folder's [`SKILL.md`](./SKILL.md) into `.claude/skills/freefall-setup/`, `.agents/skills/freefall-setup/`, or `.cursor/skills/freefall-setup/`. Then ask your agent: *"Use the freefall-setup skill to install Freefall and check it's ready."*

---

Want more AI setups like this? Get my free [1-Page AI Guide](https://beacons.ai/kennethyoungbuilds).

*This is an independent setup guide. Freefall is built and maintained by its own authors at [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall).*
