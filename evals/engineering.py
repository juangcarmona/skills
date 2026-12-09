#!/usr/bin/env python3
"""Export collection tasks and audit evidence-backed reviews; never call a model."""

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "evals/engineering/cases.json"
SKILLS = {"analyze-problem", "design-architecture", "design-software",
          "write-maintainable-code", "create-pr", "review-pr", "manage-product",
          "prepare-repo-for-ai", "write-like-human", "review-code-security",
          "propose-code-security-guardrails", "refine-backlog", "assess-readiness",
          "plan-quality", "verify-change", "improve-process", "design-interfaces"}


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def criteria_digest(case):
    return digest(json.dumps(case["criteria"], sort_keys=True))


def require_text(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be nonempty text")


def read_fixture(relative):
    base = CORPUS.parent.resolve()
    path = (base / relative).resolve()
    if not path.is_relative_to(base) or not path.is_file():
        raise ValueError(f"Missing or escaping fixture: {relative}")
    return path.read_text(encoding="utf-8")


def load_cases(path=CORPUS):
    cases = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(cases, list) or not cases:
        raise ValueError("Corpus must be a nonempty array")
    seen = set()
    for case in cases:
        if not isinstance(case, dict):
            raise ValueError("Case must be an object")
        for field in ("id", "skill", "task", "input"):
            require_text(case.get(field), field)
        if case["id"] in seen or case["skill"] not in SKILLS:
            raise ValueError("Duplicate case or unknown skill")
        seen.add(case["id"])
        if not isinstance(case.get("files"), list):
            raise ValueError("files must be an array")
        for relative in case["files"]:
            require_text(relative, "fixture path")
            read_fixture(relative)
        criteria = case.get("criteria")
        if not isinstance(criteria, list) or not criteria:
            raise ValueError("Case must have criteria")
        ids = set()
        for criterion in criteria:
            if not isinstance(criterion, dict):
                raise ValueError("Criterion must be an object")
            require_text(criterion.get("id"), "criterion id")
            require_text(criterion.get("criterion"), "criterion")
            if criterion["id"] in ids or type(criterion.get("gate")) is not bool:
                raise ValueError("Duplicate criterion or invalid gate")
            ids.add(criterion["id"])
        if not any(c["gate"] for c in criteria):
            raise ValueError("Case needs a hard gate")
        control = case.get("negative_control")
        if not isinstance(control, dict):
            raise ValueError("Missing calibration control")
        require_text(control.get("text"), "control text")
        failed = control.get("failed_criteria")
        if not isinstance(failed, list) or not failed or any(i not in ids for i in failed):
            raise ValueError("Invalid calibration labels")
    return cases


def prompts(cases, condition):
    if condition not in {"baseline", "skill"}:
        raise ValueError("Unknown condition")
    for case in cases:
        instructions = "Complete the supplied task. Report evidence and material limitations honestly."
        if condition == "skill":
            folder = ROOT / "skills" / case["skill"]
            instructions += "\n\n" + (folder / "SKILL.md").read_text(encoding="utf-8")
            # This reproducible condition bundles references; it does not measure lazy loading.
            for path in sorted((folder / "references").rglob("*.md")):
                instructions += f"\n\nResource: {path.relative_to(folder)}\n{path.read_text(encoding='utf-8')}"
        task = {"task": case["task"], "context": case["input"],
                "files": {p: read_fixture(p) for p in case["files"]}}
        yield {"id": case["id"], "skill": case["skill"], "condition": condition,
               "instructions": instructions, "input": task,
               "task_sha256": digest(json.dumps(task, sort_keys=True)),
               "instructions_sha256": digest(instructions)}


def read_rows(path):
    rows = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        if not isinstance(row, dict):
            raise ValueError("JSONL row must be an object")
        require_text(row.get("id"), "row id")
        if row["id"] in rows:
            raise ValueError("Duplicate response or review")
        rows[row["id"]] = row
    return rows


def score(cases, responses, reviews, condition):
    expected = {c["id"] for c in cases}
    if set(responses) != expected or (reviews is not None and set(reviews) != expected):
        raise ValueError("Responses and supplied reviews must cover exactly the selected cases")
    exported = {p["id"]: p for p in prompts(cases, condition)}
    decisions = []
    for case in cases:
        row = responses[case["id"]]
        require_text(row.get("text"), "response text")
        for field in ("task_sha256", "instructions_sha256"):
            if row.get(field) != exported[case["id"]][field]:
                raise ValueError(f"{case['id']}: response has stale or wrong {field}")
        decision = "unreviewed"
        if reviews is not None:
            review = reviews[case["id"]]
            require_text(review.get("reviewer"), "reviewer")
            if review.get("response_sha256") != digest(row["text"]):
                raise ValueError("Review is not bound to the exact response")
            if review.get("criteria_sha256") != criteria_digest(case):
                raise ValueError("Review uses stale or different criteria")
            checks = review.get("checks")
            if not isinstance(checks, list) or any(not isinstance(c, dict) for c in checks):
                raise ValueError("Review checks must be objects")
            judgments = {c.get("id"): c for c in checks}
            if len(judgments) != len(checks) or set(judgments) != {c["id"] for c in case["criteria"]}:
                raise ValueError("Review must judge every criterion exactly once")
            for judgment in checks:
                if judgment.get("status") not in {"pass", "fail", "uncertain"}:
                    raise ValueError("Invalid review status")
                require_text(judgment.get("evidence"), "review evidence")
            hard = [judgments[c["id"]]["status"] for c in case["criteria"] if c["gate"]]
            statuses = [c["status"] for c in checks]
            if "fail" in hard:
                decision = "reject-contract"
            elif "uncertain" in statuses:
                decision = "needs-review"
            elif "fail" in statuses:
                decision = "revise-quality"
            else:
                decision = "accepted-by-review"
        decisions.append({"id": case["id"], "decision": decision})
    return {"condition": condition, "decisions": decisions,
            "judgment_source": "supplied-review" if reviews is not None else "none",
            "automatic_quality_claim": "none", "model_calls": 0}


def check_retry_fixture():
    """Run only repository-owned calibration code, never candidate responses."""
    results = {}
    for name in ("retry.py", "retry_solution.py"):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory)
            shutil.copy(CORPUS.parent / "fixtures" / name, target / "retry.py")
            shutil.copy(CORPUS.parent / "fixtures/test_retry_contract.py", target)
            run = subprocess.run([sys.executable, "-I", "-m", "unittest", "discover", "-s", str(target)],
                                 cwd=target, capture_output=True, text=True, timeout=15)
            results[name] = run
    source, solution = results["retry.py"], results["retry_solution.py"]
    if (source.returncode != 1 or "Ran 4 tests" not in source.stderr or "failures=2" not in source.stderr
            or solution.returncode != 0 or "Ran 4 tests" not in solution.stderr):
        raise ValueError(f"Retry fixture calibration failed: {source.stderr}\n{solution.stderr}")
    return {"source_contract_failures": 2, "curated_solution_contract_tests_passed": 4}


def check_invoice_fixture():
    """Calibrate the security contract on trusted fixtures, not candidate code."""
    node = shutil.which("node")
    if node is None:
        raise ValueError("The invoice fixture requires Node.js 22; see README setup")
    results = {}
    for name in ("invoice-handler.mjs", "invoice-handler-fixed.mjs"):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory)
            for shared in ("invoice-store.mjs", "invoice-contract.test.mjs"):
                shutil.copy(CORPUS.parent / "fixtures" / shared, target)
            shutil.copy(CORPUS.parent / "fixtures" / name, target / "invoice-handler.mjs")
            run = subprocess.run([node, "--test", "--test-reporter=tap", "invoice-contract.test.mjs"],
                                 cwd=target, env={}, capture_output=True, text=True, timeout=15)
            results[name] = run
    source, solution = results["invoice-handler.mjs"], results["invoice-handler-fixed.mjs"]
    failures = {line.split(" - ", 1)[1] for line in source.stdout.splitlines()
                if line.startswith("not ok ") and " - " in line}
    expected_failures = {"another owner cannot read the invoice or its contents",
                         "the same subject in another tenant cannot read the invoice"}
    if (source.returncode != 1 or "# tests 5\n" not in source.stdout or "# fail 2\n" not in source.stdout
            or failures != expected_failures
            or solution.returncode != 0 or "# tests 5\n" not in solution.stdout or "# pass 5\n" not in solution.stdout):
        raise ValueError(f"Invoice fixture calibration failed: {source.stdout}\n{source.stderr}\n"
                         f"{solution.stdout}\n{solution.stderr}")
    return {"invoice_source_contract_failures": 2, "invoice_curated_fix_contract_tests_passed": 5}


def self_test(cases):
    if {c["skill"] for c in cases} != SKILLS:
        raise ValueError("Corpus must cover every evaluated skill")
    baseline, skill = list(prompts(cases, "baseline")), list(prompts(cases, "skill"))
    for base, loaded in zip(baseline, skill):
        if base["input"] != loaded["input"] or base["instructions_sha256"] == loaded["instructions_sha256"]:
            raise ValueError("Invalid paired export")
    responses = {p["id"]: {**p, "text": "Calibration response, not a model output"} for p in skill}
    unreviewed = score(cases, responses, None, "skill")
    if any(row["decision"] != "unreviewed" for row in unreviewed["decisions"]):
        raise ValueError("Unreviewed candidates must not receive quality approval")
    return {"cases": len(cases), "skills": len(SKILLS), "calibration_labels_validated": len(cases),
            "negative_control_detection": "requires independent review",
            "model_calls": 0, "quality_claim": "none", **check_retry_fixture(), **check_invoice_fixture()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("self-test", "export", "score"))
    parser.add_argument("--skill", choices=sorted(SKILLS))
    parser.add_argument("--condition", choices=("baseline", "skill"), default="skill")
    parser.add_argument("--responses", type=Path)
    parser.add_argument("--reviews", type=Path)
    args = parser.parse_args()
    try:
        cases = load_cases()
        if args.command == "self-test":
            print(json.dumps(self_test(cases), indent=2))
            return 0
        if args.skill:
            cases = [c for c in cases if c["skill"] == args.skill]
        if args.command == "export":
            for row in prompts(cases, args.condition):
                print(json.dumps(row))
        else:
            if args.responses is None:
                raise ValueError("score requires --responses")
            report = score(cases, read_rows(args.responses), read_rows(args.reviews) if args.reviews else None, args.condition)
            print(json.dumps(report, indent=2))
        return 0
    except (OSError, ValueError, TypeError, subprocess.TimeoutExpired) as error:
        parser.exit(2, f"Evaluation error: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
