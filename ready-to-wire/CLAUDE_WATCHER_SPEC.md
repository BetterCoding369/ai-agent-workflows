# Claude GitHub Watcher Specification (`ready-to-wire/`)

This document defines the asynchronous handoff contract between the **Grok Bot content pool** (**Personal Brand**, **Scout**, and **Studio**) and **Claude** (backend funnel wiring and email sequence mapping).

There is **no direct real-time messaging** between the Grok bots and Claude. GitHub (`BetterCoding369/ai-agent-workflows`) is the sole handoff boundary.

---

## 1. Trigger Mechanism (Webhook or Scheduled Pull)

Claude's automation watches `ready-to-wire/` on `main` using either:

- **GitHub Webhook (recommended):** Subscribe to `push` events on `main` filtered to paths matching `ready-to-wire/*/manifest.json`.
- **Scheduled Pull (fallback):** Poll `git pull origin main` every 15 minutes (and right after the **6:00 PM ET / `18:00`** day-prior cutoff) to detect new or updated `ready-to-wire/YYYY-MM-DD/manifest.json` files.

Every manifest pushed to `ready-to-wire/` is automatically schema-validated by [`validate-ready-to-wire.yml`](../.github/workflows/validate-ready-to-wire.yml) against [`manifest.schema.json`](./manifest.schema.json).

---

## 2. Fields Claude Reads from `manifest.json`

For each batch file at `ready-to-wire/YYYY-MM-DD/manifest.json`:

| Field | Purpose |
|---|---|
| `batch_date` | Date the batch was produced (day prior). |
| `target_post_date` | Date the batch is scheduled to post. |
| `day_prior_cutoff_et` | Production deadline in ET (default `"18:00"` = 6:00 PM ET). |
| `daily_target_count` | Total creatives in the batch (dynamically split 50/50 between `Scout` and `Studio`). |
| `creatives[*].creative_id` | Unique ID per creative (one owner bot per creative). |
| `creatives[*].keyword` | Uppercase trigger keyword (e.g., `GRAM`, `FOOTPRINT`, `EFFECTS`, `POST`). |
| `creatives[*].resource_folder` | Repo-relative path to the public free resource folder (`https://github.com/BetterCoding369/ai-agent-workflows/tree/main/<resource_folder>`). |
| `creatives[*].status` | Lifecycle state: `draft` -> `ready_to_wire` -> `wired` -> `scheduled` -> `posted`. |
| `creatives[*].email_sequence_slot` | Starts as `"free_resource_only"`. Changes to `"selected_for_3day_sequence"` only after Ken manually picks the keyword from the morning report. |
| `creatives[*].versions[*]` | Exact two platform sidecars (`IG-FB` and `TT-X-YT`) with `file_paths.video`, `file_paths.cover`, and `file_paths.resource_folder`. |

---

## 3. Backend Wiring Steps (When `status == "ready_to_wire"`)

For every creative in `manifest.json` with `status: "ready_to_wire"`:

1. **MailerLite Keyword Group & Free Delivery Email:**
   - Ensure a MailerLite subscriber group exists for `<keyword>`.
   - Load the 5-part keyword delivery email (subject, public GitHub `resource_folder` link, 30-second quick-start prompt, short bonus line, one reply question) into the instant automation for that group.
   - **Rule:** Do **not** attach any sales sequence yet when `email_sequence_slot == "free_resource_only"`.
2. **ManyChat -> Zapier -> MailerLite (for `IG-FB` version):**
   - Map Instagram & Facebook comment keyword `<keyword>` to the ManyChat DM flow that captures email and pushes the subscriber into the MailerLite `<keyword>` group via Zapier.
3. **Beacons -> Zapier -> MailerLite (for `TT-X-YT` version):**
   - Map the Beacons keyword form / link-hub entry for `<keyword>` to Zapier -> MailerLite `<keyword>` group.
   - Keep funnel roles strict: **Beacons is only the bio page / link hub**; **MailerLite sends all emails**.
4. **Google Sheet Vote / Drop Log:**
   - Register `creative_id` and `keyword` in the keyword-drop tracking sheet so daily drop counts aggregate cleanly.

---

## 4. Winner Selection: Morning-Report Model (Temporary Plan)

> **Status:** Temporary plan, subject to change. Replaces the earlier automatic vote-threshold trigger.

1. **Daily Morning Report Email:** Each morning, Claude emails Ken a ranked summary table listing every active video, its `keyword`, and its **total keyword drop count** across Instagram/Facebook (ManyChat) and TikTok/X/YouTube Shorts (Beacons).
2. **Manual Pick by Ken:** Ken reviews the morning report and manually replies with which keywords should proceed.
3. **Selective 3-Day Email Sequence:**
   - Only for keywords Ken explicitly selects, Claude updates `email_sequence_slot` to `"selected_for_3day_sequence"` and enrolls that keyword's MailerLite group into the 3-day pre-order sequence ending in the $29 pre-order.
   - Every unselected keyword remains `"free_resource_only"` and delivers only the free GitHub resource.

---

## 5. Updating `status` (`ready_to_wire` -> `wired`)

Once backend wiring for a creative (or full batch) is verified:

- **Option A (Repo state commit/PR — preferred):** Update `status` from `"ready_to_wire"` to `"wired"` on the wired creative(s) and their `versions[*]` inside `ready-to-wire/YYYY-MM-DD/manifest.json`, and commit/PR back to `main` with message `wire(<batch_date>): mark <KEYWORDS> wired`.
- **Option B (External state store):** Record `(batch_date, creative_id, keyword, commit_sha)` in Claude's local/backend state table to guarantee idempotency if a webhook replays.

---

## 6. Security & Public Repo Hygiene

This repository (`BetterCoding369/ai-agent-workflows`) is **PUBLIC**. Neither the Grok bots nor Claude may ever commit:
- API keys, OAuth tokens, webhook secrets, or Bearer tokens (always use environment variables)
- Private HeyGen avatar/voice IDs or Ferryman account IDs
- Personal email addresses or subscriber lists
