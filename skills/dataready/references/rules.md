# Transformation rules

Apply only rules supported by source semantics and the agreed contract. Log the rule, affected count, before/after examples with sensitive values redacted, and unresolved exceptions.

| Data | Handling |
| --- | --- |
| Nulls | Distinguish empty, unknown, not applicable and zero. Map sentinel strings only when documented; preserve original distinctions. |
| Text | Normalize encoding and agreed whitespace; preserve accents and meaningful punctuation. Apply case rules per field, not globally. |
| IDs and postal codes | Keep as strings, preserve leading zeros and source namespace. Do not recover lost digits by guessing. |
| Phones | Parse with maintained numbering metadata and known country context; keep extensions separately. Emit E.164 only when parsing supports it. Preserve invalid/ambiguous values for review. A plausible number is not verified ownership or reachability. |
| Email | Trim surrounding whitespace, normalize domain case, preserve original and avoid provider-specific dot/plus rewriting. Syntax checks do not prove deliverability or consent. |
| Dates | Require locale for ambiguous inputs. Distinguish dates from timestamps. Preserve timezone/offset; document UTC conversion and ambiguous daylight-saving times. Handle Excel date systems explicitly. Never turn an unknown timezone into UTC by assumption. |
| Money | Use decimal or integer minor units with currency and scale. Distinguish gross/net, discounts, tax, shipping and refunds. Never sum mixed currencies without an explicit conversion rule and dated rate source. |
| Numbers and units | Confirm decimal/thousands separators and units. Record conversions; do not infer missing units from magnitude alone. |
| Addresses | Preserve source parts; standardize using known country rules. Distinguish billing from shipping. Treat geocoding as enrichment with provider, date and confidence, not a correction guaranteed true. |
| Categories | Maintain explicit mappings and an unmapped bucket. Separate unknown from other. Preserve source labels. |
| Entity matches | Use evidence from multiple fields and source precedence. Shared household contact details do not prove identity. Avoid transitive fuzzy merges unless the whole cluster remains consistent. |
| Outliers | Flag first; remove or cap only under an explicit rule tied to use. |
| Unstructured extraction | Keep page/section/cell evidence and uncertainty. Separate quoted facts from inferred labels. Reconcile extraction against source samples and available totals. |

## Keys and joins

Define grain before proposing keys. Check uniqueness in each source before joining. Validate expected one-to-one, one-to-many or many-to-many behavior; compare counts and additive measures before and after. Keep source IDs even when generating surrogate keys.

## Repeatability

Keep raw, staged and accepted outputs distinct. Version schemas, mappings and rules. Use deterministic conflict resolution. For recurring loads test duplicate delivery, replay, late updates and deletes. A retry must not create additional logical records.

## Scope and evidence

Use full scans for readiness gates when practical. When only sampling is possible, give coverage and leave untested gates provisional. List which checks were executed, failed, waived or not run. Include owner and rationale for waivers. Never fabricate a pass because a parser or destination was unavailable.
