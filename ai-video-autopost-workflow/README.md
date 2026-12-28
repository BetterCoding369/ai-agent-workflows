# AI Video Autopost Workflow (Claude Code + Unified Posting API)

Stop manually uploading the same finished video across five social apps. Connect your social profiles once inside a unified posting API (such as [Zernio](https://zernio.com)), open this starter folder in Claude Code, and let your coding agent locate a finished clip, transcribe it, draft a platform-ready caption, and schedule or publish it.

## What's Included
- `SKILL.md` — Drop-in Claude Code workflow instructions for transcribing, captioning, and publishing finished videos.
- `.env.example` — Safe environment variable template (never commit real API keys).

## 3-Step Setup
1. Sign in to [Zernio](https://zernio.com) (docs: https://docs.zernio.com/products/posting), connect your social profiles under **Connections**, and create one API key.
2. Copy this folder to your workspace and open it in **Claude Code**.
3. Set `ZERNIO_API_KEY` in your local `.env` (gitignored) and ask Claude Code:
   ```
   Verify my connected social profiles and help me test a dry-run post first.
   ```

## Example Prompt
```
Find the latest finished video in ./exports, transcribe it, write a concise platform-ready caption, and schedule it to TikTok for tomorrow at 10:00 AM ET.
```
