# DRAFT: Content Factory Procedure

Reverse-engineered from the four manual creatives built on Dec 27, 2026:

- **Video 1, GRAM**: 11 free AI skills for Instagram (source: David Ho). First prototype.
- **Video 2, FOOTPRINT**: remove your personal info from people-search sites (source: David Ho).
- **Video 3, EFFECTS**: free effects skill for talking-head clips (source: David Ho).
- **Video 4, POST**: 5 Claude connectors matched to the job (source: David Ho).

This doc turns that manual work into repeatable steps for an automated content factory. It is written for iteration, not as a final spec.

## Overview

- **Stage 1, Sourcing and demand ranking:** collect public reels from Nick Saraev, Jason Cooperson and David Ho, transcribe them, and rank ideas by comment demand. Scripts exist and run on demand. Not scheduled yet.
- **Stage 2, Original remix scripting:** write a new script for each chosen topic with a new hook, wording and structure, plus two endings. Done by hand today. Being turned into the reusable skill `personal-brand-remix-script`.
- **Stage 3, Avatar render and word-level transcription:** render Ken's HeyGen Avatar III and get word timestamps with faster-whisper. The scripts are automated; starting each run is manual. Part of the reusable skill `split-screen-video-factory`.
- **Stage 4, 50/50 split-screen build and dual-platform compositing:** build animation on top, avatar below, word captions on the split line, and output two platform versions plus a real-frame cover. The render and compositing are scripted; each top animation is still hand-coded per video. Being turned into the reusable skill `split-screen-video-factory`.
- **Stage 5, Free resource folder and delivery email:** one GitHub folder per keyword with a README, a SKILL.md and working files, plus a delivery email draft. Built on demand and published after Ken approves.
- **Stage 6, Delivery and publishing prep:** Google Drive handoff, captions, covers and YouTube titles. Manual today; Ken posts the first four himself. Ferryman auto-posting is planned but not wired.

**Status labels used below:**
- **Automated:** a script does it end to end once started.
- **Semi-automated:** scripts do the work, but a person or agent starts each step and checks the result.
- **Manual:** done by hand or by an agent writing something new each time.

## Rules that apply to every stage

- Every remix script must be genuinely original: new hook, new wording, new structure. Never copy or lightly paraphrase the source creator.
- Instagram stays anonymous and public only. Never log into Ken's Instagram from the assistant's computer. Public `yt-dlp` downloads are fine.
- Do not invent stats. Public Instagram only shows a small comment sample, so report total comments and the visible sample separately.
- No politics or dating content.
- HeyGen spend is metered on every run, with a hard cap of $5 per render.
- Nothing is posted publicly without Ken's explicit confirmation of the caption and target platforms.
- Ken posts the first four videos himself. Ferryman posting is for future projects.
- Drafts are marked `DRAFT`.
- Secrets stay in environment variables. Never commit keys, avatar IDs, voice IDs, account IDs or personal emails to this public repo.

---

## Stage 1: Sourcing and Demand Ranking

**What happened:** On Dec 27, public reels from the three reference creators were collected, their metadata and visible comments were pulled, David's videos were transcribed where captions didn't explain the topic, and 62 ideas were ranked into two lists (30 and 32). Ken chose keyword-comment demand over views as the stronger signal.

### Step 1.1: Find the creators' public reels

- **Inputs:** The three creator handles (Nick Saraev, Jason Cooperson, David Ho), a few seed reel IDs, and earlier saved public files.
- **Actions:**
  1. Read each public profile page through a public reader (`r.jina.ai`) without logging in.
  2. Run `crawl_related.py <user> <seed ids>`. It opens each reel's public page, collects the "more posts" reel IDs linked from it, and repeats (up to 45 rounds), newest first.
  3. Add reel IDs found in earlier saved files, public post grids, SocialHipper and web search, because logged-out profile pages redirect to login.
  4. Save the combined list as `ids_<user>.json` and one combined `ids_u.txt` (creator + reel ID per line).
- **Outputs:** 103 public reels: 56 Nick, 28 Jason, 19 David. This is not every reel these creators posted.
- **Automation status:** Semi-automated. The crawl script works, but it was started by hand and the extra ID sources were gathered by hand. **Bridge:** a scheduled job that runs the crawl for each creator daily and saves new IDs to a `sources/` folder in a repo.

### Step 1.2: Pull metadata, captions and visible comments

- **Inputs:** `ids_u.txt`.
- **Actions:**
  1. Run `fetch_meta.sh`. For each reel it calls `yt-dlp --skip-download --write-comments --write-info-json` and saves `meta/<id>.info.json` (caption, total comment count, likes, upload date, and the small public comment sample). It skips reels already saved and waits 1 second between calls.
  2. For reels where `yt-dlp` missed comments, run `fetch_jina.sh` to read the public reel page through `r.jina.ai` and save it to `jina/`.
- **Outputs:** `meta/*.info.json` and `jina/*.md` with captions and comment samples.
- **Automation status:** Automated once started (loop scripts). **Bridge:** call these from the same scheduled job as Step 1.1.

### Step 1.3: Transcribe source videos

- **Inputs:** Source reel audio for videos whose captions don't explain the topic (eight of David's videos, including his two most-commented).
- **Actions:**
  1. Run `dl_david.sh` to download audio only with `yt-dlp -f 'bestaudio/best'` into `vids/`.
  2. Convert to 16 kHz WAV in `wav/` if needed.
  3. Run `transcribe.py` or `transcribe2.py` (faster-whisper `small`, CPU, int8, English) to write timestamped transcripts to `tr/<id>.txt`.
- **Outputs:** Timestamped transcripts used to understand each source video's topic and steps.
- **Automation status:** Automated once started. **Bridge:** run transcription for every new source reel in the scheduled job.

### Step 1.4: Count keyword demand and rank ideas

- **Inputs:** `meta/*.info.json`, older saved comment files, and `jina/*.md`.
- **Actions:**
  1. Run `analyze.py`. It reads the keyword from the caption (`Comment "WORD"`), merges visible top-level comments from all sources, and counts how many visible comments are the keyword (short comments, close spellings, plurals).
  2. Rank reels that ask for a keyword comment by **total comments**, highest first. 102 of the 103 reels asked for a keyword.
  3. Write the ideas file: two lists (ranks 1-30 and 31-62), each idea with a suggested keyword, source link and date, source keyword and offer, source total comments, and observed keyword comments in the sample.
  4. State clearly that exact keyword-drop counts are not available from public Instagram.
- **Outputs:** `analysis.json`, `summary_totals.txt`, and the 62-idea DRAFT list. The top four ideas became Videos 1-4.
- **Automation status:** Semi-automated. Counting and ranking are scripted; writing the idea descriptions and picking videos was done by an agent and reviewed by Ken. **Bridge:** have the job write the ranked list to the repo and send it to Ken; Ken (or the vote dashboard) picks which ideas to produce.

---

## Stage 2: Original Remix Scripting

**Reusable skill:** `personal-brand-remix-script` (in progress). It packages this stage: original remix scripting from creator transcripts with a new hook, wording and structure, plus the two CTA endings.

**What happened:** Video 1 was built first as a style prototype and copied David's edit scene by scene. When Ken checked the scripts, Video 1 and the first draft of Video 2 were too close to the originals. Ken set the standing rule: every remix needs a new hook, wording and structure. Videos 2-4 were then rewritten as original remixes. Video 1 was left as it was, at Ken's choice.

### Step 2.1: Study the source

- **Inputs:** The chosen idea from Stage 1, the source reel (`source/<creator>_<id>.mp4`), a frame sheet (`sheet.png`), its caption, and its transcript.
- **Actions:**
  1. Download the source reel publicly with `yt-dlp`.
  2. Make a contact sheet of frames to see the source's edit style and scene order.
  3. Note the topic, the free resource promised, and the keyword. Take only these. Do not reuse the source's sentences.
- **Outputs:** A short topic brief: what the resource is, what steps it has, and the keyword.
- **Automation status:** Semi-automated. Downloads and frame sheets are scripted; reading and summarizing is agent work. **Bridge:** a standard brief template filled by the agent for each chosen idea.

### Step 2.2: Write the original remix script

- **Inputs:** The topic brief and the original-remix rule.
- **Actions:**
  1. Write a new hook that is not the source's opening line. Example from Video 4: "Before you add another AI tool, decide which job is actually slowing you down."
  2. Use new wording and a new structure (for example, organize by "which job is slowing you down" instead of listing tools in the source's order).
  3. Keep the same useful content: the steps, tools or prompts the free resource actually contains.
  4. Do not invent stats or claims.
  5. End the body with a closing line that leads into the call to action.
  6. Compare the draft against the source transcript. If lines or structure are close, rewrite.
  7. Save as `script-remix-DRAFT.md`.
- **Outputs:** One DRAFT script per video. Final lengths were about 47-52 seconds per version.
- **Automation status:** Manual (agent-written, Ken-reviewed). **Bridge:** the `personal-brand-remix-script` skill, with the rule, the checks, and examples from Videos 2-4, so each script is produced and checked the same way. The Instagram skill post Ken shared earlier was kept as a reference only.

### Step 2.3: Write the two endings

- **Inputs:** The keyword.
- **Actions:**
  1. Instagram/Facebook ending: "Comment KEYWORD and I'll DM it to you."
  2. TikTok/X/YouTube Shorts ending: "Drop KEYWORD in my Beacons, link in my bio."
  3. Add both endings to the script file under the body.
- **Outputs:** Body text plus two short endings.
- **Automation status:** Manual but fully rule-based. **Bridge:** generate both endings automatically from the keyword.

---

## Stage 3: Avatar Render and Word-Level Transcription

**Reusable skill:** `split-screen-video-factory` (in progress). It packages this stage together with Stage 4: the 50/50 split-screen HeyGen Avatar III render, Whisper word timestamps, Playwright HTML/SVG top animation, FFmpeg dual-platform compositing, and the real-frame cover.

### Step 3.1: Render the avatar clips in HeyGen

- **Inputs:** The approved script body and two endings; `$HEYGEN_API_KEY`; Ken's straight-to-camera yellow/cream quarter-zip Digital Twin look (`<HEYGEN_AVATAR_LOOK_ID>`) and his clean cloned voice (`<HEYGEN_VOICE_ID>`). Never use the old green-sweater avatar.
- **Actions:**
  1. Check the wallet balance first (`GET /v3/users/me`) and save it.
  2. Submit jobs to `POST /v3/videos` with: `type: avatar`, `engine: avatar_iii`, `resolution: 720p`, `aspect_ratio: 9:16`, `fit: contain`, `output_format: mp4`, voice speed 1.05.
  3. Video 1 method: one full clip with the Instagram ending, plus a separate Beacons ending clip.
  4. Videos 2-4 remix method (better for reuse): three clips per video, the **body**, the **Instagram ending**, and the **Beacons ending**. One batch script rendered all nine clips for the three videos.
  5. Poll `GET /v3/videos/{id}` every 5-6 seconds until each job is completed or failed, then download the MP4s.
  6. Check the balance again and record spend. Stop if a run would pass the $5 cap.
- **Outputs:** `heygen_remix_body.mp4`, `heygen_remix_ig_cta.mp4`, `heygen_remix_beacons_cta.mp4` per video, plus saved request and status JSON.
- **Actual spend:** Video 1 was $0.57. The rewritten Videos 2-4 cost $1.59 together, about $0.53 per video.
- **Automation status:** Automated once started (submit, poll, download, meter spend). **Bridge:** one shared render script that takes a script JSON (body + two endings) and enforces the $5 cap before submitting.

### Step 3.2: Get word-level timestamps

- **Inputs:** The downloaded HeyGen MP4s.
- **Actions:**
  1. Extract 16 kHz mono audio with FFmpeg.
  2. Run faster-whisper `small` (CPU, int8, English) with `word_timestamps=True`.
  3. Save `words_<clip>.json` with duration, segments and a word list (word, start, end).
  4. Note misheard words for fixing in Stage 4 (for example "cloud" or "clawed" for "Claude", and "gram" spellings).
- **Outputs:** Word timestamps for the body and both endings, used for the split-line captions and for timing the top animation.
- **Automation status:** Automated once started. **Bridge:** chain it right after the HeyGen download.

---

## Stage 4: 50/50 Split-Screen Animation Build and Dual-Platform Compositing

**Reusable skill:** `split-screen-video-factory` (in progress). See the Reusable Skills section below.

**What happened:** Ken asked for David's elegant, professional edit style instead of the earlier childish blue sky-and-stars look, and for a 50/50 split so Instagram and TikTok captions at the bottom don't cover his face. Build animation goes on top, Ken's avatar below.

### Step 4.1: Prepare the bottom half (avatar)

- **Inputs:** Avatar clips from Stage 3.
- **Actions:**
  1. Videos 2-4: join body + Instagram ending into `remix_full_ig.mp4`, and body + Beacons ending into `remix_full_beacons.mp4`, with FFmpeg `concat` (25 fps, 48 kHz audio).
  2. Video 1: the Instagram version used the full clip; the Beacons version was made by cutting the full clip at the splice point (48.60 s) and appending the Beacons ending clip.
  3. Crop the 720x1280 avatar to `720:880:0:155`.
  4. Make a blurred background: scale to 1080x960 and `boxblur=24:2`.
  5. Scale the sharp avatar to 786x960 and lay it centered over the blur, using a feathered side mask (786x960, 44 px fade on each side) so the edges blend.
- **Outputs:** `remix_bottom_ig.mp4` and `remix_bottom_beacons.mp4`, each 1080x960.
- **Automation status:** Automated (scripted in `compose_remix.py`).

### Step 4.2: Build the top animation

- **Inputs:** The remix script, word timestamps, the keyword, and David's style reference.
- **Actions:**
  1. Write one HTML file per video (`remix_top.html`) sized 1080x960, with scenes that match the script beat by beat.
  2. Style rules: warm cream backgrounds (`#FAF9F5`, `#F5F3EE`, `#F1EEE6`), deep charcoal (`#141416`), terracotta accent (`#D96B43`), white cards with soft shadows; Inter for text and JetBrains Mono for keywords and code-like labels; no italic serif; no invented stats.
  3. Drive every frame from time: `window.renderAt(t)` sets each element's position and opacity for time `t`, with eased motion.
  4. Split the animation into segments: `window.SEGMENT='body'` for the shared part, and `window.SEGMENT='cta'` with `window.CTA_MODE='ig'` or `'beacons'` for the ending card.
  5. Ending card, Instagram mode: "Follow @kennethyoungbuilds" and "Comment the keyword", with the keyword typed into a mono box, footer "Comment KEYWORD and I'll DM it to you".
  6. Ending card, Beacons mode: "Open the link in my bio" and "Drop the keyword", footer "Drop KEYWORD in my Beacons, link in my bio".
  7. Render frames with headless Chrome through Playwright (viewport 1080x960, wait for fonts), screenshot each frame at 25 fps, and pipe PNGs into FFmpeg (libx264, CRF 16).
  8. Make preview stills and a contact sheet, and check the scenes before the full render.
- **Outputs:** `remix_top_ig.mp4` and `remix_top_beacons.mp4`, each 1080x960, plus preview stills.
- **Automation status:** Semi-automated. Frame rendering is automated; the HTML animation is hand-coded for each video. **Bridge:** a template library of reusable scenes (title card, numbered list, step cards, tool cards, checklist, ending card) filled from a JSON scene spec generated from the script and word timestamps.

### Step 4.3: Composite the 50/50 video with split-line captions

- **Inputs:** Top and bottom halves for each mode, and word timestamps.
- **Actions:**
  1. Stack top over bottom with FFmpeg `vstack` to make 1080x1920.
  2. Build a 1080x80 caption overlay per frame: a thin seam line at the split, and one word at a time in a rounded pill (Inter bold 34 px, white text on charcoal `#121216`; the keyword pill is terracotta `#D96B43`).
  3. Overlay the caption strip at y=920 so it sits on the split line, clear of platform captions.
  4. Time captions from the word timestamps; shift ending words by the body duration.
  5. Fix known Whisper mishearings (Claude, the keyword) before drawing.
  6. Encode libx264 CRF 18, AAC 192k, `+faststart`. Keep the avatar audio.
- **Outputs (all 1080x1920, 25 fps):**
  - `<video>-IG-FB-DRAFT.mp4` for Instagram and Facebook.
  - `<video>-TT-X-YT-DRAFT.mp4` for TikTok, X and YouTube Shorts.
- **Automation status:** Automated. Both platform versions come out of one run (`compose_remix.py` handled all three remix videos in one pass).

### Step 4.4: Extract the cover

- **Inputs:** The finished Instagram/Facebook version.
- **Actions:**
  1. Grab one real frame with FFmpeg (`-ss <t> -frames:v 1`), at about 1.4-1.6 s for Videos 2-4.
  2. Use a natural frame of Ken's face. Do not use an AI-generated portrait or smile; Ken does not need to be smiling.
  3. Ken later asked about covers based on Nick's covers, then canceled that, so the real-frame covers stayed.
- **Outputs:** `<video>-cover-DRAFT.png`, 1080x1920, one per creative.
- **Automation status:** Automated (part of the compose script), with a quick visual check.

### Step 4.5: Quality check

- **Inputs:** Final MP4s, covers, preview sheets.
- **Actions:** Check resolution and length with `ffprobe`; review stills for layout, spelling, caption timing, style and the correct ending on each version; confirm the script is an original remix.
- **Outputs:** Approved DRAFT files ready for Ken's review.
- **Automation status:** Manual review by an agent and then Ken. **Bridge:** automated checks for size, length, audio and caption timing, plus an agent review of stills, with Ken's approval kept as the final gate.

---

## Stage 5: Free Resource Folder Generation and Delivery Email Prep

**What happened:** After the videos, Ken asked for the free assets for all four videos, to send after people drop their emails. Four folders were built, tested, zipped for review, and later published to this repo (commit "Add GRAM, FOOTPRINT, EFFECTS and POST resources", Dec 27).

### Step 5.1: Build one resource folder per keyword

- **Inputs:** The video's promise, the remix script, and the existing folder pattern in this repo (`freefall-setup/`, `app-idea-checklist/`).
- **Actions:**
  1. Create a folder named for the resource: `instagram-skills-gram/`, `footprint-removal/`, `claude-effects-skill/`, `claude-connectors-post/`.
  2. Write `README.md`: title, "From the video: Comment KEYWORD", a plain-English summary, the fastest setup (one prompt for an AI agent), and manual steps.
  3. Write `SKILL.md` so the folder works as an Agent Skill.
  4. Add the working content:
     - GRAM: 11 skill folders under `skills/`, a hook-formulas reference, and `templates/` (voice, week plan).
     - FOOTPRINT: `prompts.md` with the 4 prompts, and `templates/` (removal tracker CSV, weekly checklist).
     - EFFECTS: `effects.py`, `requirements.txt`, with 7 effects.
     - POST: setup for the 5 connectors.
  5. Keep claims matched to what the files actually do. No Instagram password is needed for the GRAM skills.
- **Outputs:** Four complete resource folders.
- **Automation status:** Manual (agent-built on request). **Bridge:** a folder template plus an agent step that writes the resource from the script, followed by Ken's review.

### Step 5.2: Test the resource

- **Inputs:** The built folders.
- **Actions:** Run the code where there is code. For EFFECTS, render each effect on a sample clip and save sample outputs and frame checks. Check links, file names and instructions.
- **Outputs:** `test-output/` samples (effect clips and check frames).
- **Automation status:** Semi-automated. Tests were run by hand per resource. **Bridge:** a test checklist per resource type, run automatically before review.

### Step 5.3: Package for review and publish after approval

- **Inputs:** The four folders, draft README additions, delivery emails.
- **Actions:**
  1. Draft the rows to add to the root README (resource link, keyword, one-line description).
  2. Zip everything for Ken to review.
  3. After Ken approves, add the folders and README rows, commit, and push to `main`.
- **Outputs:** Published folders at `https://github.com/BetterCoding369/ai-agent-workflows/tree/main/<folder>`.
- **Automation status:** Semi-automated. Git access works; publishing waits for Ken's approval. **Bridge:** a pull request per resource that Ken approves before merge.

### Step 5.4: Draft the delivery email

- **Inputs:** The keyword, the folder link, and the approved 5-part keyword delivery email format (Dec 24).
- **Actions:**
  1. Write one email per keyword: subject, folder link, a 30-second quick-start prompt, a short bonus line, and one reply question.
  2. Leave out the soft-sell line. Under the Keyword-Vote Pre-Sell Model (Dec 27), everyone gets the free resource right away, and only the keywords Ken manually picks from the daily morning report later get a separate 3-day sequence ending in the $29 pre-order.
  3. Mark links as placeholders until the folder is published.
  4. Keep funnel roles straight: Instagram/Facebook keyword comment goes to a ManyChat DM and email capture; TikTok, X and YouTube Shorts go to the Beacons email signup; MailerLite sends the email. Beacons is only the bio page.
- **Outputs:** `<KEYWORD>-delivery-email-DRAFT.md` for GRAM, FOOTPRINT, EFFECTS and POST, plus delivery notes.
- **Automation status:** Manual drafts. Not loaded into MailerLite yet. **Bridge:** after approval, load each email into its MailerLite keyword group and send a test to Ken first.

---

## Stage 6: Delivery and Publishing Prep

### Step 6.1: Hand off the videos (what happened manually)

- **Inputs:** Eight MP4s (four creatives, two versions each) and four covers.
- **Actions:**
  1. Chat downloads only gave Ken the first file, so the videos were uploaded to Ken's linked Google Drive folder for the remix videos.
  2. The six Videos 2-4 files went up first as a zip, then Video 1's two versions were added to the same folder as separate files.
- **Outputs:** All eight videos in one Drive folder for Ken to download and post.
- **Automation status:** Manual/agent-run upload on request. **Bridge:** an automatic upload step after rendering, or skip Drive once Ferryman posting is live.

### Step 6.2: Write posting captions, covers and titles

- **Inputs:** The four creatives, keywords, and covers.
- **Actions:**
  1. Write two captions per creative: Instagram/Facebook asks viewers to comment the keyword (GRAM, FOOTPRINT, EFFECTS, POST); TikTok/YouTube Shorts points to Beacons.
  2. For X, give a pinned self-reply with the keyword instruction. For YouTube Shorts, give a pinned comment.
  3. Pair each creative with its real-frame cover, in the same order as the captions.
  4. Draft high-click YouTube Shorts titles, and flag any title that promises more than the resource delivers, with a more accurate alternative.
  5. Remind Ken that delivery links only work after the resources are published.
- **Outputs:** DRAFT captions, pinned reply/comment text, covers and YouTube titles for Ken to post manually.
- **Automation status:** Manual (agent-drafted, Ken-approved). **Bridge:** generate captions, pinned text and titles from the script and keyword, then hold them for Ken's approval.

### Step 6.3: Future auto-posting through Ferryman

- **Inputs:** Final MP4s, approved captions, covers, titles, `$FERRYMAN_API_KEY`, and Ferryman account IDs (`<FERRYMAN_ACCOUNT_ID>` per platform).
- **Actions (planned, not built):**
  1. Upload the MP4 with `POST /api/v1/media`.
  2. Create the post with `POST /api/v1/posts`, using the right version per platform: IG-FB version for Instagram and Facebook; TT-X-YT version for TikTok, X and YouTube Shorts. Set per-platform captions, cover and YouTube title.
  3. Run with `dryRun: true` first to check the request without publishing.
  4. Connected accounts: Instagram, TikTok, YouTube, Facebook, X. LinkedIn is not connected.
  5. Keep the approval gate: nothing goes live until Ken confirms the caption and target platforms.
- **Outputs:** Scheduled or published posts, only after approval.
- **Automation status:** Not built. The Ferryman API and key are available; the bridge from rendered files to Ferryman still needs to be written.

---

## Reusable Skills

The two manual workflows behind this pipeline are being turned into reusable skills, so each run follows the same steps:

- **`personal-brand-remix-script`** covers Stage 2. Input: the source creator's transcript, caption and topic brief. Output: an original remix script with a new hook, wording and structure, plus the two CTA endings (Instagram/Facebook comment ending and TikTok/X/YouTube Shorts Beacons ending). It includes the originality check against the source.
- **`split-screen-video-factory`** covers Stages 3 and 4. Input: the approved remix script. Output: the HeyGen Avatar III clips, Whisper word timestamps, the 50/50 split-screen video (build animation on top, avatar below, captions on the split line) in both platform versions, and a real-frame cover.

Both skills are now live in Grok Bot's native **shared skill library** (`scope: user`), so **Personal Brand**, **Scout**, and **Studio** can all discover and invoke them directly by name.

## Team and Ownership Split

**Personal Brand** manages the pipeline across two sides — a **shared Grok Bot worker pool (Scout and Studio)** for content production and **Claude** for backend and funnel wiring. GitHub (`BetterCoding369/ai-agent-workflows`) is the clean handoff boundary between them.

- **Personal Brand (manager):**
  - Sets priorities, balances daily batch assignments between Scout and Studio, coordinates handoffs with Claude, and holds Ken's approval gates before resources go public or videos post.
- **Scout and Studio — shared Grok Bot worker pool (Stages 1 through 6):**
  - Not fixed-role bots. Both Scout and Studio execute the full Grok Bot pipeline: sourcing and demand ranking (Stage 1), original remix scripting via `personal-brand-remix-script` (Stage 2), 50/50 split-screen rendering and dual platform versions via `split-screen-video-factory` (Stages 3 and 4), free resource folder generation (Stage 5), and delivery prep / future Ferryman posting after approval (Stage 6).
- **Claude — backend worker (wiring and email mapping):**
  - Owns the funnel backend wiring (Beacons/ManyChat -> Zapier -> Google Sheet -> MailerLite), sends Ken the daily morning keyword-drop report, and wires the 3-day email sequence only for keywords Ken manually selects.
- **Shared skills (live):**
  - Both `personal-brand-remix-script` and `split-screen-video-factory` are live in Grok Bot's native shared skill library, directly invocable by Personal Brand, Scout, and Studio.
- **Shared handoff point (GitHub):**
  - Neither side reaches across into the other's runtime. Scout and Studio write resource folders and pipeline artifacts to GitHub; Claude reads those repo folders and keywords to wire the backend and email sequences.

### Workload Allocation (Day-Prior Model)

The pipeline runs on a **generate-today, post-tomorrow** cadence rather than mid-day parallel execution, so tomorrow's full slate is finished and verified before posting windows open:

- **Day-prior generation (dynamic equal-split pool, 6:00 PM ET cutoff):** All production for tomorrow's slate — remix scripting, free resource folders, HeyGen Avatar III renders, 50/50 split-screen animations, dual-platform MP4s, real-frame covers, captions, and titles — finishes the day before by the default **6:00 PM ET (`18:00`) day-prior cutoff** (`day_prior_cutoff_et`). Personal Brand sets the daily target count (whether 8, 16, 32, 50, or any other size) and recalculates an equal 50/50 split between Scout and Studio each day rather than fixing a hardcoded count per bot, with one owner per job ID so nothing is duplicated.
- **Next-day scheduling and posting:** The next day, one bot schedules and posts the ready queue on time (via Ferryman once built, keeping Ken's approval gate) while the pool focuses on generating the following day's batch.
- **Light background sourcing:** Sourcing and demand ranking for the day after next runs in parallel as a lightweight background task so the ranked idea queue stays stocked a day ahead without bottlenecking production.
- **Dynamic rebalance:** If either bot hits a retry or slow render during the day-prior build, Personal Brand shifts the next queued creative to the free bot so the full batch finishes before tomorrow.
- **To finalize next:** Exact queue format in GitHub, cutoff time for the day-prior batch, trigger rules at each handoff boundary, and completion notifications back to Personal Brand.

### Claude Handoff Mechanism

Scout, Studio, and Claude never message each other directly in real time. All coordination happens asynchronously through a three-piece contract in `BetterCoding369/ai-agent-workflows`:

1. **Fixed `ready-to-wire/` directory:** Every finished day-prior batch from Scout or Studio lands in a fixed repo folder (for example, `ready-to-wire/YYYY-MM-DD/`).
2. **Batch manifest file (`manifest.json`) & per-video sidecars:** Each batch folder includes a `manifest.json` validated against [`ready-to-wire/manifest.schema.json`](./ready-to-wire/manifest.schema.json) (and every rendered video has a matching `<video-basename>.json` sidecar beside it) listing each creative, its target keyword, its free resource folder path, both platform file paths (`IG-FB` and `TT-X-YT`), `status`, `owner_bot`, `target_post_date`, and `email_sequence_slot`.
3. **Automated watch on Claude's side:** Claude's automation watches `ready-to-wire/` through a GitHub webhook or scheduled pull per [`ready-to-wire/CLAUDE_WATCHER_SPEC.md`](./ready-to-wire/CLAUDE_WATCHER_SPEC.md). As soon as a new manifest appears, Claude wires the batch into the backend — MailerLite email-sequence triggers, Beacons/Zapier keyword links, and the daily morning keyword-drop report — without any live bot-to-Claude messaging.

### Winner Selection: Morning-Report Model (Temporary Plan)

Instead of triggering the 3-day pre-order sequence automatically at a fixed vote threshold, winner selection runs on a manual daily review (**temporary plan, subject to change**):

1. **Daily morning report from Claude:** Claude emails Ken each morning with a ranking of every active video, its keyword, and its total keyword drop count.
2. **Manual pick by Ken:** Ken reviews the report and manually chooses which keywords proceed.
3. **Selective 3-day email sequence:** Only the keywords Ken selects trigger the 3-day email sequence ending in the $29 pre-order. Every other keyword only delivers its free resource with no sales sequence.

## End-to-End Orchestration

- Today each stage is started by hand, and files move between stages by folder.
- Zapier and Make are **not** connected to this GitHub repo. Zapier is only used on the email funnel side (Beacons, ManyChat, MailerLite).
- A scheduled routine or GitHub Actions is the cleaner and cheaper bridge for the content factory: run sourcing on a schedule, commit new sources and rankings, and trigger the next stage after each approval.
- Suggested gates that stay human: Ken picks ideas, approves scripts, approves resources before publishing, and approves captions and platforms before posting.
- Suggested job folder per video: `source/`, `script-remix-DRAFT.md`, `api/`, `work/`, `out/`, `preview/`, `resource/`, `delivery/`.

## Automation Summary

- **Stage 1, Sourcing:** scripts work on demand. Needs a schedule and a place to store results.
- **Stage 2, Remix scripting:** manual. Being packaged as the `personal-brand-remix-script` skill with the originality check.
- **Stage 3, Avatar and transcription:** automated once started. Being packaged in the `split-screen-video-factory` skill, with one shared runner and the spend cap.
- **Stage 4, Split-screen and platform versions:** compositing and both versions are automated; top animations are hand-coded. Being packaged in the `split-screen-video-factory` skill; full automation still needs a scene template library driven by JSON.
- **Stage 5, Resources and emails:** built on demand, published after approval. Needs templates, tests and a review pull request.
- **Stage 6, Delivery:** manual Drive handoff and manual posting. Needs the Ferryman bridge with `dryRun` and Ken's approval gate.
- **Orchestration:** not connected. Needs a scheduled routine or GitHub Actions.
