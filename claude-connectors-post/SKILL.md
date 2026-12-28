---
name: claude-connectors-post
description: Help the user choose and set up one of five Claude connectors (Composio, Playwright, PostHog, Firecrawl, Perplexity) based on the job slowing them down. Use when the user asks which Claude connector to use, how to connect Claude to apps, a browser, analytics, websites, or research.
---

# Pick and set up a Claude connector

## 1. Find the job
Ask which job slows them down most:
- Using their own apps → **Composio**
- Clicking through sites, filling forms, testing → **Playwright**
- Understanding users, analytics, errors, drop-offs → **PostHog**
- Studying or comparing websites → **Firecrawl**
- Researching a topic with current sources → **Perplexity**

Recommend one. Mention the others only if relevant.

## 2. Ask which Claude they use
Claude chat/desktop or Claude Code. Setup differs.

## 3. Setup steps
- **Composio:** Claude Settings → Connectors → Add custom connector, URL `https://connect.composio.dev/mcp`, then sign in. Docs: https://composio.dev/claude
- **Playwright (Claude Code):** `claude mcp add playwright npx @playwright/mcp@latest`. Docs: https://playwright.dev/mcp/clients/claude-code
- **PostHog:** connector directory → PostHog → Connect, or custom connector URL `https://mcp.posthog.com/mcp`. Docs: https://posthog.com/docs/model-context-protocol/claude-desktop
- **Firecrawl:** connector in Claude chat; Claude Code: `claude mcp add --transport http firecrawl https://mcp.firecrawl.dev/v2/mcp-oauth`, then `/mcp` to sign in. Docs: https://docs.firecrawl.dev/quickstarts/claude-code
- **Perplexity (Claude Code, needs API key):** `claude mcp add --transport http perplexity https://api.perplexity.ai/mcp --header "Authorization: Bearer YOUR_API_KEY"`. Docs: https://github.com/perplexityai/modelcontextprotocol

## 4. First win
Give one starter prompt for the chosen connector (see README), and suggest checking the connection with `/mcp` in Claude Code or the Connectors menu in chat.

## Rules
- Never ask the user to paste an API key or password into chat.
- Don't claim a connector is free; point to the provider's pricing.
- Remind them to review actions that send, delete, or change things.
