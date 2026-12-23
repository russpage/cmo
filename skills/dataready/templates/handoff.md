# DataReady handoff

## Decision
- Intended use and destination:
- Status: Ready / Ready with conditions / Blocked / Provisional
- Critical blockers and conditions:
- Coverage: full scan or sample, with method and counts
- Checks executed versus not run:
- Open decisions and owner:

## Source inventory
| Source ID | File/export | Version or digest | Sheet/page | Method | Source rows | Limitations |
| --- | --- | --- | --- | --- | --- | --- |

## Data contract and mapping
| Source field | Target field | Meaning and grain | Type | Required | Format/unit/timezone | Rule | Source precedence |
| --- | --- | --- | --- | --- | --- | --- | --- |

## Quality gates
| Check | Critical? | Threshold | Observed numerator/denominator | Pass/fail/not run | Action |
| --- | --- | --- | --- | --- | --- |

## Reconciliation
Show counts at every stage and a non-overlapping record disposition ledger. Show duplicate groups and merged-source-to-survivor mappings separately. Explain one-to-many extraction or join expansion. Reconcile applicable monetary/control totals at a common grain, unit and currency.

## Transformation and decision log
| Rule/version | Fields | Affected count | Reason | Reversible mapping | Exceptions |
| --- | --- | --- | --- | --- | --- |

## Deliverables
- Accepted dataset and format:
- Quarantine and reason codes:
- Ambiguous matches requiring review:
- Dictionary and mapping:
- Reproducible code, dependency versions and execution command:
- Validation results and source lineage:
- Missing/unavailable artifacts:

## Recurring load contract, if applicable
Keys; upserts; event/ingestion timestamps; watermark; late arrivals; deletes; retries; replay/backfill; schema drift; monitoring; rollback.

## Limits
State what was inspected, transformed, executed and verified. State what still requires a business decision or destination test.
