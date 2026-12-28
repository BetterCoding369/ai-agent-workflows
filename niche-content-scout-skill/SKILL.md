---
name: niche-content-scout
description: Scrape the past 7 days of public posts from a target list of niche accounts, rank top outliers in Python, analyze hooks and visual formats in parallel, and write a clean HTML briefing report.
---

# Niche Content Scout

## Inputs
- `competitors.txt` (one public account URL or handle per line)
- Lookback window (default: 7 days)
- Top posts per creator (default: 3)

## Phase 1 — Scrape & Rank Outliers
1. Read `competitors.txt` (or accept an ad-hoc list of public accounts from the user).
2. Fetch the last 7 days of public posts (reels and carousels) via Apify using `$APIFY_TOKEN`.
3. Save raw JSON to `./work/raw_posts.json`.
4. Run `python3 rank_outliers.py ./work/raw_posts.json ./work/top_outliers.json --top-k 3`.

## Phase 2 — Parallel Sub-Agent Format & Hook Audit
For each winning post in `./work/top_outliers.json`, fan out a sub-agent to extract:
- **Spoken / Text Hook (first 3 seconds or slide 1)**
- **Format Type** (talking head, split-screen demo, screen recording, carousel checklist, etc.)
- **Transcript vs. Visual Pairing** (what is shown on screen during each beat)
- **CTA Structure** (comment keyword, bio link, save/share prompt)
- **Original Remix Angle** (how to teach the core concept from scratch without copying phrasing)

## Phase 3 — Synthesize HTML Briefing
Combine all sub-agent notes into `./out/weekly-niche-briefing.html`:
- Top 5 recurring hooks and why they hold attention
- Winning visual formats grouped by Reels vs. Carousels
- 3 original next-post concepts with fresh hooks and visual plans
