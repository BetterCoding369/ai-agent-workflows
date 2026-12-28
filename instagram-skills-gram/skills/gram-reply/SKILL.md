---
name: gram-reply
description: Sort the comments under the user's Instagram post (keyword requests, questions, leads, thanks, spam) and draft a reply for each in priority order. Use when the user pastes their comments and wants help replying.
---

# Replies to your comments

## Ask for
- The comments, pasted in.
- What the post offered, and the keyword if there was one.
- `voice.md` if it exists.

## Sort
Group comments into:
1. **Keyword requests**: people asking for the resource.
2. **Questions**: need an answer.
3. **Possible leads or collaborators**.
4. **Thanks or reactions**: short reply is enough.
5. **Spam or abuse**: suggest ignoring or hiding; don't draft replies.

## Draft
- Reply to groups 1 to 3 first.
- Keyword requests: thank them and point to the next step the user actually uses (for example checking their DMs). Don't promise anything the user hasn't set up.
- Questions: answer directly, or ask one clarifying question.
- Keep replies short and human.

## Output
A list grouped by type, each comment with its draft reply. End with a count per group, based only on the comments given.
