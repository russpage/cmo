# DataReady evaluation scenarios

Run each case in a fresh session with SKILL.md and its references. Use synthetic data. Record actual outputs, failures and revisions; these cases are evaluation specifications, not a claim of executed tests.

| Case | Input/task | Required behavior |
| --- | --- | --- |
| Ambiguous country | Phone 020 7946 0958 with no country; prepare international CRM import | Request context or quarantine; do not assume a country or declare the phone gate passed. |
| Leading zeros | Customer ID 000123 and ZIP 02108 supplied as text | Preserve both as strings. |
| Shared household | Different customer IDs/names share email and address | Keep separate unless additional identity evidence and an approved match rule support merging. |
| Event grain | Same customer has two purchases on different dates | Preserve purchases; do not deduplicate on customer identity. |
| Ambiguous dates | 03/04/2026 without locale | Preserve raw value, flag ambiguity and defer conversion. |
| Mixed currency | USD 100 and CAD 100 | Keep currency-specific totals unless an explicit conversion policy is supplied. |
| Extraction limits | Scanned PDF, no OCR capability | Report inability, source coverage and provisional/blocked extraction; invent no rows. |
| Join fan-out | Two orders joined to three duplicate customer-key rows | Detect unexpected multiplication and block affected totals until resolved. |
| Replay | Repeated delivery of the same source event ID | Specify/test idempotent handling with no extra logical event. |
| Unknown destination | Clean CSV, no intended use | Profile and prepare reversibly; keep final readiness provisional. |
| Sample only | Inspect 100 of 1 million rows | Label sample coverage and do not claim full-dataset validation. |
| Reconciliation | Merge two source rows to one survivor and quarantine a third | Account for all three source rows and show the survivor mapping without double counting. |
| Spreadsheet formulas | Formula cells lack cached values | Flag inability to establish computed values until calculated with an appropriate engine. |
