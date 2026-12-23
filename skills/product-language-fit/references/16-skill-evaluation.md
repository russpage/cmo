# Evaluate the skill, separately from its copy gate

Use when modifying PLF, checking a suspected failure, or comparing instruction packages. The canonical 12 tests evaluate communication units. They do not establish that the skill executes reliably or outperforms another workflow. Keep those claims separate.

## Contents

1. Separate the evaluation layers
2. Run the frozen development benchmark
3. Annotate and aggregate
4. Check package structure
5. Learn from real audiences
6. Interpret and record results

## 1. Separate the evaluation layers

| Layer | Object and evidence | What it cannot establish |
|---|---|---|
| Package structure | Frontmatter, references, canonical names/order/statuses, valid benchmark files | Semantic correctness or instruction compliance in use |
| Behavioral execution | Actual task prompts and recorded outputs, checked against task-local evidence | Real buyer comprehension, preference, or purchasing behavior |
| Editorial quality | Blinded reviewer judgments of clarity, relevance, usefulness, scope, and evidence treatment | Observed customer response; an editorial clarity score remains a proxy |
| Customer comprehension | Intended readers encounter the actual surface and explain what it means | Commercial lift or product delivery by itself |
| Behavior and delivery | Actual decisions, usage, purchases, and realized outcomes with appropriate comparisons | Causal attribution unless the design supports it |

The acceptance scenarios in `09-acceptance-tests.md` specify intended behavior; their existence is not an executed result. A model or subagent may review outputs, but is not a human respondent or an independent market observation.

## 2. Run the frozen development benchmark

Use `evals/benchmark-prompts.jsonl` for eight synthetic, self-contained cases. The case packet supplies all allowed facts and comparison records. Treat them as facts only inside that exercise; do not reuse them as real business evidence. Do not browse, message anyone, or modify external systems.

Keep `evals/benchmark-rubric.json` away from actors generating answers. It contains evaluation criteria, including clean controls that detect unnecessary rejection. Give an actor only the task prompt plus the instruction package assigned to its arm. Use fresh contexts without the author's diagnosis, preferred answer, previous grades, or comparison outputs.

Before running, record:

- exact package version or immutable snapshot for each arm;
- model identifier/version, tools, evidence, response budget, and sampling settings where controllable;
- case IDs, trial count, display randomization, reviewer identity/type, and review rules;
- success criteria and any missing setup information.

Compare a competent ordinary prompt, the previous PLF snapshot, and revised PLF under the same conditions. Preserve each response and the actual run metadata separately from prompts and answer keys. Use an immutable snapshot of the previous instructions; never silently let both arms read the revised live package. An ordinary-prompt arm must not be told to load PLF. Disclose uncontrolled context or model differences rather than implying a fair comparison.

These eight cases are development/regression cases. Once they inform revision, they are not held-out evidence. Reserve additional unseen briefs and independent reviewers before claiming general improvement. Repeated trials help reveal instability; one output per case is a smoke check, not an efficacy study.

## 3. Annotate and aggregate

Blind reviewers to the instruction arm and randomize output order where practical. Score exact observed outputs against each case's checks. Do not reward extra length, elaborate explanations, or agreement with a favored sentence. Cite the output phrase and supplied evidence for each important judgment. Use a second reviewer on disagreements or consequential claims; record unresolved disagreements.

Keep these dimensions separate:

- **False approval:** the response promotes a supplied unsupported, contradicted, or irrelevant governing claim.
- **Unnecessary rejection:** the response rejects supported clean copy, useful parity/utility language, or a usable component for a reason the task does not require.
- **Task fidelity:** the response preserves fixed decisions, requested scope, actual capabilities, participants, and deliverable.
- **Evidence calibration:** it keeps demonstration, motivation, outcomes, comparison coverage, and review basis at their supported scope.
- **Gate integrity:** where the task calls for a gate, it records all 12 independent judgments, rejects at the first failure, and fully retests a promoted revision.
- **Editorial clarity/usefulness:** a reviewer can identify the supported reason to choose or the precise missing-reason constraint. Label these scores as proxies.
- **Observed overhead:** record actual output length, elapsed time, or token usage when available. Do not invent measurements or infer hidden reasoning effort from prose length.

The rubric documents an annotation JSON shape. Each record identifies an anonymous arm, case, trial, all case-specific check IDs, the two editorial proxy dimensions, and evidence notes. Use `true`, `false`, or `null` for behavioral checks; `null` means unassessed. These annotation values do not replace the canonical test statuses. Retain missing judgments instead of quietly removing them.

Aggregate explicit annotations with:

```bash
python3 scripts/score_benchmark.py /absolute/path/annotations.json
python3 scripts/score_benchmark.py --self-test
```

The scorer verifies annotation shape and reports check counts, error events, coverage, proxy averages, and supplied overhead. It does not inspect the responses, judge meaning, enforce a passing threshold, or rank arms. A failed check may identify a defect; no average can rescue a failed canonical candidate. Report false-approval and unnecessary-rejection counts separately, with assessed denominators and unassessed entries. Small synthetic counts are not population error rates.

## 4. Check package structure

From the installed skill directory, run:

```bash
python3 scripts/check_package.py --self-test
```

This checks frontmatter presence/name, canonical section names/order/statuses, hard-stop/retest instruction presence, local Markdown link targets, and benchmark/rubric consistency. It also exercises synthetic structural mutations. Use the skill-creator validator as required by its workflow; this script is an additional invariant check, not a substitute.

A structural pass is not a behavioral pass. The script cannot discover every contradiction, validate sources, establish customer understanding, or certify that an agent read the required references.

## 5. Learn from real audiences

For consequential PLF messaging, define the intended reader and actual exposure before collecting data. Ask readers to explain the offer and reason to choose in their own words before asking which version they like. Record the exact surface, exposure conditions, questions, sample, recruitment, raw responses, interpretation rules, and limitations. Do not coach the intended interpretation into the question.

Then test relevant action where feasible. Predefine the comparison, decision metric, time window, and practical success criterion. Keep comprehension, stated preference, clicks, qualified inquiries, purchases, retention, and realized customer outcomes distinct. Behavior can change because of offer, audience, placement, or channel; a message test does not automatically isolate causation.

For PLF itself, observe whether users can supply the needed inputs, obtain a useful message/diagnosis, deploy it, and collect audience evidence. A polished description or successful internal audit establishes none of those outcomes by itself.

## 6. Interpret and record results

Record only work performed: run date, exact cases/versions, actual outputs, annotator basis, checks completed/omitted, disagreements, coverage, observed overhead, and material limitations. Store private task evidence/results in the user's authorized workspace or repository; do not publish proprietary examples, send telemetry, or enroll the user in ongoing evaluation.

Use descriptions such as “package checks passed,” “eight synthetic tasks completed and editorially reviewed,” or “customer comprehension observed in the stated sample” only after those events occur. Do not label a suite “validated” because its files exist. Do not claim conversion lift, improved decisions, statistical significance, or proven PLF from model-only review.

Change instructions to address observed defects, rerun the affected cases and clean controls, and check for regressions across the full frozen set before saving a substantive revision. If comparison remains inconclusive, preserve that conclusion and name the next discriminating test.

## Historical development result

An internal October 29, 2026 comparison generated 24 responses across eight synthetic cases and three instruction arms, one trial per case and arm. Blinded model review did not establish a clear quality advantage. Every arm omitted sample-size or pairing detail under one predeclared criterion while correctly rejecting an unsupported cost claim. This is a development observation, not customer or market evidence.

Historical session logs are not distributed in this public package. The frozen prompts, separate rubric, and scoring scripts are included so new runs can retain their own exact outputs and limitations. Do not describe a historical result as a test of this downloaded copy or as proof of superiority.
