---
name: writing-for-agents
description: Plain-English guide for non-coders on writing crisp SKILL.md instructions and briefs. Use when drafting or editing a skill, a project instruction, a campaign brief, or any standing instruction an AI assistant should follow.
---

# Writing for Agents

Write instructions an assistant can follow without guessing. The reader is a capable helper that takes words literally, forgets unstated context, and will fill gaps if you leave them open.

## When to use

- You are writing or editing a `SKILL.md` file.
- You are writing Project instructions, a Custom GPT instruction block, or a Copilot skill.
- A brief keeps producing uneven work because the outcome, limits, or examples were vague.
- The user asks how to brief an assistant, or asks you to turn a messy process into a skill.

## How to run

1. Ask what job the instruction must do, who will use it, and what a finished result looks like.
2. Draft or revise the instruction using the checklist below.
3. Show a before-and-after if you are editing existing text.
4. Test the instruction with one realistic request and note any place the assistant would still have to guess.
5. Return the revised instruction in full, ready to paste.

### Checklist for a skill or brief

**Name and description**

- Give the skill a short lowercase name with hyphens, such as `grill-me`.
- In the description, say what the skill does and when to use it. Include the words a person would actually type.

**Exact outcome**

- State the finished artifact: a decision record, a scored draft, a research memo, a handoff brief.
- Name the audience for that artifact: the CMO, the campaign owner, the next assistant.

**When to use, and when not to**

- List the requests that should trigger the skill.
- List nearby jobs it should refuse or hand to another skill.

**How to run**

- Number the steps.
- Say what to do if a required input is missing.
- Say when to stop and ask a human.

**Rules**

- Write guardrails as observable actions: “Cite every market claim with a live source or a named file,” not “be careful with facts.”
- Name forbidden actions: send, publish, spend, invent a number, paste private data into a public file.

**Examples**

- Include one good example and, when useful, one bad example.
- Use generic placeholders such as “Example Offer” and “Segment A.” Do not use real client names or private figures.

**Done**

- List the checks that must be true before the assistant says the job is finished.

### Replace vague adjectives

| Vague | Clearer |
| --- | --- |
| Make it punchy. | Open with the offer and the audience in the first sentence. Keep the subject line under 50 characters. |
| Do some research. | Find three checkable sources for each competitor claim. Use a URL when one exists, or name the file the user provided. If a claim has no source, write “not found.” |
| Keep it on brand. | Use the approved product name from the glossary. Do not use the words on the “avoid” list. |
| Be thorough. | Cover goal, audience, offer, channel, owner, date, and approval path. Mark anything unknown as `TODO`. |

### A small before-and-after

Before:

> Write a great launch email that converts.

After:

> Draft one launch email for Segment A. Goal: get a reply that books a 20-minute call. Use only proof points listed in the brief. Do not invent results. End with one call to action. Return the subject line, preview text, and body. Do not send the email.

## Rules

- Prefer short sentences and everyday words.
- One instruction should ask for one job.
- Put the outcome first, then the steps, then the limits.
- If a rule matters, write it as a rule. Do not hide it in a friendly aside.
- Do not assume the assistant remembers last week’s chat. Repeat the facts the job needs, or point to the file that holds them.
- Do not include passwords, account IDs, customer lists, or private strategy in a public skill.
- Keep examples generic and reusable by any marketing team.

## Done

The writing job is done when:

- The instruction names the outcome, the trigger, the steps, the rules, and the finish line.
- A new reader could run it without a private briefing.
- Vague adjectives have been replaced with observable checks.
- Examples use generic placeholders only.
- The user has the full revised text, ready to paste into their assistant.
