# Claude Humanizer Skill (/human) — Free Setup Guide

**From the video: "Comment HUMAN"** · [Back to all resources](../README.md)

Asking an AI to "sound more human" rarely fixes robotic phrasing on its own. A cleaner approach is to give **Claude** an explicit list of documented AI writing tells—starting from Wikipedia's public **Signs of AI writing** guide—and package those rules into a reusable custom skill with Claude's built-in `/skill-creator`.

Once saved, you can invoke `/human` before any draft, email, post, or outline so Claude avoids common AI giveaways without you re-explaining your rules in every chat.

---

## Verified Links

- **Claude (Anthropic):** https://www.anthropic.com/claude
- **Wikipedia — Signs of AI writing:** https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
- **Anthropic Agent Skills Overview:** https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills/overview
- **Anthropic Official Skills Repository (includes `skill-creator`):** https://github.com/anthropics/skills

---

## Step-by-Step Setup

### Step 1 — Pull the AI writing tells into Claude

Open a fresh chat in [Claude](https://www.anthropic.com/claude) and paste this prompt:

```text
I want to build a strict writing rulebook so my drafts sound like clear, natural human writing instead of generic AI copy.

Review Wikipedia's "Signs of AI writing" guide (https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) and list the concrete patterns editors flag, grouped into:
1. Overused vocabulary and hollow filler openers
2. Punctuation and formatting tells (like heavy em dashes or stacked bullets)
3. Structural habits (like forced three-part lists and repetitive sentence rhythm)
4. Tone habits (like inflated claims or robotic summary closings)

Turn those patterns into a concise "Never Do" checklist I can apply to every draft.
```

### Step 2 — Package the rulebook into a reusable skill

Stay in that same Claude chat so it keeps the checklist in context, invoke `/skill-creator` (or ask Claude to create a skill following the [Agent Skills spec](https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills/overview)), and paste:

```text
Using the "Never Do" checklist we just created from Wikipedia's Signs of AI writing page, build me a reusable custom writing skill named "human".

Requirements:
- Trigger when I type /human or ask to humanize a draft.
- Keep my meaning and facts intact—never invent examples, numbers, or claims.
- Replace filler openers, heavy em dashes, and repetitive three-part phrasing with direct, varied sentences.
- Preserve short, conversational rhythm suited for emails, posts, and scripts.
```

### Step 3 — Save and reuse `/human`

1. Save or install the generated `human` skill package in your Claude Skills settings (see the [Anthropic Skills docs](https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills/overview) or [official skills repo](https://github.com/anthropics/skills)).
2. Before writing or editing any piece of text, type `/human` followed by your topic or rough draft.
3. Add 2–3 examples of your own writing to the skill file over time so it matches your personal voice even more closely.

---

## Quick Checklist of Common AI Tells to Cut

- **Punctuation:** Stacked em dashes, unnecessary colons inside short sentences, overly neat bullet symmetry.
- **Openers & transitions:** "In today's fast-paced world," "It's important to note," "In conclusion," "Moreover."
- **Word choices:** Overused buzzwords like "delve," "tapestry," "landscape," "elevate," "unlock."
- **Rhythm:** Every paragraph running the exact same length with three-item lists on repeat.
