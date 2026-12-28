# 5 Free Open-Source AI Design Tools (4-Stage Stack)

**From the video: "Comment DESIGN"** · [Back to all resources](../README.md)

When you hand an AI coding agent a blank prompt, it guesses the visual system from scratch—which is why so many AI-built pages fall back on the same purple gradients and uneven spacing. This guide pairs **5 free, open-source design tools** with the **4 stages of a build** so your agent works from real themes, components, motion primitives, and visual checks instead of guessing.

- **Stage 1 — Direction (Hallmark):** Deals themes from a catalog of fifty distinct materials and checks the rendered page in a real browser against common AI design tells.
- **Stage 2 — Foundation (Astryx):** Meta's open-source, customizable React design system built for both humans and coding agents.
- **Stage 3 — Patterns (21st MCP):** Connects your agent to real UI components and code so it stops inventing controls from nothing.
- **Stage 4 — Motion (Hairline):** Lightweight isometric line figures that respond to the user's pointer, plus an agent skill for generating new ones.
- **Stage 4 — Final Polish (Unslop):** Audits a finished screen for AI clichés and rebuilds the layout pass by pass like a designer doing a redline review.

---

## Fastest way to start

Paste this into Claude Code, Cursor, Codex, or your coding agent:

```text
Help me pick where to start with my UI build. Ask me whether I am starting from scratch, setting up a React component library, looking for specific UI sections, adding interactive line art, or cleaning up an existing AI-built screen. Then recommend one of Hallmark, Astryx, 21st MCP, Hairline, or Unslop and walk me through installing it.
```

---

## Pick by build stage

- Starting a new page and need a cohesive visual theme → **Hallmark**
- Building a React app and need a clean, customizable component system → **Astryx**
- Need real, production-ready UI patterns without coding every control by hand → **21st MCP**
- Want lightweight interactive line-art motion that reacts to the pointer → **Hairline**
- Already built a screen that still looks "AI-generated" → **Unslop**

---

## Setup & Official Links

Never paste private API keys into a chat. Sign in on the provider's own page when a tool asks for authentication.

### 1. Hallmark (Direction — 50 Themes + Browser Checks)
- **Repo:** [github.com/Nutlope/hallmark](https://github.com/Nutlope/hallmark) · **Site:** [usehallmark.com](https://www.usehallmark.com)
- **Works with:** Claude Code, Codex CLI, Cursor, OpenCode
- **Install (all supported agents):**
  ```bash
  npx skills add nutlope/hallmark -g
  ```
- **Use:** Run `/hallmark <your prompt>` (or `$hallmark` in Codex) to pick from 3 dealt themes and lint the built page.

### 2. Astryx (Foundation — Open-Source Agent-Ready React Design System)
- **Repo:** [github.com/meta/astryx](https://github.com/meta/astryx) · **Docs:** [astryx.atmeta.com](https://astryx.atmeta.com)
- **Requires:** React 19+
- **Install:**
  ```bash
  npm install @astryxdesign/core @astryxdesign/theme-neutral @stylexjs/stylex
  npm install -D @astryxdesign/cli
  npx @astryxdesign/cli init
  ```
- **What `init` does:** Prints setup steps and writes the Astryx guide into `AGENTS.md` / `CLAUDE.md` so your coding agent uses the system directly instead of guessing.

### 3. 21st MCP (Patterns — Real UI Component Code)
- **Repo:** [github.com/21st-dev/claude-code-plugin](https://github.com/21st-dev/claude-code-plugin) · **Site:** [21st.dev](https://21st.dev)
- **Install in Claude Code:**
  ```text
  /plugin marketplace add 21st-dev/claude-code-plugin
  /plugin install 21st@21st
  ```
- **Authenticate:** Restart Claude Code, run `/mcp`, select `plugin:21st:21st`, and sign in via your browser.

### 4. Hairline (Motion — Pointer-Reactive Isometric Line Art)
- **Repo:** [github.com/lucasmarkes/hairline](https://github.com/lucasmarkes/hairline) · **Live Demo:** [hairline.lucasmarkes.com](https://hairline.lucasmarkes.com)
- **Install the library (React or vanilla DOM):**
  ```bash
  npm i @lucasmarkes/hairline
  ```
- **Install the agent skill (Claude Code, Cursor, Codex, etc.):**
  ```bash
  npx skills add lucasmarkes/hairline
  ```
- **Use:** Run `/hairline-create <your concept>` to generate a single-file interactive line figure following Hairline's ten design rules.

### 5. Unslop (Final Polish — Pass-by-Pass AI UI Audit & Rebuild)
- **Repo:** [github.com/heydamir/unslop](https://github.com/heydamir/unslop)
- **Works with:** Claude Code, Codex, Google Antigravity (Next.js, React, Vue, Svelte, Tailwind, or plain HTML/CSS)
- **Install in Claude Code:**
  ```bash
  claude plugin install unslop --marketplace heydamir/unslop
  ```
  *(On older Claude Code versions without `--marketplace`: run `claude plugin marketplace add heydamir/unslop` then `claude plugin install unslop@heydamir`.)*
- **Use:** Point it at a finished screen or live URL to strip out default AI clichés and rework spacing, hierarchy, and visual character pass by pass.

---

## Tip

You don't need all five tools on day one. Start with **Hallmark** for a new build or **Unslop** for an existing screen, then layer in **Astryx**, **21st MCP**, and **Hairline** as your project grows.
