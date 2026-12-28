# AI Phone Receptionist Stack (Keyword: AGENT)

Build an AI phone receptionist in about 30 minutes that answers incoming calls, checks real calendar availability, collects caller details, books the appointment, sends an automatic SMS confirmation during the call, and wraps up politely on its own.

> Inspired by modern voice-agent workflows for local service businesses that lose leads to voicemail while on a job. Model-agnostic: works with your preferred AI coding agent (Claude Code, Cursor, Codex, etc.).

---

## Architecture Overview

```text
Caller dials business number
        |
        v
[1. Voice Platform: Bland AI]
  Answers on first ring & runs live conversation
        |
        +--> [2. Calendar Lookup: Cal.com or Google Calendar API]
        |      Checks open time windows & gathers caller info
        |
        +--> [3. Booking + SMS Webhook: Your API + Twilio Messaging]
        |      Creates the event & texts confirmation mid-call
        |
        +--> [4. Closing Rule]
               Reads back confirmed slot & hangs up cleanly
```

---

## Verified Tools & Docs

- **1. Voice Line & Call Agent — Bland AI:** https://www.bland.ai/ | Docs: https://docs.bland.ai/
- **2. Calendar Availability — Cal.com API v2 or Google Calendar API:** https://cal.com/docs/api-reference/v2/introduction | https://developers.google.com/calendar/api/guides/overview
- **3. Instant SMS Confirmation — Twilio Messaging API:** https://www.twilio.com/docs/messaging
- **4. Local Webhook Tunnel (Dev) — ngrok:** https://ngrok.com/docs

---

## 4-Step Setup Checklist

### Step 1 — Connect a Phone Number to Your Voice Platform
1. Create an inbound phone number in [Bland AI](https://www.bland.ai/) (or forward your existing business number when unanswered).
2. Configure the inbound agent with a concise system prompt covering:
   - Business name, services offered, and operating hours.
   - Required intake fields (caller name, callback number, requested service, preferred day/time).
   - Strict instruction to only offer slots returned by your calendar tool.

### Step 2 — Expose a Calendar Availability Endpoint
Create a lightweight `GET /calendar/slots` endpoint that queries your Cal.com or Google Calendar for open windows over the next 7 days and returns clean, human-readable slot options (e.g., "Tuesday at 9:00 AM", "Tuesday at 11:30 AM").

### Step 3 — Wire the Booking + Mid-Call SMS Webhook
Create a `POST /book` endpoint called as a custom tool by your voice agent once the caller confirms a slot:

```json
{
  "caller_name": "Jordan Lee",
  "caller_phone": "+15550199",
  "service": "Routine maintenance",
  "slot_iso": "2026-12-30T11:30:00-05:00",
  "notes": "Requested morning drop-off"
}
```

Inside `POST /book`:
1. Validate the slot is still open and create the calendar booking.
2. Trigger a confirmation SMS via [Twilio Messaging](https://www.twilio.com/docs/messaging) with the business name, confirmed time, and reschedule instructions.
3. Return `{ "booked": true, "sms_sent": true }` to the voice agent so it can confirm verbally on the line.

### Step 4 — Add a Clean Closing Rule
In your voice agent's prompt and tool config, add an explicit wrap-up rule:
- Read back the confirmed date, time, and service.
- Let the caller know their confirmation text is on the way.
- Ask if they need anything else; if not, thank them and invoke the hang-up action cleanly.

---

## Starter Prompt for Your AI Coding Agent

Paste this into your AI coding agent to scaffold the webhook server:

```text
Build a minimal Node.js (Express) or Python (FastAPI) webhook server for an AI phone receptionist with two endpoints:
1. GET /calendar/slots?days=7 — queries Google Calendar (or Cal.com API v2) using environment variables and returns the next available 30-minute booking slots in human-readable local time.
2. POST /book — validates caller_name, caller_phone, service, and slot_iso, creates the calendar event, sends an SMS confirmation via the Twilio Messaging REST API, and returns JSON { booked: true, event_id, sms_sid }.

Include a .env.example file with placeholder keys, input validation, basic shared-secret webhook header verification, and a README with curl test commands.
```

---

## Production Safety Notes
- Always protect your `/calendar/slots` and `/book` webhooks with a shared secret header and HTTPS (use `ngrok` only for local testing).
- Keep all API keys in environment variables — never commit credentials to git.
- Add a fallback transfer or voicemail capture path if a caller asks for something outside your standard booking flow.
