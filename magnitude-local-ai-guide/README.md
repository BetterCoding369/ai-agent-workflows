# Run Big AI Models on Your Own Laptop with Magnitude

> DRAFT — Free resource for keyword LOCAL

Magnitude is a free, open-source tool that runs open AI models on your own Mac or PC.

- Official GitHub repository: https://github.com/magnitudedev/magnitude
- Website and downloads: https://magnitude.dev/download
- License: Apache-2.0

## What it does

- Spreads a model across your graphics card, memory (RAM), and storage (SSD).
- For large sparse models, only a small part of the model (about 5%) is active for each word, according to Magnitude's official documentation.
- Checks your computer and recommends models before you download anything.
- Connects with one click to apps such as Claude Code, Codex, and Cline.

## Setup

1. Download the installer for macOS, Windows, or Linux from https://magnitude.dev/download. On a Mac, you can also run:

```bash
brew install --cask magnitude
```

2. Open Magnitude. It checks your computer and recommends models for your hardware.
3. Make sure you have enough free disk space, then download the model you want to use.
4. Connect Magnitude to the AI app you already use.
5. Start using it. Once a model is downloaded, Magnitude can run without an internet connection.

More details are in the official GitHub repository linked above.

## Supported hardware

- Apple Silicon, NVIDIA, AMD, or Intel graphics, or CPU only.
- The graphics card must fit at least the part of the model that is active. More memory and a faster SSD make it run faster.
