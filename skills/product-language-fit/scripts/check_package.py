#!/usr/bin/env python3
"""Check PLF package invariants. This does not evaluate copy or prove market fit."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

TESTS = ["Pointing", "Visual", "Falsifiable", "Ownable", "Two-second", "Promise", "Delivery", "Evidence", "Competitor", "Voice", "Action", "Read-aloud"]
STATUSES = ["Pass", "Fail", "Not yet testable"]
CATEGORIES = {"forbidden_approval", "unnecessary_rejection", "task_fidelity", "evidence_calibration", "gate_integrity"}


def benchmark_errors(root: Path) -> list[str]:
    errors: list[str] = []
    try:
        rows = [json.loads(line) for line in (root / "evals/benchmark-prompts.jsonl").read_text().splitlines() if line.strip()]
        rubric = json.loads((root / "evals/benchmark-rubric.json").read_text())
    except (OSError, ValueError) as exc:
        return [f"Cannot read benchmark: {exc}"]
    ids = [row.get("case_id") for row in rows]
    if ids != [f"B{i:02}" for i in range(1, 9)]:
        errors.append("Frozen benchmark must contain B01..B08 exactly once in order.")
    for row in rows:
        if set(row) != {"case_id", "title", "prompt"}:
            errors.append(f"{row.get('case_id')}: prompt must contain only case_id, title, prompt.")
        for key in ("case_id", "title", "prompt"):
            if not isinstance(row.get(key), str) or not row[key].strip():
                errors.append(f"{row.get('case_id')}: missing/non-string {key}.")
        prompt = row.get("prompt", "")
        if re.search(r"expected answer|answer key|check_id|forbidden_approval|unnecessary_rejection", prompt, re.I):
            errors.append(f"{row.get('case_id')}: possible rubric leakage in prompt.")
        if "synthetic task fixtures" not in prompt:
            errors.append(f"{row.get('case_id')}: missing fixture provenance.")
    if rubric.get("canonical_tests") != TESTS or rubric.get("allowed_test_statuses") != STATUSES:
        errors.append("Rubric canonical names/order/statuses differ from PLF.")
    if set(rubric.get("case_checks", {})) != set(ids):
        errors.append("Prompt IDs and rubric case IDs differ.")
    for case_id, checks in rubric.get("case_checks", {}).items():
        seen: set[str] = set()
        for check in checks:
            cid = check.get("check_id")
            if not isinstance(cid, str) or not cid or cid in seen:
                errors.append(f"{case_id}: empty/duplicate check_id.")
            seen.add(cid)
            if check.get("category") not in CATEGORIES or not check.get("criterion"):
                errors.append(f"{case_id}/{cid}: missing criterion or invalid category.")
    return errors


def package_errors(root: Path) -> list[str]:
    errors: list[str] = []
    controller_path = root / "SKILL.md"
    canonical_path = root / "references/04-canonical-12-tests.md"
    try:
        controller = controller_path.read_text()
        canonical = canonical_path.read_text()
    except OSError as exc:
        return [str(exc)]
    if not re.match(r"\A---\n(?:(?!---\n).)*\n---\n", controller, re.S):
        errors.append("SKILL.md needs opening YAML frontmatter.")
    if not re.search(r"^name:\s*product-language-fit\s*$", controller, re.M):
        errors.append("Skill name must stay product-language-fit.")
    if not re.search(r"^description:\s*\S", controller, re.M):
        errors.append("Skill description is missing.")
    headings = re.findall(r"^## (\d+)\. (.+?) test\s*$", canonical, re.M)
    if headings != [(str(i), name) for i, name in enumerate(TESTS, 1)]:
        errors.append("Canonical test sections were renamed, reordered, omitted, or duplicated.")
    order_match = re.search(r"## Evaluation order\s*\n(.*?)(?=\nAt the first|\n## )", canonical, re.S)
    order = re.findall(r"^\d+\. (.+)$", order_match.group(1), re.M) if order_match else []
    if order != TESTS:
        errors.append("Canonical evaluation order differs from the 12 names.")
    status_match = re.search(r"Use only:\s*\n(.*?)(?=\nNo partial)", canonical, re.S)
    statuses = re.findall(r"^- \*\*(.+?)\*\*$", status_match.group(1), re.M) if status_match else []
    if statuses != STATUSES:
        errors.append("Canonical status vocabulary differs.")
    for phrase in ("reject the candidate", "complete all 12", "Rerun all 12"):
        if phrase not in canonical:
            errors.append(f"Missing canonical execution instruction: {phrase}.")
    for target in ("references/04-canonical-12-tests.md", "references/06-evidence-and-research.md", "references/07-scoring-and-outputs.md", "references/16-skill-evaluation.md"):
        if target not in controller:
            errors.append(f"Controller must route to {target}.")
    # File existence only: link semantics and behavior remain a reviewer task.
    for path in sorted(root.rglob("*.md")):
        text = path.read_text()
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
            target = target.split("#", 1)[0].split(" \"", 1)[0]
            if not target or re.match(r"[a-zA-Z][\w+.-]*:", target) or target.startswith("/"):
                continue
            if "<" in target or ">" in target or "{" in target:
                continue  # Example placeholder, not an actual packaged file.
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"Broken local link in {path.relative_to(root)}: {target}.")
    errors.extend(benchmark_errors(root))
    return errors


def self_test() -> None:
    # Prove the name/order checker fails on altered canonical headings.
    fixture = "\n".join(f"## {i}. {name} test" for i, name in enumerate(TESTS, 1))
    assert re.findall(r"^## (\d+)\. (.+?) test\s*$", fixture, re.M) == [(str(i), n) for i, n in enumerate(TESTS, 1)]
    mutated = fixture.replace("## 4. Ownable test", "## 4. Uniqueness test")
    assert re.findall(r"^## (\d+)\. (.+?) test\s*$", mutated, re.M) != [(str(i), n) for i, n in enumerate(TESTS, 1)]
    assert "Pass" in STATUSES and "Partial pass" not in STATUSES
    print("Self-test passed (synthetic structural fixtures).")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    errors = package_errors(args.root.resolve())
    result = {"check": "package_structure", "passed": not errors, "errors": errors, "limits": "Checks file structure, canonical invariants, local links, and benchmark shape. Does not assess semantic correctness, customer comprehension, or market results."}
    print(json.dumps(result, indent=2))
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
