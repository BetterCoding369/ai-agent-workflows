# Open-Source Instagram DM Automation (FewChat)

A clean, verified setup guide for **FewChat** — an open-source, self-hosted ManyChat alternative for Instagram that runs on your own Cloudflare account through Instagram's official API, with zero per-contact pricing.

- **Official Repository:** [github.com/jasonc00person/fewchat](https://github.com/jasonc00person/fewchat)
- **What it replaces:** Per-contact Instagram DM automation subscriptions (comment-to-DM, story replies, DM keywords, visual flow builder, live inbox)
- **Cost transparency:** The software is free and open source, and setting up or testing it is free. For real live use, you need **Cloudflare's Workers Paid plan ($5/month)** — no per-contact fees.

---

## What You Get Out of the Box

- **Comment-to-DM triggers:** Auto-DM a link when someone comments your keyword on a post or reel, with an optional public comment reply.
- **Story & DM automations:** Trigger flows from story replies, story mentions, inbound DM keywords, or first messages.
- **Visual flow builder:** Drag-and-drop messages with buttons, quick replies, delays, conditions, A/B splits, and tags.
- **Live inbox & contacts:** Every conversation and contact sits in your own Cloudflare database — searchable and replyable by hand anytime.
- **Reliable sending:** Queues messages under Instagram's hourly limits with retries and missed-comment recovery.
- **Optional AI replies (beta):** Off by default; everything above works without it.

---

## Prerequisites Checklist

Before starting, make sure you have:

- [ ] **Instagram Professional Account** (Business or Creator — free; switch in Instagram app: Settings -> Account type and tools)
- [ ] **Facebook Account** (free — used once to register your Meta app)
- [ ] **Facebook Page linked to your Instagram** (free — setup can link an existing page or create an empty one)
- [ ] **Cloudflare Account** (free to test; upgrade to **Workers Paid — $5/month** at [dash.cloudflare.com](https://dash.cloudflare.com) -> Workers & Pages -> Plans for live automations)
- [ ] **Node.js 22+** installed locally (free — [nodejs.org](https://nodejs.org))

Plan ~45 minutes for first-time setup (mostly clicking through Meta's developer portal using the step-by-step values setup generates for you).

---

## Quick Setup Commands

Never paste private API keys or Meta App secrets into public chats. Enter credentials only in your local terminal or the provider's own page.

### 1. Clone the repository

```bash
git clone https://github.com/jasonc00person/fewchat.git
cd fewchat
```

### 2. Run setup (guided or with your coding agent)

**Option A — Run the interactive setup command yourself:**

```bash
npm run setup
```

It asks three basic questions (Instagram username, name/business, contact email), creates your Cloudflare database and queue, deploys FewChat to your own URL, and generates `MY-SETUP.md` with every Meta Developer Portal click pre-filled.

**Option B — Let your AI coding agent walk you through it:**
Open your coding agent (such as Claude Code, Codex CLI, or Cursor) inside the `fewchat/` folder and prompt:

```text
set this up
```

You can stop and resume `npm run setup` at any point — it picks up right where you left off.

### 3. Verify your live setup

```bash
npm run check
```

Confirms your Cloudflare Worker, database, and Meta webhook connection are all healthy.

---

## Launch Your First Comment-to-DM Flow

1. Open your FewChat console URL (saved in `MY-SETUP.md`).
2. Go to **Automation -> New Automation** and choose **Comment keyword -> DM link**.
3. Select the post or reel (or all posts) and enter your keyword (for example, `GUIDE`).
4. Write the DM copy and attach your link button.
5. Click **Test** to get a 3-digit test code, DM it from another account to verify the flow, then click **Publish**.

---

## Everyday Maintenance Commands

- `npm run check` — Diagnose your live setup and surface anything that needs attention.
- `npm run update` — Pull the latest FewChat release and redeploy without touching your settings.
- `npm run preview` — Open a local practice console with sample data before going live.
- `npm run setup` — Safe to re-run anytime you update a setting or rotate a key.
