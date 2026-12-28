# Remove Your Personal Info from People-Search Sites

**From the video: "Comment FOOTPRINT"** · [Back to all resources](../README.md)

Your address, phone number, and relatives can stay listed on people-search and data broker sites for years. This kit gives you the **4 prompts from the video**, used in order in one Claude chat, plus a tracker so the weekly check actually happens:

1. **Find** the sites that list your details, with each site's removal page.
2. **Write** a removal request for each site that follows that site's own process.
3. **Submit** the requests with Claude in Chrome, while you approve each one.
4. **Check weekly** for listings that are still up or came back, and follow up on requests nobody answered.

The first pass is a start. The weekly check is what keeps your list current.

---

## Fastest way to start

Open a new Claude chat, attach [`prompts.md`](./prompts.md), and paste:

```text
Use Prompt 1 from the attached file. Ask me for my name, other names I've used, and my city and state, then search for people-search and data broker pages that show my details and build the table.
```

---

## Setup

### What you need
- Claude on a **paid plan** (Pro, Max, Team, or Enterprise). Claude in Chrome, the browser helper, is only available on paid plans.
- **Google Chrome** on your computer.
- About 30 minutes for the first pass.

### Turn on Claude in Chrome (before Prompt 3)
1. Install the Claude in Chrome extension from the Chrome Web Store, and sign in with your Claude account.
2. In the Claude desktop app, click your initials, open **Settings**, go to **Connectors**, find **Claude in Chrome**, click **Configure**, and turn it on.
3. In the chat, open the **Connectors** menu and enable Claude in Chrome for that conversation. It starts off in each new chat.

Source: [Get started with Claude in Chrome](https://support.claude.com/en/articles/12012173-getting-started-with-claude-for-chrome).

No paid plan? You can still use Prompts 1, 2, and 4, and submit the removal requests yourself with the links and drafts Claude prepares.

---

## The 4 steps

### Step 1: Find
Use **Prompt 1** in [`prompts.md`](./prompts.md). Check every row and delete matches that are someone else with your name. Copy the confirmed rows into [`templates/removal-tracker.csv`](./templates/removal-tracker.csv).

### Step 2: Write
Use **Prompt 2**. Read each request before it's used. Share only the details the site needs to find your listing.

### Step 3: Submit
Turn on Claude in Chrome, then use **Prompt 3**. Claude stops before each submission so you can approve it, and hands CAPTCHAs, sign-ins, and ID checks to you. Afterwards, check your email for confirmation links.

### Step 4: Weekly check
Once a week, use **Prompt 4** with your tracker pasted in, and tick off [`templates/weekly-checklist.md`](./templates/weekly-checklist.md). Update the tracker each time.

---

## Good to know

- **Only your own information.** Use this for yourself, not to look up other people.
- **No guarantees.** Sites have their own timelines and rules, some listings can come back, and some public records can't be removed. That's why the weekly check matters.
- **Watch for paid upsells.** Removal pages sometimes offer paid services. You don't need to pay to send a removal request.
- **Be careful with ID.** If a site asks for ID, check it's really the site's official page first, and share the minimum.
- **Claude can be misled by web pages.** Approve each submission yourself, as Prompt 3 asks.

---

## Optional: add the Agent Skill

Copy this folder's [`SKILL.md`](./SKILL.md) into `.claude/skills/footprint-removal/`. Then ask: *"Use the footprint-removal skill to start cleaning up my digital footprint."*

---

Want more AI workflows like this? Get my free [1-Page AI Guide](https://beacons.ai/kennethyoungbuilds).
