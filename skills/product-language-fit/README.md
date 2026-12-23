# Product Language Fit (PLF)

**Turn product facts and customer evidence into a clear, defensible reason to choose.**

By Russ Page. Version 1.3.0.

PLF guides an AI assistant through diagnosing a message, developing a supported idea, writing the requested copy, and checking it against twelve named tests. It works with positioning, names, websites, ads, email, social posts, events, and bios.

## Start here

Give your assistant this complete folder, including [SKILL.md](SKILL.md) and its referenced materials. If your assistant supports skill folders, install the folder under the name `product-language-fit`. If it supports project files, supply the controller and the required references together. A URL helps only when the assistant can actually read it; one pasted controller does not include its supporting files.

Try this with a real product and evidence:

> Use Product Language Fit to review this homepage. The audience is [customer] trying to [make progress] while dealing with [constraint]. Here are the current copy, product facts, customer observations, and alternatives. Identify the main problem before rewriting. Preserve supported facts, show the twelve checks for the current opening, and label missing evidence.

For a small edit, specify the boundary:

> Use PLF to make this approved headline clearer. Keep the existing idea and offer. Return one headline and the material reason for the change.

## What the workflow does

| Mode | Job |
|---|---|
| Diagnose | Identify whether the constraint is language, customer relevance, comparative difference, evidence, or delivery. |
| Develop | Form distinct ideas from supported product and customer material. |
| Express | Write the requested communication within approved constraints. |
| Validate and learn | Apply the canonical gate, then design or interpret real audience tests when warranted. |

The [canonical tests](references/04-canonical-12-tests.md) are Pointing, Visual, Falsifiable, Ownable, Two-second, Promise, Delivery, Evidence, Competitor, Voice, Action, and Read-aloud. Each receives Pass, Fail, or Not yet testable with a concrete reason. A mandatory failure rejects the candidate for its stated role; remaining checks diagnose repair. Revised wording is checked again.

An accurate utility label can use shared category language. A differentiated governing claim needs a supported reason to choose over the actual alternatives. The workflow preserves that distinction rather than demanding uniqueness from every sentence.

## What you receive

The requested copy or diagnosis, its material evidence gaps, and an editorial eligibility decision. Audits can include claim records, comparison analysis, messaging hierarchy, and priority changes. Short edits stay short. A [playbook template](templates/product-language-playbook.md) supports larger assignments.

## Requirements and limits

This is an instruction-based method, not a hosted service. The assistant needs access to the supplied facts and any research or file tools the assignment requires. Keep client data, credentials, and filled evidence records in your own authorized workspace.

An editorial pass does not establish observed customer understanding, purchasing behavior, conversion improvement, or proven market fit. PLF cannot create a product advantage or proof by rewriting a sentence. The [evidence reference](references/06-evidence-and-research.md) and [reporting rules](references/07-scoring-and-outputs.md) define these boundaries.

## Included materials and checks

- Sixteen references covering the method, evidence, copy, complex communications, process reality, and evaluation.
- Four templates for audits, positioning/naming, creative briefs, and language playbooks.
- Eight synthetic development cases, a separate annotation rubric, and two Python check/scoring tools.
- Optional OpenAI skill metadata and an icon; neither is required to read the method.

The check tools use Python 3.10 or newer and the standard library. From this folder:

```bash
python3 scripts/check_package.py --self-test
python3 scripts/score_benchmark.py --self-test
```

The first command checks package structure and canonical invariants. The second checks the annotation scorer on synthetic fixtures. Neither command generates marketing copy or measures customer response. Follow [the evaluation procedure](references/16-skill-evaluation.md) to run and annotate an actual comparison.

The historical eight-case comparison did not establish a clear quality advantage over its baselines. Its session logs are not included. The reusable benchmark remains a development/regression set, with real audience validation handled separately.

[Source and attribution](references/13-source-ledger.md)
