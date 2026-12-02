"""Regression tests for observable tooling behavior and distribution integrity."""

import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


def load(name, relative):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


checker = load("checker", "skills/write-for-llms/scripts/check_text.py")
evaluation = load("evaluation", "evals/evaluate.py")
packaging = load("packaging_script", "scripts/package.py")
validation = load("validation", "scripts/validate.py")


class TextCheckTests(unittest.TestCase):
    def test_detects_quantity_and_command_loss(self):
        findings = checker.check("Run `tool --dry-run` within 30 seconds.", "Run `tool` within 3 seconds.")
        self.assertEqual({row["rule"] for row in findings}, {"changed-numbers", "changed-code-literals"})

    def test_counts_repeated_quantities(self):
        findings = checker.check("Wait 5 seconds. Retry after 5 seconds.", "Wait 5 seconds.")
        self.assertEqual(findings[0]["removed"], ["5"])

    def test_reordering_exact_tokens_does_not_flag_loss(self):
        self.assertEqual(checker.check("Set `x=1` then `y=2`.", "Set `y=2` then `x=1`."), [])
        # Order changed despite passing token checks: semantic review is necessary.

    def test_no_incorrect_quality_verdict(self):
        self.assertEqual(checker.check("The worker must stop.", "The worker must not stop."), [])

    def test_reports_review_cues_and_unicode(self):
        rows = checker.check("La aplicación checks " + "the queue " * 20 + "quickly.")
        self.assertIn("long-sentence", {row["rule"] for row in rows})
        self.assertIn("vague-language", {row["rule"] for row in rows})

    def test_cli_errors_and_advisory_exit(self):
        script = ROOT / "skills/write-for-llms/scripts/check_text.py"
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "source.txt"
            source.write_text("Retry soon.", encoding="utf-8")
            result = subprocess.run([sys.executable, str(script), str(source), "--json"], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0)
            self.assertTrue(json.loads(result.stdout)["advisory_only"])
            result = subprocess.run([sys.executable, str(script), str(source), "--fail-on-findings"], capture_output=True)
            self.assertEqual(result.returncode, 1)
            result = subprocess.run([sys.executable, str(script), str(source), "--max-words", "0"], capture_output=True)
            self.assertEqual(result.returncode, 2)
            source.write_bytes(b"\xff")
            result = subprocess.run([sys.executable, str(script), str(source)], capture_output=True)
            self.assertEqual(result.returncode, 2)


class EvaluationTests(unittest.TestCase):
    def setUp(self):
        self.cases = evaluation.load_cases()

    def test_corpus_and_defect_controls(self):
        report = evaluation.self_test(self.cases)
        self.assertEqual(report["errors"], [])
        self.assertGreater(report["detected_controls"], 0)
        self.assertGreater(report["controls_requiring_semantic_review"], 0)
        self.assertEqual(report["model_runs"], 0)

    def test_prompt_export_does_not_leak_answers(self):
        cases = [{"id": "synthetic", "source": "Source data", "task": "Review", "example": "SECRET ANSWER"}]
        baseline = list(evaluation.prompts(cases, "baseline"))[0]
        skill = list(evaluation.prompts(cases, "skill"))[0]
        self.assertNotIn("SECRET ANSWER", json.dumps(skill))
        self.assertEqual(baseline["input"], skill["input"])
        self.assertGreater(len(skill["instructions"]), len(baseline["instructions"]))
        self.assertIn("Resource: references/", skill["instructions"])

    def test_response_set_validation(self):
        rows = [{"id": case["id"], "text": case["example"]} for case in self.cases]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "responses.jsonl"
            def write(data):
                path.write_text("\n".join(json.dumps(row) for row in data), encoding="utf-8")
            write(rows)
            self.assertEqual(len(evaluation.load_responses(path, self.cases)), len(rows))
            for invalid in [rows[:-1], rows + [rows[0]], rows + [{"id": "extra", "text": "extra"}],
                            rows[:-1] + [{"id": rows[-1]["id"], "text": " "}],
                            [[], *rows[1:]], rows[:-1] + [{"id": [], "text": "bad"}]]:
                write(invalid)
                with self.assertRaises(ValueError):
                    evaluation.load_responses(path, self.cases)

    def test_successful_mechanics_remains_unreviewed(self):
        metadata = {"generator": "test", "model": "none", "revision": "fixture", "condition": "curated-fixture",
                    "generated_at": "2026-12-02", "settings": {}}
        report = evaluation.score(self.cases, {c["id"]: c["example"] for c in self.cases}, metadata)
        self.assertEqual(report["mechanical_pass_count"], len(self.cases))
        self.assertEqual(report["semantic_status"], "unreviewed")
        self.assertEqual(report["quality_claim"], "none")
        with self.assertRaises(ValueError):
            evaluation.score(self.cases, {}, {})

    def test_changed_literal_causes_failed_score(self):
        case = next(case for case in self.cases if case["id"] == "literals")
        self.assertTrue(evaluation.failures(case, case["example"].replace("--dry-run", "--force")))

    def test_bad_corpus_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.json"
            for data in [[], {}, [self.cases[0], self.cases[0]], [{"id": "incomplete"}]]:
                path.write_text(json.dumps(data), encoding="utf-8")
                with self.assertRaises(ValueError):
                    evaluation.load_cases(path)


class ReleaseTests(unittest.TestCase):
    def clone_fixture(self, directory):
        root = Path(directory) / "repository"
        root.mkdir()
        shutil.copy(ROOT / "VERSION", root)
        shutil.copy(ROOT / "LICENSE", root)
        shutil.copytree(ROOT / "skills", root / "skills", ignore=shutil.ignore_patterns("__pycache__"))
        return root

    def test_archive_reproducibility_and_exact_resources(self):
        with tempfile.TemporaryDirectory() as directory:
            root = self.clone_fixture(directory)
            first = packaging.build(root, Path(directory) / "first")
            second = packaging.build(root, Path(directory) / "second")
            self.assertEqual(first.read_bytes(), second.read_bytes())
            with tarfile.open(first) as archive:
                names = archive.getnames()
                self.assertIn("skills/write-for-llms/LICENSE", names)
                self.assertIn("skills/write-for-llms/references/preservation.md", names)
                for member in archive.getmembers():
                    self.assertTrue(member.isfile())
                    self.assertEqual(archive.extractfile(member).read(), (root / member.name).read_bytes())
                    self.assertEqual(member.mtime, 0)
                    self.assertEqual(member.mode, 0o644)

    def test_packaging_rejects_symlink(self):
        with tempfile.TemporaryDirectory() as directory:
            root = self.clone_fixture(directory)
            (root / "skills/write-for-llms/link").symlink_to(ROOT / "LICENSE")
            with self.assertRaises(ValueError):
                packaging.build(root, Path(directory) / "dist")

    def test_format_and_link_validation(self):
        with tempfile.TemporaryDirectory() as directory:
            root = self.clone_fixture(directory)
            self.assertEqual(validation.validate_repository(root), [])
            skill = root / "skills/write-for-llms/SKILL.md"
            skill.write_text(skill.read_text().replace('version: "0.1.0"', 'version: "9.0.0"') +
                             "\n[missing](references/missing.md)\n[escape](../../../outside.md)\n", encoding="utf-8")
            errors = validation.validate_repository(root)
            self.assertTrue(any("metadata.version" in error for error in errors))
            self.assertEqual(sum("missing or escaping" in error for error in errors), 2)

    def test_official_validator_rejects_invalid_name(self):
        with tempfile.TemporaryDirectory() as directory:
            root = self.clone_fixture(directory)
            skill = root / "skills/write-for-llms/SKILL.md"
            skill.write_text(skill.read_text().replace("name: write-for-llms", "name: Wrong--Name"), encoding="utf-8")
            self.assertTrue(validation.validate_repository(root))


if __name__ == "__main__":
    unittest.main()
