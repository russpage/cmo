---
name: loop-me
description: Structured critique-and-revise loop that scores a marketing draft against an eval rubric and iterates until it passes or hits a human decision point. Use when reviewing campaign copy, emails, briefs, landing pages, or executive reports before human approval.
---

# Loop Me

Take a marketing draft, score it against a written rubric, revise what failed, and repeat. Stop when the draft passes or when the next change needs a human decision.

## When to use

- A campaign, email, landing page, brief, or executive report needs a quality pass before a person reviews it.
- The user says “loop me,” “score this,” “keep revising until it passes,” or “QA this draft.”
- A first draft exists and the team has a rubric, or can use the starter rubric in `templates/eval-rubric.md`.

Do not use this skill to invent a strategy from a blank page. Use grill-me first when the plan itself is still unsettled.

## How to run

1. **Collect the inputs.** Get the draft, the audience, the offer, the goal, and the rubric. If no rubric is provided, use `templates/eval-rubric.md` and say that you did.
2. **Score before you rewrite.** Walk every Pass/Fail gate. For each gate, mark Pass or Fail and quote the line or section that caused the mark.
3. **Report the score in this order:**
   - Finding: Pass, Fail, or Needs a human decision.
   - Failed gates, each with the evidence.
   - The smallest set of revisions that would clear those gates.
4. **Revise only the failed parts**, unless a failed gate shows the whole draft is aimed at the wrong job.
5. **Score the new draft again.** Keep a short loop log: round number, what failed, what changed.
6. **Stop** when one of these is true:
   - Every gate passes.
   - A remaining issue is a business choice (price, claim, audience, legal risk, budget, brand exception).
   - Three full revise-and-score rounds have not produced a pass. Then stop and ask for a human decision rather than looping forever.
7. **Hand off for approval.** A passing draft is ready for a person to review. It is not approved to send, publish, or spend.

### Loop log format

```
Round 2
Result: Fail
Failed gates:
- Proof: the draft claims “industry-leading results” with no source.
Changes made:
- Replaced the claim with the approved proof point from the brief, or marked the claim TODO if no proof was supplied.
```

## Rules

- Score against the rubric, not against personal taste.
- Quote the draft. Do not fail a gate with a vague note such as “make it punchier.”
- Prefer the smallest revision that clears the gate.
- Do not add new claims, prices, testimonials, or numbers that were not in the source materials.
- If a gate needs a fact you do not have, mark the gate Fail or `TODO`. Do not guess.
- Keep attribution, direct influence, and incrementality in their own lanes if the draft reports results. A click is not proof of lift.
- Do not send, publish, schedule, or spend. Queue that action for a human.
- If the user changes the goal mid-loop, stop, record the new goal, and start a new loop.

## Done

The loop is done when:

- The latest draft is attached or pasted in full.
- The final scorecard shows Pass on every gate, or names the human decision that blocks a pass.
- The loop log shows what changed and why.
- Any send, publish, or spend step is listed as waiting on a named approver.

A passing score means the draft is ready for human review. It does not mean the work is live.
