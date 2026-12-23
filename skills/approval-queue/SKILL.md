---
name: approval-queue
description: Human-in-the-loop brakes for marketing work. Agents draft and QA-check the work, then queue one single concrete action per item in waiting-on-me.md for human approval before anything sends, publishes, or spends.
---

# Approval Queue

Agents may draft, research, and check work. A human approves anything that sends, publishes, or spends. The queue lives in `waiting-on-me.md`. Each item asks for one concrete action.

## When to use

- A draft is ready and the next step would send an email, publish a page, launch an ad, change a live automation, or spend money.
- The user asks to “queue this,” “put it on waiting-on-me,” or “prepare this for my approval.”
- An assistant is about to take an external action and no approval is recorded.

Use this skill together with loop-me when the draft still needs a quality pass.

## How to run

1. **Finish the draft and the QA check first.** Do not queue unfinished work unless the user asked to park a decision.
2. **Open or create `waiting-on-me.md`.** If the user is working from the starter template, keep that file’s item format.
3. **Write one item per action.** “Approve the launch email and the paid boost” is two items, not one.
4. **Make the action concrete.** Name the asset, the audience or destination, the date if known, and what will happen if the human says yes.
5. **Attach the evidence.** Link or paste the draft, the rubric score, and any source the approver needs.
6. **Stop.** Tell the user the item is waiting. Do not send, publish, schedule, or spend.
7. **After a human decision**, record Approved, Changes requested, or Rejected, with the date and the person’s name or role. Only then may the approved action proceed, and only within the exact scope that was approved.

### Item format

```
## Item 4 — Approve launch email send
Status: Waiting
Action if approved: Send the approved launch email to Segment A on 18 Mar at 09:00 local time.
Asset: drafts/launch-email-v3.md
QA: eval-rubric.md score Pass on 17 Mar
Risk if we wait: the webinar reminder misses the 48-hour window.
Decision:
- [ ] Approved
- [ ] Changes requested
- [ ] Rejected
Notes:
```

One item. One action. One decision.

## Rules

- Draft and check. Then queue. Then wait.
- One item equals one action. Split bundled requests.
- Never treat silence as approval.
- Never treat a passing QA score as approval to go live.
- If the human approves a changed version, queue the changed version. Do not reuse an old approval.
- If the destination, audience, budget, or send time changes, write a new item.
- Keep private audience details inside the private working files. Do not copy them into a public repository.
- If you cannot write to `waiting-on-me.md` in this session, paste the item in chat and ask the user to save it.

## Done

The queue step is done when:

- Every send, publish, or spend action has its own waiting item, or is already recorded as decided.
- Each item names one concrete action, the asset, and the QA status.
- The assistant has stopped and asked the human to decide.
- Nothing external has been sent, published, or charged.
