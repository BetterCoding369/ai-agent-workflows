# 11 Free AI Skills for Your Instagram

**From the video: "Comment GRAM"** · [Back to all resources](../README.md)

Eleven small instruction files ("skills") that turn Claude into a helper for the everyday jobs of running an Instagram account: finding ideas, writing Reels and captions, planning carousels and Stories, tightening your profile, planning your week, and drafting comments, replies, and DMs. Each skill does one job, and they all write in **your** voice once you've set up a short voice profile.

They're free, need no Instagram password, and work in Claude Code or in a normal Claude chat. **You stay in control:** the skills write drafts, and you post, comment, and reply yourself.

---

## The 11 skills

- **`gram-voice`**: learns how you write from 3 to 5 of your own captions or scripts, so the other skills sound like you.
- **`gram-ideas`**: breaks down Reels in your niche that you share (their hooks and structure) and turns the patterns into original ideas and a script.
- **`gram-reel`**: turns one idea into a Reel script with 3 hook options, on-screen text, and a timed beat sheet.
- **`gram-caption`**: writes a caption, or checks yours, including whether the first line gets cut off before "more".
- **`gram-carousel`**: plans a swipe post slide by slide, starting with a cover that earns the swipe.
- **`gram-story`**: plans a day of Stories and picks the sticker (poll, question, quiz) for each frame.
- **`gram-profile`**: reviews your name field, bio, link, and highlights, then rewrites your bio, biggest fix first.
- **`gram-plan`**: plans your week: what to post, which format, which day, and who each post is for.
- **`gram-comment`**: drafts specific comments for other people's posts, never generic praise.
- **`gram-reply`**: sorts the comments on your post (keyword requests, questions, leads, spam) and drafts replies in that order.
- **`gram-dm`**: drafts DMs, such as sending a free resource after a keyword comment, a collab pitch, or a follow-up.

---

## Fastest way to set it up (let Claude Code do it)

Download this folder, open Claude Code in it, and paste:

```text
Install the 11 Instagram skills in ./skills by copying each gram-* folder into ~/.claude/skills/. Then list the installed gram- skills and tell me which one to start with.
```

Then start with your voice:

```text
/gram-voice Here are three captions I wrote: [paste them]. I make content for [who].
```

---

## Manual setup

### Claude Code

1. Download this folder (or the repo) and unzip it.
2. Copy every `gram-*` folder inside `skills/` into your skills folder:
   - For all your projects: `~/.claude/skills/`
   - For one project only: `.claude/skills/` inside that project
3. Restart Claude Code. Type `/` and you should see the `gram-` skills.

On Mac or Linux, from inside this folder:

```bash
mkdir -p ~/.claude/skills
cp -r skills/gram-* ~/.claude/skills/
```

### Claude chat (no Claude Code)

1. Zip one skill folder, for example `skills/gram-reel` (the zip must contain the folder with its `SKILL.md`).
2. In Claude, open **Plugins**, click **Add**, choose **Upload plugin**, and upload the zip. (If your sidebar still shows **Customize**, use **Customize > Skills > + Create skill > Upload a skill**.) Skills need **Code execution and file creation** turned on in Settings.
3. Repeat for the skills you want, or simply paste a skill's `SKILL.md` text at the top of a chat and then write your request.

Source for these steps: [Use skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude) and [Claude Code skills](https://code.claude.com/docs/en/skills).

---

## 3 starter prompts

1. **Find your next Reel**
   ```text
   /gram-ideas My niche is [niche], for [who]. Here are Reels in my niche that did well: [paste links, transcripts, or on-screen text]. Break down their hooks and structure, then give me 5 original ideas and script the best one in my voice.
   ```

2. **Script a Reel**
   ```text
   /gram-reel Idea: [your idea in one line]. Audience: [who]. Give me 3 hooks, the script, on-screen text, and a 30-second beat sheet.
   ```

3. **Plan the week**
   ```text
   /gram-plan My goal this week is [goal]. I can make [number] posts. Topics I want to cover: [topics]. Plan my week.
   ```

---

## Good to know

- **Drafts, not autopilot.** These skills don't connect to your Instagram account and don't post, comment, follow, or DM for you. Automated actions like that can break Instagram's rules and put an account at risk.
- **No password.** Never give any AI tool your Instagram password.
- **No made-up numbers.** The skills are told to leave out stats you didn't provide.
- **Original ideas.** `gram-ideas` borrows structure from Reels that worked, not their wording.

## Templates

- [`templates/voice.md`](./templates/voice.md): fill in your voice yourself if you prefer.
- [`templates/week-plan.md`](./templates/week-plan.md): a blank weekly plan.
- [`skills/gram-reel/references/hook-formulas.md`](./skills/gram-reel/references/hook-formulas.md): 21 hook formulas.

---

Want more AI workflows like this? Get my free [1-Page AI Guide](https://beacons.ai/kennethyoungbuilds).
