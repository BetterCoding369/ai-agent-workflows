---
name: freefall-setup
description: Install, set up, and troubleshoot Freefall, the free open-source voice and screen agent (open-source alternative to OpenAI Skydive) from github.com/walidboulanouar/freefall. Use when the user asks to install Freefall, set up a screen-controlling AI agent, check whether Freefall is ready, or fix Freefall permissions.
---

# Freefall Setup

Help the user install and get a first successful task done with **Freefall**, a free, open-source voice + screen agent.
Official sources only:

- Repo: https://github.com/walidboulanouar/freefall (MIT)
- Site: https://freefall.run
- Releases: https://github.com/walidboulanouar/freefall/releases/latest

## 1. Check compatibility first

- Mac app: macOS 14+ on **Apple silicon** only. Intel Macs are not supported.
- Windows and Linux: preview builds on the releases page (`Freefall-windows-x64.msi`, `Freefall-linux-x86_64.AppImage`). Warn that they are previews.
- Check the Mac chip with `uname -m` (`arm64` = Apple silicon).

## 2. Install (macOS)

Preferred, official one-line installer (verifies SHA-256, no sudo):

```bash
curl -fsSL https://walidboulanouar.github.io/freefall/install.sh | sh
```

From source (Command Line Tools via `xcode-select --install`, Python 3.11+ or uv):

```bash
git clone https://github.com/walidboulanouar/freefall && cd freefall
make app
open app/build/Freefall.app
```

If the user downloaded the DMG instead and macOS blocks the first open: System Settings > Privacy & Security > **Open Anyway**.

Never download Freefall from any other site or repo.

## 3. Hand off to the user for setup steps only they can do

Explain these; do not try to grant permissions yourself:

1. Optional: **See it work first** runs "scroll down" as a dry run with no model, key, or permission.
2. Pick a model: Anthropic, OpenAI, Gemini, or OpenRouter (API key); **your ChatGPT plan** via Codex sign-in (no API key); **Local** via Ollama (no key); or **Demo** (scripted, offline).
3. Accept the disclosure of what is sent and to whom.
4. Grant permissions to **Freefall** (not the terminal or editor): Screen & System Audio Recording (then Quit & Reopen), Accessibility, Microphone.
5. Hold the talk shortcut (**⌃Space** by default; **⌃⇧Space** on Macs with multiple keyboard layouts) and speak, or type via the menu bar icon.

Never ask the user to paste an API key into chat. They paste it into Freefall's own onboarding or Settings, which stores it in the login Keychain.

## 4. Check readiness

```bash
cat ~/Library/Application\ Support/Freefall/readiness.json
```

An empty `problems` list means ready. In a source checkout, `make doctor` also works; the section **Freefall.app's own permissions** is the one that counts (the permissions at the top belong to the terminal).

## 5. First quick wins

Suggest holding the talk shortcut and saying:

1. "Scroll down."
2. "Open Safari and search for the weather this weekend."
3. "Open Notes and write a short to-do list for today with three items."

Safety reminders: **Esc twice** within one second stops everything. Suggest Dry-run mode for a first look. Freefall asks before sending, deleting, paying, or entering credentials.

## Troubleshooting

- Request does nothing: the answer card names the missing permission; confirm permissions were granted to Freefall.app.
- Permissions break after source rebuilds: rebuild with `make app-stable`.
- "Cannot find its brain": run `make app` in the Freefall source folder, then Retry.
- Privacy questions: while running, Freefall sends the screen (and voice while the shortcut is held) to the chosen model; no telemetry; a local model keeps it on the Mac.
