---
name: ai-video-autopost
description: Locate a finished video in a local folder, transcribe it to draft a clean platform-specific caption, and publish or schedule it via a unified social posting API (Zernio).
---

# AI Video Autopost Skill

## Safety Rules
- Read `ZERNIO_API_KEY` from the local environment; never print or commit it.
- Always show the drafted caption, target platform(s), and scheduled time for user confirmation before publishing live unless the user explicitly requested immediate posting.

## Workflow Steps
1. **Verify Connections:** Query the posting API's connected accounts endpoint to list active profiles.
2. **Locate Video:** Find the requested finished MP4 in the user's export or downloads folder and verify duration/resolution via `ffprobe`.
3. **Transcribe Audio:** Extract audio and transcribe locally (e.g., with `faster-whisper`) to capture the video's exact topic and call-to-action.
4. **Draft Platform Caption:**
   - Put any keyword CTA in Sentence 1.
   - Use plain text (no markdown `**` bolding).
   - Keep X/Twitter under 260 characters; keep YouTube Shorts titles under 70 characters.
5. **Upload & Publish / Schedule:** Upload the video through the posting API's media endpoint, then submit the post with the tailored caption and target platform IDs.
6. **Confirm:** Report the returned post ID, target platform(s), and scheduled/live timestamp.
