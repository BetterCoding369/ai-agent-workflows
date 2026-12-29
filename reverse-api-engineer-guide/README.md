# Turn Any Website Into an API with reverse-api-engineer

> **DRAFT** — Free resource for keyword `API`

`reverse-api-engineer` (`rae`) is a free, open-source CLI tool that turns any website into a typed API client—even when the site doesn't offer a public API. It inspects the live network requests behind the page, maps out how the backend responds, writes a client in your language, and verifies that it works.

- **Official GitHub Repo:** https://github.com/kalil0321/reverse-api-engineer
- **Official Docs:** https://reverseapi.dev/docs/quick-start/
- **License:** MIT (runs locally on your machine)
- **Supported Agents:** Claude Code, Codex, Cursor, OpenCode, Copilot, and more

## Quick Install

```bash
uv tool install reverse-api-engineer
reverse-api-engineer
```

## How the Workflow Runs
1. **Pick a site and target data:** Tell your coding agent which website you need data from and what fields you want.
2. **Capture live requests:** Browse the page yourself or let the agent browse while `rae` records the underlying network calls (recognized credentials are hidden from the model by default).
3. **Generate a typed API client:** `rae` analyzes the backend endpoints and generates a clean, typed client in your language.
4. **Verify and reuse:** It tests the generated client against the live backend so your workflow doesn't break every time the front-end layout changes.
5. **Clean up recordings:** Run `purge` anytime to delete saved recordings and conversations.
