# Niche Content Scout Skill

Turn your AI coding agent (such as Claude Code) into a repeatable weekly niche research workflow that scrapes public posts from target accounts, ranks top outliers in Python, inspects winning hooks and visual formats with parallel sub-agents, and outputs one clean HTML briefing report.

## What's Included
- `SKILL.md` — Drop-in skill instructions for Claude Code or any agent workspace.
- `competitors.example.txt` — Starter list format for public accounts in your niche.
- `rank_outliers.py` — Lightweight Python script that scores and selects the top outlier posts per creator.

## Quick Setup
1. Copy this folder into your project or `~/.claude/skills/niche-content-scout/`.
2. Add 5–15 public creator handles in your niche to `competitors.txt`.
3. Configure your Apify API token as `APIFY_TOKEN` in your local environment (never commit tokens to git).
4. Ask your coding agent:
   ```
   Run the niche-content-scout skill on competitors.txt for the past 7 days and save the HTML report to ./out/weekly-niche-briefing.html
   ```

## Notes
- Works for both short-form reels/videos and carousels.
- Use the briefing to study structure, hooks, and pacing—always write original scripts and angles in your own voice.
