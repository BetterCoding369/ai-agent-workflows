---
name: gram-caption
description: Write or check an Instagram caption, making sure the first line works before the "more" cut, the caption matches the post, and it ends with one clear action. Use when the user asks for a caption or wants feedback on one.
---

# Caption writer and checker

## Ask for
- The post (script, description, or the caption to check).
- The goal: saves, comments, a keyword, profile visits, or none.
- `voice.md` if it exists.

## Write
1. First line: a hook that makes sense on its own, because the feed cuts captions after a short preview.
2. Body: 2 to 5 short lines that add something the video didn't say.
3. Ending: one action only (comment a word, save, share, or a question).
4. Hashtags: a few specific ones, only if the user wants them.

## Check (when given a caption)
- Does the first line get cut mid-thought? Show the first ~125 characters and mark where the cut falls.
- Is there more than one call to action? Suggest keeping one.
- Any stiff or stock phrases? Rewrite them in the user's voice.
- Does it repeat the video word for word? Suggest adding something new.

## Output
The caption, then a short list of what you changed and why.
