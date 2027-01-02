# Instagram Agent Skill: 13 Free Helpers for Your Instagram

**From the video: "Comment GRAM"** · [Back to all resources](../README.md)

Your free guide with the link to the tool and the easy setup steps.

**instagram-agent-skill** is a free set of 13 helpers ("skills") for Claude. Each helper does one Instagram job: learning how you write, finding posts that are doing well, planning your week, writing Reel scripts, captions, comments, replies and messages, and checking drafts for lines that sound like a robot. The helpers write drafts. You decide what gets posted.

- Tool link: https://github.com/Jakeschincariol/instagram-agent-skill
- Free, open source (MIT license), no signup.

## The 13 helpers

- **/ig-reel**: turns one idea into a Reel script, with three hooks to pick from, on-screen text and a timed plan.
- **/ig-viral**: finds posts that are doing well in your niche and ranks them by how far each beat its own account.
- **/ig-caption**: writes your caption and shows the part people see before they tap "more".
- **/ig-carousel**: plans swipe posts, starting with the cover.
- **/ig-story**: plans a day of Stories and which sticker to use.
- **/ig-profile**: scores your profile out of 100 and rewrites the parts that lost points.
- **/ig-plan**: plans your week: what to post, which kind of post, and when.
- **/ig-human**: finds lines that sound like a robot wrote them and helps you fix them.
- **/ig-comment**: writes comments for other people's posts.
- **/ig-reply**: sorts the comments on your post and writes replies.
- **/ig-dm**: writes messages, like sending a free guide after a keyword comment.
- **/ig-repurpose**: turns one video, podcast or newsletter into a week of posts.
- **/ig-audit**: looks back at posts you already made and shows which ones did best.

## Easy setup steps

### Option 1: let Claude install it

Paste this into Claude:

```text
https://github.com/Jakeschincariol/instagram-agent-skill

Install this skill, then confirm /ig-reel works.
```

### Option 2: Claude Code, by hand

```bash
git clone https://github.com/Jakeschincariol/instagram-agent-skill.git
cp -r instagram-agent-skill/skills/ig-* ~/.claude/skills/
```

Restart Claude Code. Type `/` and you should see the `ig-` helpers.

### Option 3: Claude chat, no Claude Code

Paste any one helper's `SKILL.md` text at the top of a chat, then write your request.

## Start with your voice

The helpers read a short file about how you write. Copy `templates/voice.md` to `~/.claude/instagram/voice.md` and fill it in, or send Claude three of your own reels or captions and say "write my voice.md from these".

## 3 starter requests

1. `/ig-viral My niche is [your niche]. Find the posts doing well right now.`
2. `/ig-reel Idea: [your idea]. Give me three hooks and the script.`
3. `/ig-human Check this draft: [paste your caption or script].`

Setup steps follow the tool's own README: https://github.com/Jakeschincariol/instagram-agent-skill
