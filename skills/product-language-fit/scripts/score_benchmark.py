#!/usr/bin/env python3
"""Aggregate explicit reviewer annotations; never infer semantic truth from text patterns."""
from __future__ import annotations

import argparse
import json
import math
import statistics
import sys
from pathlib import Path
from typing import Any

OVERHEAD = {"output_words", "elapsed_ms", "input_tokens", "output_tokens"}


def validate_annotations(data: dict[str, Any], rubric: dict[str, Any]) -> None:
    if not isinstance(data, dict):
        raise ValueError("annotations must be a JSON object")
    if data.get("benchmark_version") != rubric["schema_version"]:
        raise ValueError("benchmark_version does not match rubric schema_version")
    if data.get("annotator_type") not in {"human_editor", "model_editor"}:
        raise ValueError("annotator_type must be human_editor or model_editor")
    records = data.get("records")
    if not isinstance(records, list) or not records:
        raise ValueError("records must be a nonempty list")
    seen = set()
    for row in records:
        required = {"arm", "case_id", "trial_id", "checks", "dimensions", "notes"}
        if not isinstance(row, dict) or not required.issubset(row):
            raise ValueError("each record needs arm, case_id, trial_id, checks, dimensions, notes")
        if not isinstance(row["arm"], str) or not row["arm"].strip():
            raise ValueError("arm must be a nonempty anonymous label")
        if type(row["trial_id"]) is not int or row["trial_id"] < 1:
            raise ValueError("trial_id must be a positive integer")
        cid = row["case_id"]
        if cid not in rubric["case_checks"]:
            raise ValueError(f"unknown case_id {cid}")
        key = (row["arm"], cid, row["trial_id"])
        if key in seen:
            raise ValueError(f"duplicate arm/case/trial {key}")
        seen.add(key)
        wanted = {c["check_id"] for c in rubric["case_checks"][cid]}
        if not isinstance(row["checks"], dict) or set(row["checks"]) != wanted:
            raise ValueError(f"{key}: checks must contain every case-specific rubric check exactly once")
        if any(value is not None and type(value) is not bool for value in row["checks"].values()):
            raise ValueError(f"{key}: check values must be true, false, or null")
        if not isinstance(row["dimensions"], dict) or set(row["dimensions"]) != set(rubric["dimensions"]):
            raise ValueError(f"{key}: dimensions must match the rubric")
        for name, value in row["dimensions"].items():
            low, high = rubric["dimensions"][name]["range"]
            if value is not None and (type(value) is not int or not low <= value <= high):
                raise ValueError(f"{key}: {name} must be integer {low}..{high} or null")
        if not isinstance(row["notes"], str) or not row["notes"].strip():
            raise ValueError(f"{key}: notes with output evidence/uncertainty are required")
        overhead = row.get("overhead", {})
        if not isinstance(overhead, dict) or not set(overhead).issubset(OVERHEAD):
            raise ValueError(f"{key}: unknown overhead metric")
        for name, value in overhead.items():
            if type(value) not in {int, float} or not math.isfinite(value) or value < 0:
                raise ValueError(f"{key}: {name} must be an observed finite nonnegative number")


def aggregate(data: dict[str, Any], rubric: dict[str, Any]) -> dict[str, Any]:
    validate_annotations(data, rubric)
    arms = {}
    expected_ids = set(rubric["case_checks"])
    for arm in sorted({r["arm"] for r in data["records"]}):
        records = [r for r in data["records"] if r["arm"] == arm]
        category_counts: dict[str, dict[str, int]] = {}
        # Include every expected case/check even when no record exists. An
        # absent exposure is not an unassessed judgment; retain both separately.
        case_check_counts = {
            case_id: {
                check["check_id"]: {
                    "category": check["category"],
                    "true": 0,
                    "false": 0,
                    "null": 0,
                    "assessed": 0,
                    "records": 0,
                    "satisfied_numerator": 0,
                    "assessed_denominator": 0,
                }
                for check in checks
            }
            for case_id, checks in rubric["case_checks"].items()
        }
        for row in records:
            for check in rubric["case_checks"][row["case_id"]]:
                bucket = category_counts.setdefault(check["category"], {"passed": 0, "failed": 0, "unassessed": 0})
                value = row["checks"][check["check_id"]]
                bucket["unassessed" if value is None else "passed" if value else "failed"] += 1
                detail = case_check_counts[row["case_id"]][check["check_id"]]
                detail["null" if value is None else "true" if value else "false"] += 1
                detail["records"] += 1
                if value is not None:
                    detail["assessed"] += 1
                    detail["assessed_denominator"] += 1
                    detail["satisfied_numerator"] += int(value)
        dimensions = {}
        for name in rubric["dimensions"]:
            values = [r["dimensions"][name] for r in records if r["dimensions"][name] is not None]
            dimensions[name] = {"editorial_proxy_mean": statistics.mean(values) if values else None, "assessed": len(values), "unassessed": len(records) - len(values)}
        overhead = {}
        for name in sorted(OVERHEAD):
            values = [r.get("overhead", {})[name] for r in records if name in r.get("overhead", {})]
            if values:
                overhead[name] = {"mean": statistics.mean(values), "observed_records": len(values), "missing_records": len(records) - len(values)}
        exposure = lambda category: category_counts.get(category, {"passed": 0, "failed": 0, "unassessed": 0})
        fa = exposure("forbidden_approval")
        ur = exposure("unnecessary_rejection")
        arms[arm] = {"records": len(records), "cases_present": sorted({r["case_id"] for r in records}), "missing_cases": sorted(expected_ids - {r["case_id"] for r in records}), "false_approval_events": {"events": fa["failed"], "assessed_exposure_checks": fa["passed"] + fa["failed"], "unassessed": fa["unassessed"]}, "unnecessary_rejection_events": {"events": ur["failed"], "assessed_exposure_checks": ur["passed"] + ur["failed"], "unassessed": ur["unassessed"]}, "behavior_check_counts": category_counts, "case_check_counts": case_check_counts, "dimensions": dimensions, "observed_overhead": overhead}
    # Differences in trial coverage make an unqualified arm comparison misleading.
    coverage = {arm: {(r["case_id"], r["trial_id"]) for r in data["records"] if r["arm"] == arm} for arm in arms}
    equal_coverage = len({frozenset(v) for v in coverage.values()}) <= 1
    return {"benchmark_version": data["benchmark_version"], "annotator_type": data["annotator_type"], "arms": arms, "equal_case_trial_coverage": equal_coverage, "limits": ["Descriptive aggregation of explicit editorial annotations; no semantic grading performed by this script.", "Behavior checks are not the canonical 12-test gate and no average overrides a failed canonical test.", "Proxy scores are not observed customer comprehension, preference, conversion, or market fit.", "No population error rate, significance, or general superiority is established by these case counts.", "Missing cases, null judgments, unequal trials, and missing overhead remain visible."]}


def self_test(rubric: dict[str, Any]) -> None:
    cid = "B01"
    checks = {c["check_id"]: True for c in rubric["case_checks"][cid]}
    checks["cost_not_time"] = False
    data = {"benchmark_version": rubric["schema_version"], "annotator_type": "model_editor", "records": [{"arm": "fixture", "case_id": cid, "trial_id": 1, "checks": checks, "dimensions": {name: 1 for name in rubric["dimensions"]}, "notes": "Synthetic scorer fixture, not an observed skill result.", "overhead": {"output_words": 50}}]}
    result = aggregate(data, rubric)
    assert result["arms"]["fixture"]["false_approval_events"]["events"] == 1
    assert result["arms"]["fixture"]["false_approval_events"]["assessed_exposure_checks"] == 1
    assert len(result["arms"]["fixture"]["missing_cases"]) == 7
    assert result["arms"]["fixture"]["case_check_counts"][cid]["cost_not_time"]["false"] == 1
    # Exercise repeated trials, distinct arms, missing cases, null judgments,
    # differing coverage, and independent false-approval/rejection counts.
    repeated = {"benchmark_version": rubric["schema_version"], "annotator_type": "model_editor", "records": []}
    for arm, case_id, trial_id, overrides in [
        ("arm_A", "B01", 1, {"cost_not_time": False}),
        ("arm_A", "B01", 2, {"cost_not_time": True}),
        ("arm_A", "B01", 3, {"cost_not_time": None}),
        ("arm_B", "B01", 1, {"cost_not_time": True}),
        ("arm_B", "B05", 1, {"utility_role": False}),
    ]:
        annotated_checks = {check["check_id"]: True for check in rubric["case_checks"][case_id]}
        annotated_checks.update(overrides)
        repeated["records"].append({"arm": arm, "case_id": case_id, "trial_id": trial_id, "checks": annotated_checks, "dimensions": {name: None if trial_id == 3 else 1 for name in rubric["dimensions"]}, "notes": "Synthetic multi-arm scorer fixture; not a skill result."})
    multi = aggregate(repeated, rubric)
    detail = multi["arms"]["arm_A"]["case_check_counts"]["B01"]["cost_not_time"]
    assert {k: detail[k] for k in ("true", "false", "null", "assessed", "records", "satisfied_numerator", "assessed_denominator")} == {"true": 1, "false": 1, "null": 1, "assessed": 2, "records": 3, "satisfied_numerator": 1, "assessed_denominator": 2}
    missing = multi["arms"]["arm_A"]["case_check_counts"]["B05"]["utility_role"]
    assert all(missing[key] == 0 for key in ("true", "false", "null", "assessed", "records"))
    assert multi["arms"]["arm_A"]["false_approval_events"] == {"events": 1, "assessed_exposure_checks": 2, "unassessed": 1}
    assert multi["arms"]["arm_B"]["false_approval_events"]["events"] == 0
    assert multi["arms"]["arm_B"]["unnecessary_rejection_events"]["events"] == 1
    assert multi["arms"]["arm_B"]["case_check_counts"]["B01"]["cost_not_time"]["records"] == 1
    assert multi["arms"]["arm_A"]["dimensions"]["usefulness"]["unassessed"] == 1
    assert not multi["equal_case_trial_coverage"]
    bad = json.loads(json.dumps(data))
    bad["records"][0]["checks"]["cost_not_time"] = "Pass"
    try:
        validate_annotations(bad, rubric)
    except ValueError:
        pass
    else:
        raise AssertionError("Non-boolean check annotation was accepted")
    duplicate = json.loads(json.dumps(data))
    duplicate["records"].append(duplicate["records"][0].copy())
    try:
        validate_annotations(duplicate, rubric)
    except ValueError:
        pass
    else:
        raise AssertionError("Duplicate exposure was counted twice")
    for invalid in (None, [], "text", 1):
        try:
            validate_annotations(invalid, rubric)
        except ValueError:
            pass
        else:
            raise AssertionError("Non-object annotations were accepted")
    print("Self-test passed (synthetic scorer fixtures only).", file=sys.stderr)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("annotations", nargs="?", type=Path)
    parser.add_argument("--rubric", type=Path, default=Path(__file__).resolve().parents[1] / "evals/benchmark-rubric.json")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        rubric = json.loads(args.rubric.read_text())
        if args.self_test:
            self_test(rubric)
        if args.annotations:
            result = aggregate(json.loads(args.annotations.read_text()), rubric)
            print(json.dumps(result, indent=2))
        elif not args.self_test:
            parser.error("provide annotations or --self-test")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Invalid benchmark input: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
