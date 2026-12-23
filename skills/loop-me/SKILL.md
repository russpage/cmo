---
name: loop-me
description: Structured critique-and-revise loop that scores a marketing draft against an eval rubric and iterates until it passes or hits a human decision point. Use when reviewing campaign copy, emails, briefs, landing pages, or executive reports before human approval.
---

# Loop Me

Take a marketing draft, score it against a written rubric, revise what failed, and repeat. Stop when the draft passes or when the next change needs a human decision.

## When to use

- A campaign, email, landing page, brief, or executive report needs a quality pass before a person reviews it.
- The user says “loop me,” “score this,” “keep revising until it passes,” or “QA this draft.”
- A first draft exists and a rubric is available, or the starter gates in this skill can be used.

Do not use this skill to invent a strategy from a blank page. Use grill-me first when the plan itself is still unsettled.

## How to run

1. **Collect the inputs.** Get the draft, the audience, the offer, the goal, and the rubric. Find the rubric in this order, and say which one you used:
   - A rubric the user attached or named.
   - A filled `eval-rubric.md` in the current working folder or Home Repo.
   - The bundled starter file `eval-rubric.md` in this skill folder, if that file is available.
   - `templates/eval-rubric.md`, if this public repository is open.
   - If none of those files are available, use the starter gates listed below and say that you did.
2. **Score before you rewrite.** Walk every gate. For each gate, mark Pass, Fail, or Not applicable. Quote the line or section that caused a Fail. Mark a gate Not applicable only when it does not apply to this asset, such as a subject-line gate on a report with no subject line.
3. **Report the score in this order:**
   - Finding: Pass, Fail, or Needs a human decision.
   - Failed gates, each with the evidence.
   - Gates marked Not applicable, with a short reason.
   - The smallest set of revisions that would clear the failed gates.
4. **Revise only the failed parts**, unless a failed gate shows the whole draft is aimed at the wrong job. Do not revise a draft just to satisfy a Not applicable gate.
5. **Score the new draft again.** Keep a short loop log: round number, what failed, what changed.
6. **Stop** when one of these is true:
   - Every required gate is Pass or Not applicable, and every applicable optional gate is Pass.
   - A remaining issue is a business choice (price, claim, audience, legal risk, budget, brand exception).
   - Three full revise-and-score rounds have not produced a pass. Then stop and ask for a human decision rather than looping forever.
7. **Hand off for approval.** A passing draft is ready for a person to review. It is not approved to send, publish, or spend.

### Starter gates, if no rubric file is available

Use these pass tests exactly. They match the starter rubric.

Required:

- Goal: the draft serves the stated goal in one clear action.
- Audience: the draft is written for the named audience, and not for everyone.
- Offer: the offer, price or commitment, and next step match the approved context.
- Facts: every factual claim is sourced, approved, or marked `TODO`. No invented numbers.
- Glossary: approved names and terms are used. Avoid-list words are absent.
- Proof: proof points come from the approved list. No unsupported superlatives.
- Measurement language: attribution, direct influence, and incrementality are not mixed. Causal claims have causal evidence.
- Call to action: there is one primary next step, and it matches the goal.
- Approval path: send, publish, or spend is not treated as already approved.
- Privacy: no private customer data, credentials, or internal-only notes appear in an external draft.

Optional, and Not applicable when they do not fit the asset:

- Subject line or headline: specific, accurate, and within the agreed length.
- Voice: matches the approved voice notes, if those notes exist.
- Accessibility: links, alt text, and reading order are usable.
- Legal or compliance: required disclaimers are present.

### Loop log format

```
Round 2
Result: Fail
Failed gates:
- Proof: the draft claims “industry-leading results” with no source.
Not applicable:
- Subject line: this draft is an executive report.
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
- If a rubric file is missing, do not stop the loop. Use the next available rubric source, including the starter gates in this skill.

## Done

The loop is done when:

- The latest draft is attached or pasted in full.
- The final scorecard shows Pass or Not applicable on every required gate, and Pass or Not applicable on every optional gate, or names the human decision that blocks a pass.
- The loop log shows what changed and why.
- Any send, publish, or spend step is listed as waiting on a named approver.

A passing score means the draft is ready for human review. It does not mean the work is live.
