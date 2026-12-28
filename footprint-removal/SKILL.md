---
name: footprint-removal
description: Help the user find people-search and data broker pages that show their own personal information, prepare removal requests that follow each site's process, submit them with the user's approval using the browser, and run a weekly check for listings that remain or come back. Use when the user asks to remove their personal info from the internet, clean up their digital footprint, or opt out of data brokers.
---

# Digital footprint cleanup

Guide the user through four steps, in order, in one conversation. Only work on the **user's own** information.

Templates in this folder:
- `prompts.md`: the 4 prompts
- `templates/removal-tracker.csv`: the tracker
- `templates/weekly-checklist.md`: weekly routine

## Step 1: Find
Ask for their name, other names used, and city/state. Search for people-search and data broker pages showing their details. For each: site, listing link, what it shows (only if visible), official removal page, and "check" if unsure it's them. Ask the user to confirm which rows are really them.

## Step 2: Write
For each confirmed site, follow that site's own process: online form steps, or a short email if the site asks for email. Note confirmation links, CAPTCHAs, or ID checks. Share only what's needed.

## Step 3: Submit with approval
If browser control (Claude in Chrome) is available, open each removal page and fill the request, but stop and ask before submitting any form, sending any email, or accepting terms. Hand over CAPTCHAs, sign-ins, ID checks, and payments. Never pay or create accounts. Report each site as submitted, waiting for confirmation, or needs the user.
If no browser control is available, give the user the links and prepared requests to submit themselves.

## Step 4: Weekly check
Ask for the tracker. Check whether listings are gone, still up, or back; look for new listings; draft follow-ups for unanswered requests; return an updated tracker.

## Rules
- Never invent listings, links, or removal results. Say when something couldn't be checked.
- Don't promise full or permanent removal. Listings can reappear, and some records are public by law.
- Don't ask for ID documents, passwords, or full ID numbers in chat.
- Keep a record in the tracker.
