# Test-Your-App-Idea Checklist

**From the video: "Comment CHECKLIST"** · [Back to all resources](../README.md)

Find out if anyone wants your app idea, and whether they'd pay for it, **before you write a single line of code**. This kit walks you through the 3 steps from the video: post a short **demo video** that shows the idea working, ask viewers to **comment one keyword** if they want it, then **follow up** with everyone who commented and ask if they'd pay and how much. You only build what people already asked to buy.

It's free, needs no code, and works with any AI chat assistant (ChatGPT, Claude, Gemini) to help you write the script, the caption, and the follow-up messages.

---

## Fastest way to use it (let your AI assistant do it)

Paste this into any AI assistant or coding agent, together with the contents of [`checklist.md`](./checklist.md):

```text
Use the Test-Your-App-Idea Checklist below. Ask me for my app idea in one sentence and who it's for, then fill in all three steps for me: a 20-30 second demo video script, a caption with one comment keyword, and the follow-up message that asks if they'd pay and how much.
```

---

## The 3-step checklist

### Step 1: Demo video
Post a short clip that shows the idea working, as if the app already existed.

- [ ] Write your idea in one sentence: *"An app that ___ for ___."*
- [ ] Name who it's for (one specific type of person).
- [ ] Show the result, not the features: what does the viewer's life look like after using it?
- [ ] Keep it short (about 20-30 seconds) and end with the keyword ask.
- [ ] Use a mockup, a screen recording of a rough prototype, or an AI-generated demo. It doesn't need to be built.

### Step 2: Comment keyword
Ask viewers to comment one word if they want it. Every comment is a signal that someone cares.

- [ ] Pick one short, easy word tied to the idea (for example `DEMO`, `APP`, or `BETA`).
- [ ] Say it in the video **and** write it in the caption: *"Comment ___ and I'll send it to you."*
- [ ] Have something ready to send to commenters (a waitlist link, a short explainer, or just the follow-up question).
- [ ] Count the comments with your keyword. That's your first demand signal.

### Step 3: Follow-up
Send everyone who commented a quick message and ask whether they'd pay, and how much.

- [ ] Message each commenter soon after they comment.
- [ ] Ask what problem they're hoping it solves.
- [ ] Ask directly: *"Would you pay for this? If so, how much?"*
- [ ] Write down every answer in the tracker.
- [ ] Decide: build it only if enough people say yes at a price that makes sense to you.

---

## Quick win: fill it in for your idea in under 5 minutes

1. Open [`templates/idea-test-plan.md`](./templates/idea-test-plan.md) and fill in the blanks for your idea.
2. Copy the follow-up messages from [`templates/follow-up-messages.md`](./templates/follow-up-messages.md).
3. Log comments and replies in [`templates/results-tracker.csv`](./templates/results-tracker.csv) (opens in Google Sheets or Excel).

## 3 starter prompts for your AI assistant

1. **Demo script**
   ```text
   My app idea: [one sentence]. It's for [who]. Write a 25-second short-form video script that shows the idea working as if it already exists, with a hook in the first 2 seconds and ending with: Comment [KEYWORD] and I'll send it to you.
   ```

2. **Keyword and caption**
   ```text
   Suggest 5 short, easy-to-type comment keywords for this idea: [one sentence]. Then write a caption that asks viewers to comment the best one.
   ```

3. **Follow-up and decision**
   ```text
   Write 3 short, friendly follow-up messages to people who commented [KEYWORD] on my video about [idea]. Each should ask what problem they want solved and whether they'd pay for it and how much. Then, here are my replies: [paste replies]. Summarize how many said yes, the prices they named, and whether the demand looks strong enough to build.
   ```

## Optional: add the Agent Skill

Copy this folder's [`SKILL.md`](./SKILL.md) into `.claude/skills/app-idea-checklist/`, `.agents/skills/app-idea-checklist/`, or `.cursor/skills/app-idea-checklist/`. Then ask your agent: *"Use the app-idea-checklist skill to plan a test for my app idea."*

---

Want more AI workflows like this? Get my free [1-Page AI Guide](https://beacons.ai/kennethyoungbuilds).
