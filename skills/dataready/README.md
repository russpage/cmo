# DataReady

**Get messy data ready for the system or decision that needs it.**

Give DataReady spreadsheets, CSVs, PDFs, documents, JSON or exports. It guides an AI assistant through inspection, extraction, cleaning, deduplication and validation, then delivers a documented handoff showing what is usable and what still needs attention.

## Start here

Give your assistant [SKILL.md](SKILL.md) and the files it references. Supply your data through an authorized file or connector.

> Use DataReady to prepare these customer exports for a CRM import. Preserve the originals, standardize phone numbers where country context supports E.164, identify duplicate people, quarantine uncertain matches and report whether the import requirements pass.

If you do not know the destination yet, start with profiling. The readiness decision stays provisional until the intended use and acceptance rules are known.

## What it covers

- Source inspection and structured extraction with page, sheet or record references.
- Missing values, inconsistent types, key collisions and suspicious outliers.
- Dates, timezones, E.164 phones, email, addresses, currencies, units and leading zeros.
- Exact duplicates, probable entity matches and field conflict resolution.
- Schema contracts, relationship checks, join fan-out and reconciliation.
- Repeatable ETL/ELT transformations and recurring-load requirements.
- Traceability, quarantined records and evidence-based readiness decisions.

## What you receive

Cleaned data; records needing review; a field dictionary and mapping; transformation history; quality checks and reconciliation; reproducible code where appropriate; and a readiness report for the intended use.

## Requirements and limits

This is a portable instruction-based skill, not a standalone ETL service. The assistant needs access to your sources and suitable parsing/execution tools. Scanned PDFs require OCR; destination integrations require the appropriate connector or API access. DataReady must disclose unavailable capabilities and checks it could not run.

Formatting does not prove a value is true. A valid-looking phone is not verified ownership, and a clean contact list does not establish permission to message it. Ambiguous values and matches remain reviewable rather than being silently guessed.

## Included materials

- [SKILL.md](SKILL.md): guided workflow.
- [Transformation rules](references/rules.md): handling and validation decisions.
- [Handoff template](templates/handoff.md): outputs and readiness evidence.
- [Evaluation scenarios](evaluation/scenarios.md): regression cases for testing an assistant's behavior.

The workflow is published for use. Evaluation scenarios are provided; no production certification or automated pipeline implementation is implied.
