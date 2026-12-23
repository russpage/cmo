---
name: handoff
description: Clean session or agent handoff brief covering verified facts, decisions made, open questions, and the next action. Use when work must move to another tool, another session, another person, or a later day without losing context.
---

# Handoff

Write a brief that lets the next person or assistant continue the work without re-interviewing everyone. Include only verified facts, decisions that were actually made, open questions, and the next action.

## When to use

- A session is ending and the work is unfinished.
- Work is moving from one assistant to another, such as Claude to ChatGPT, or Cursor to Copilot.
- A teammate is picking up a campaign, research memo, or approval queue.
- The user says “hand this off,” “write a handoff,” or “brief the next session.”

## How to run

1. **Name the job** in one sentence: what this work is, and what “done” means.
2. **List verified facts only.** For each fact, name the source: a file, a URL, a dated report, or a decision the user confirmed in this session. If you cannot verify it, move it to open questions.
3. **List decisions made.** Include who decided, when if known, and what was rejected if that still matters.
4. **List open questions and `TODO` items.** Each item needs an owner if one is known.
5. **State the next action** as one concrete step the next session can start.
6. **Point to the working files** the next session should read, such as the context sheet, glossary, rubric, draft, and approval queue.
7. **Name the approval state.** Say what is drafted, what is waiting on a human, and what must not be sent, published, or spent yet.

### Handoff shape

```
Job
Finish the launch email draft and queue it for approval. Do not send.

Verified facts
- Goal: book 20-minute calls with Segment A. Source: brief confirmed 12 Mar.
- Offer name: Example Offer. Source: glossary.md.

Decisions made
- Channel: email only for this cycle. Decided by the campaign owner.

Open questions
- TODO: final proof point for the results claim. Owner: product marketing.

Next action
Revise the draft against eval-rubric.md, then add one approval item to waiting-on-me.md.

Do not
Send, schedule, or publish the email.
```

## Rules

- Finding first: start with the job and the current status.
- Verified facts only. Mark guesses as guesses, or leave them out.
- Do not paste secrets, passwords, or full customer lists into a handoff that might be copied into another tool.
- Keep the brief short enough to read in a few minutes. Link or name files instead of pasting entire drafts unless the next tool cannot open those files.
- If the previous session left conflicting notes, show the conflict. Do not smooth it over.
- The next assistant should be able to start from this brief plus the named files.

## Done

The handoff is done when:

- The job, status, verified facts, decisions, open questions, and next action are all present.
- Every fact has a source or is moved to open questions.
- Approval state is explicit.
- The next session could continue without asking “where were we?”
