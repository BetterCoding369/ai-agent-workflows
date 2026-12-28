# The 4 FOOTPRINT prompts

Use them in one Claude chat, in this order. Replace the [brackets]. Only search for **your own** information.

---

## Prompt 1: Find where your details appear

```text
I'm cleaning up my own digital footprint. My details:
- Full name: [your name]
- Other names or spellings I've used: [if any]
- City and state: [city, state]
- Age or age range: [optional]

Search the web for data broker and people-search pages that show my personal information. For each match, give me:
1. The site name
2. The link to the page that lists me (or the search page where I appear)
3. What it shows about me (for example address, phone, relatives), only if you can see it
4. The site's official opt-out or removal page

Put everything in a table. Mark any match you're not sure is me as "check". Don't guess, and don't include sites you couldn't confirm.
```

Then check each row yourself. People with the same name are common, so remove rows that aren't you.

---

## Prompt 2: Write a removal request for each site

```text
For each confirmed site in the table, write a separate removal request that follows that site's own process.
- If the site has an online opt-out form, list the steps and the details the form asks for, and don't write an email.
- If the site asks for removal by email, write a short, polite email that identifies the listing and asks them to delete my personal information and stop selling it.
- Note anything the site requires from me, like confirming an email link, a CAPTCHA, or an ID check.

Don't include more personal information than the request needs. Show me every request before anything is sent.
```

---

## Prompt 3: Submit the requests, with you watching

Before this step, turn on Claude in Chrome (see the README). Then:

```text
Using Chrome, open each confirmed site's removal page and fill in the removal request we prepared.
Rules:
- Stop and ask me before you submit any form, send any email, or accept any terms.
- Stop and hand over to me for CAPTCHAs, sign-ins, ID checks, payment requests, or anything unexpected.
- Never create accounts or pay for anything.
- After each site, tell me: submitted, waiting for my confirmation email, or needs me, and why.
```

After Claude finishes, check your email for confirmation links. Many sites only remove a listing after you click the link they send.

---

## Prompt 4: The weekly check

```text
Weekly footprint check. Here is my tracker from last time: [paste your tracker or attach the CSV].

1. Look again for each listing and tell me if it's gone, still visible, or back after being removed.
2. Search for new people-search pages that show my details.
3. List requests that got no answer or no confirmation, and draft a polite follow-up for each.
4. Update the tracker with today's date and the new status of each row.

Don't submit anything without asking me first.
```

Tip: paste your updated tracker back in each week, so Claude compares against the real list instead of memory.
