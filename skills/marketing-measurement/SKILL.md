---
name: marketing-measurement
description: Plain-English measurement discipline that separates attribution, direct influence, and incrementality so marketing reports never treat correlation as causal lift. Use when reading campaign results, writing an executive report, or deciding what a number is allowed to claim.
---

# Marketing Measurement

Report marketing results in three separate lanes. Do not mix them. A click, a promo code, and a holdout test answer different questions.

## When to use

- Someone asks “did this campaign work?”
- A dashboard, weekly report, or executive summary includes marketing numbers.
- A draft claims that a channel “drove,” “caused,” or “lifted” revenue or pipeline.
- The user asks for attribution, ROI, incrementality, or “how did you hear about us” results.

## How to run

1. **Restate the decision** the numbers are supposed to support, such as “Should we repeat this webinar?”
2. **Sort every number into one lane:**
   - **Attribution:** credit assigned by a tracking rule after a click or other recorded touch. Example: last-click revenue in an analytics tool.
   - **Direct influence:** a response tied to the marketing action without a full causal test. Examples: promo-code redemptions, unique landing-page form fills from a campaign URL, or a self-reported “how did you hear about us.”
   - **Incrementality:** lift measured by comparing a group that received the marketing with a holdout group that did not, or another design that can support a causal claim.
3. **Write the finding first**, using only the strongest lane the evidence actually supports.
4. **Show the lanes in separate sections.** If a lane has no data, write `not measured`.
5. **List what the numbers cannot say.** A rise after a campaign is not proof the campaign caused the rise.
6. **Recommend the next measurement step** if the decision needs a stronger lane than the current data can support.

### Report shape

```
Finding
We can show attributed pipeline and promo-code redemptions. We cannot yet claim incremental lift.

Attribution
- Last-click pipeline from the campaign URL: [figure from the named report, with date].
- This is credit under a tracking rule. It is not proof of lift.

Direct influence
- Promo code EXAMPLE redeemed 42 times. Source: order export, 23 Dec 2026.
- Self-reported “how did you hear about us”: 18 replies named the webinar.

Incrementality
- Not measured. No holdout was run.

What we should not say
- “The campaign caused a 12% revenue increase.” That comparison has no holdout.

Next measurement step
- If the repeat decision needs a causal claim, design a holdout before the next send.
```

## Rules

- Keep the three lanes labeled in every report.
- Use “attributed to,” “associated with,” or “redeemed with” when that is what the data shows.
- Use “incremental” or “caused” only when a holdout or equivalent test supports it.
- Do not add attributed revenue to promo-code revenue and call the sum “total impact.” Those lanes can overlap.
- Do not treat a platform’s conversion column as incrementality.
- Do not invent baselines, lift percentages, or missing spend.
- If the user supplies only one lane, report that lane and mark the others `not measured`.
- Keep private figures inside the private report. Public examples stay generic.

## Done

The measurement job is done when:

- The finding matches the strongest lane the evidence supports.
- Attribution, direct influence, and incrementality each have their own section.
- Missing lanes say `not measured`.
- Causal language appears only with causal evidence.
- The next measurement step is named if the decision needs more than the current lanes can show.
