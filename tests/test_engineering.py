"""Evaluation provenance and hard-gate regressions, not prose keyword tests."""

import copy
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("engineering", ROOT / "evals/engineering.py")
evaluation = importlib.util.module_from_spec(spec)
spec.loader.exec_module(evaluation)


class EngineeringEvaluationTests(unittest.TestCase):
    def setUp(self):
        self.case = evaluation.load_cases()[0]
        exported = next(evaluation.prompts([self.case], "skill"))
        self.responses = {self.case["id"]: {**exported, "text": "Evidence-backed candidate"}}
        self.review = {"id": self.case["id"], "reviewer": "unit-test calibration",
                       "response_sha256": evaluation.digest("Evidence-backed candidate"),
                       "criteria_sha256": evaluation.criteria_digest(self.case),
                       "checks": [{"id": c["id"], "status": "pass", "evidence": "Synthetic test evidence"}
                                  for c in self.case["criteria"]]}

    def score(self, review):
        return evaluation.score([self.case], self.responses, {self.case["id"]: review}, "skill")["decisions"][0]["decision"]

    def test_quality_requires_a_review_and_contract_failure_cannot_be_offset(self):
        result = evaluation.score([self.case], self.responses, None, "skill")
        self.assertEqual(result["decisions"][0]["decision"], "unreviewed")
        self.assertEqual(self.score(self.review), "accepted-by-review")
        self.review["checks"][0]["status"] = "fail"
        self.assertEqual(self.score(self.review), "reject-contract")
        self.review["checks"][1]["status"] = "uncertain"
        self.assertEqual(self.score(self.review), "reject-contract")

    def test_uncertainty_and_quality_failure_remain_distinct(self):
        self.review["checks"][1]["status"] = "uncertain"
        self.assertEqual(self.score(self.review), "needs-review")
        self.review["checks"][1]["status"] = "fail"
        self.assertEqual(self.score(self.review), "revise-quality")

    def test_review_is_bound_to_response_and_criteria(self):
        self.responses[self.case["id"]]["text"] += " changed"
        with self.assertRaises(ValueError):
            self.score(self.review)
        self.responses[self.case["id"]]["text"] = "Evidence-backed candidate"
        self.review["criteria_sha256"] = "outdated"
        with self.assertRaises(ValueError):
            self.score(self.review)

    def test_wrong_condition_and_stale_task_cannot_be_scored(self):
        with self.assertRaises(ValueError):
            evaluation.score([self.case], self.responses, None, "baseline")
        self.responses[self.case["id"]]["task_sha256"] = "stale"
        with self.assertRaises(ValueError):
            evaluation.score([self.case], self.responses, None, "skill")

    def test_incomplete_or_duplicate_reviews_and_unsupported_passes_are_rejected(self):
        for mutate in (lambda r: r["checks"].pop(),
                       lambda r: r["checks"].append(r["checks"][0]),
                       lambda r: r["checks"][0].update(evidence=""),
                       lambda r: r["checks"][0].update(status="probably")):
            review = copy.deepcopy(self.review)
            mutate(review)
            with self.assertRaises(ValueError):
                self.score(review)

    def test_exports_are_paired_and_hide_answers_and_criteria(self):
        for case in evaluation.load_cases():
            baseline = next(evaluation.prompts([case], "baseline"))
            loaded = next(evaluation.prompts([case], "skill"))
            self.assertEqual(baseline["input"], loaded["input"])
            for field in ("negative_control", "criteria"):
                self.assertNotIn(field, loaded)
            self.assertNotIn(case["negative_control"]["text"], json.dumps(loaded))
            self.assertNotIn("retry_solution.py", json.dumps(loaded))
            self.assertNotIn("invoice-handler-fixed.mjs", json.dumps(loaded))

    def test_nested_references_are_exported_and_bound_to_instruction_hash(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            folder = root / "skills" / self.case["skill"]
            profile = folder / "references" / "stacks" / "example.md"
            profile.parent.mkdir(parents=True)
            (folder / "SKILL.md").write_text("Fixture entrypoint", encoding="utf-8")
            profile.write_text("First profile revision", encoding="utf-8")
            with patch.object(evaluation, "ROOT", root):
                before = next(evaluation.prompts([self.case], "skill"))
                self.assertIn("Resource: references/stacks/example.md\nFirst profile revision", before["instructions"])
                profile.write_text("Changed profile revision", encoding="utf-8")
                after = next(evaluation.prompts([self.case], "skill"))
            self.assertNotEqual(before["instructions_sha256"], after["instructions_sha256"])
            self.assertEqual(before["task_sha256"], after["task_sha256"])

    def test_complete_case_sets_and_duplicate_jsonl(self):
        with self.assertRaises(ValueError):
            evaluation.score([self.case], {}, None, "skill")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "responses.jsonl"
            row = json.dumps(self.responses[self.case["id"]])
            path.write_text(row + "\n" + row + "\n")
            with self.assertRaises(ValueError):
                evaluation.read_rows(path)

    def test_escaping_fixture_paths_are_rejected(self):
        with self.assertRaises(ValueError):
            evaluation.read_fixture("../../README.md")

    def test_fixture_demonstrates_regression_and_curated_fix(self):
        result = evaluation.check_retry_fixture()
        self.assertEqual(result["source_contract_failures"], 2)
        self.assertEqual(result["curated_solution_contract_tests_passed"], 4)

    def test_invoice_fixture_distinguishes_cross_owner_and_cross_tenant_access(self):
        result = evaluation.check_invoice_fixture()
        self.assertEqual(result["invoice_source_contract_failures"], 2)
        self.assertEqual(result["invoice_curated_fix_contract_tests_passed"], 5)


if __name__ == "__main__":
    unittest.main()
