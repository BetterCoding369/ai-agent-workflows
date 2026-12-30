# Build Consulting Decks with hire-your-mck

> DRAFT — Free resource for keyword DECK

hire-your-mck is a free, open-source skill for Claude and Claude Code, built by a former McKinsey consultant. Give it a business question and it researches public data, then builds a strategy presentation.

- Official GitHub repository: https://github.com/brianlee0113/hire-your-mck
- License: MIT

## What you get

- A PowerPoint presentation with a clear storyline and editable charts.
- A separate Excel workbook showing the source of every number.
- A note about missing data when reliable information can't be found.
- Use it to compare competitors, look into new markets, or prepare a board presentation.

## Setup

### Claude Code

1. Open Claude Code and run:

```bash
claude plugin install hire-your-mck --marketplace brianlee0113/hire-your-mck
```

   You can also ask Claude Code to install github.com/brianlee0113/hire-your-mck.
2. Restart Claude Code.
3. Describe your question:

```text
/hire-your-mck Create a deck: should we launch a new product for our small-business customers? Build it from public data.
```

### Claude.ai

1. Download hire-your-mck.zip from the latest release: https://github.com/brianlee0113/hire-your-mck/releases/latest/download/hire-your-mck.zip
2. In Claude, open Customize, then Skills, then Upload a skill, and upload the zip file.
3. Ask Claude to build a deck about the decision you need to make.

## Before you present

- Review the slides and check the sources in the Excel workbook.
- Fill in anything the tool flags as missing.
