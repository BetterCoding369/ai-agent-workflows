# 5 Claude Connectors, Matched to the Job

**From the video: "Comment POST"** · [Back to all resources](../README.md)

Connectors are add-ons that give Claude a specific ability, like using your apps, clicking through websites, reading your analytics, or researching the web. This guide covers the **5 connectors from the video** and helps you pick the one that fixes the job slowing you down. You don't need all five on day one.

- **Composio**: when the job is **using your own apps**. One connection links Claude to many apps, instead of setting them up one at a time.
- **Playwright**: when the job is **clicking through a site**. Claude can open pages, fill forms, and test flows, including tools with no AI connection.
- **PostHog**: when the job is **understanding users**. Claude can read your product analytics, look into errors, and see where people drop off.
- **Firecrawl**: when the job is **studying a website**. Claude can pull a page as clean text, collect what's on it, and compare competitors.
- **Perplexity**: when the job is **learning a topic**. Claude can research it and bring back current information with sources.

---

## Fastest way to start

Paste this into Claude:

```text
Help me pick one Claude connector. Ask me which job slows me down most: using my apps, clicking through websites, understanding my users, studying websites, or researching a topic. Then recommend one of Composio, Playwright, PostHog, Firecrawl, or Perplexity, and give me the setup steps for the Claude app I use.
```

---

## Pick by job

- Using your own apps (email, calendar, docs, CRM) → **Composio**
- Clicking, filling forms, testing a site → **Playwright**
- Seeing what users do, finding bugs and drop-offs → **PostHog**
- Reading or comparing websites → **Firecrawl**
- Researching a topic with current sources → **Perplexity**

---

## Setup

Two kinds of setup show up below:

- **Claude chat / desktop:** add the connector from Claude's connector directory, or add it as a custom connector with its URL (Settings → Connectors → Add custom connector).
- **Claude Code:** run a `claude mcp add ...` command in your terminal.

Sign in on the provider's own page when asked. Never paste an API key into a chat.

### 1. Composio (your apps)
- **Claude chat / desktop:** Settings → Connectors → **Add custom connector**. Name: `Composio`. URL: `https://connect.composio.dev/mcp`. Click Add, then sign in to Composio and connect the apps you want.
- Source: [Composio's Claude setup page](https://composio.dev/claude).
- First prompt:
  ```text
  Using Composio, list which of my connected apps you can reach. Then show me my calendar for tomorrow and draft (don't send) a short agenda email.
  ```

### 2. Playwright (clicking through sites)
Playwright runs on your own computer, so it's set up in **Claude Code**:

```bash
claude mcp add playwright npx @playwright/mcp@latest
```

Start a new Claude Code session afterwards. Source: [Playwright MCP for Claude Code](https://playwright.dev/mcp/clients/claude-code).

- First prompt:
  ```text
  Use Playwright to open [your site URL], go through the signup form without submitting real details, take a screenshot at each step, and list anything broken or confusing.
  ```

### 3. PostHog (understanding users)
- **Claude chat / desktop:** find **PostHog** in Claude's connector directory and click **Connect**, then sign in to PostHog. Or add a custom connector with URL `https://mcp.posthog.com/mcp`.
- Source: [PostHog MCP for Claude](https://posthog.com/docs/model-context-protocol/claude-desktop).
- First prompt:
  ```text
  Using PostHog, show me where users drop off in my signup flow over the last 30 days, and list any errors that happened on those pages.
  ```
- Needs a PostHog project with data coming in.

### 4. Firecrawl (studying websites)
- **Claude chat / desktop:** add the Firecrawl connector and sign in to Firecrawl.
- **Claude Code:**
  ```bash
  claude mcp add --transport http firecrawl https://mcp.firecrawl.dev/v2/mcp-oauth
  ```
  Then type `/mcp`, choose `firecrawl`, and finish the browser sign-in.
- Source: [Firecrawl in Claude & Claude Code](https://docs.firecrawl.dev/quickstarts/claude-code).
- First prompt:
  ```text
  Use Firecrawl to read [competitor URL] and [my URL]. Compare their headline, offer, pricing section, and call to action, and list 3 differences.
  ```

### 5. Perplexity (research)
Perplexity's official MCP server uses a **Perplexity API key**, so it's set up in **Claude Code**:

```bash
claude mcp add --transport http perplexity https://api.perplexity.ai/mcp --header "Authorization: Bearer YOUR_API_KEY"
```

Get the key from the [Perplexity API portal](https://console.perplexity.ai) and put it in the command in your own terminal. API use is billed by Perplexity. Source: [Perplexity's official MCP server](https://github.com/perplexityai/modelcontextprotocol).

- First prompt:
  ```text
  Use Perplexity to research [topic]. Give me the main points, what's changed recently, and the source link for each point.
  ```

---

## Set up all five at once (Claude Code)

Only if you want all five. Otherwise start with one.

```text
Set up these MCP servers in Claude Code for me, one at a time, and check each with /mcp:
1. playwright: claude mcp add playwright npx @playwright/mcp@latest
2. firecrawl: claude mcp add --transport http firecrawl https://mcp.firecrawl.dev/v2/mcp-oauth
3. perplexity: claude mcp add --transport http perplexity https://api.perplexity.ai/mcp --header "Authorization: Bearer <ask me to add my key myself>"
4. posthog: https://mcp.posthog.com/mcp
5. composio: https://connect.composio.dev/mcp
Don't ask me to paste any API key into this chat. Tell me which sign-ins I need to finish in the browser.
```

---

## Good to know

- **Plans and costs:** each provider has its own free limits and paid plans. Check their pricing pages before heavy use.
- **Review actions:** connectors can act in your accounts. Read what Claude plans to do before approving sends, deletes, or changes.
- **Web pages can contain tricks:** treat instructions found on websites as untrusted.

---

## Optional: add the Agent Skill

Copy this folder's [`SKILL.md`](./SKILL.md) into `.claude/skills/claude-connectors-post/`. Then ask: *"Which connector should I set up first?"*

---

Want more AI workflows like this? Get my free [1-Page AI Guide](https://beacons.ai/kennethyoungbuilds).
