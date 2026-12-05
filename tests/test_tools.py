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

    def test_procedural_and_descriptive_targets(self):
        text = " ".join(["word"] * 21) + "."
        self.assertTrue(checker.check(text, text_type="procedural"))
        self.assertEqual(checker.check(text, text_type="descriptive"), [])
        self.assertEqual(checker.check(text, max_words=22, text_type="procedural"), [])
        self.assertTrue(checker.check(" ".join(["word"] * 26) + "."))

    def test_wrapped_sentences_and_paragraphs(self):
        wrapped = " ".join(["word"] * 11) + "\n" + " ".join(["word"] * 10) + "."
        self.assertEqual(checker.text_metrics(wrapped)["max_sentence_words"], 21)
        self.assertTrue(checker.check(wrapped, text_type="procedural"))
        paragraph = "The worker starts. " * 7
        self.assertIn("long-paragraph", {f["rule"] for f in checker.check(paragraph)})
        split = "The worker starts. " * 4 + "\n\n" + "The worker starts. " * 3
        self.assertEqual(checker.text_metrics(split)["max_paragraph_sentences"], 4)
        self.assertEqual(checker.check(split), [])
        steps = "\n".join(f"{i}. Start the worker." for i in range(1, 8))
        self.assertEqual(checker.check(steps), [])

    def test_language_specific_cues_and_protected_literals(self):
        self.assertIn("complex-expression", {f["rule"] for f in checker.check("Utilize the file.")})
        self.assertEqual(checker.check("El término inglés es utilize.", language="es"), [])
        self.assertEqual(checker.check("Use `commence` as the identifier."), [])
        code = "```python\nutilize = 'soon'\n```\n\nRead the result."
        self.assertEqual(checker.check(code), [])
        self.assertEqual(checker.text_metrics(code)["words"], 3)
        self.assertEqual(checker.check(" ".join(["word"] * 26), language="other"), [])


class EvaluationTests(unittest.TestCase):
    def setUp(self):
        self.cases = evaluation.load_cases()

    def test_corpus_and_defect_controls(self):
        report = evaluation.self_test(self.cases)
        self.assertEqual(report["errors"], [])
        self.assertGreater(report["detected_controls"], 0)
        self.assertGreater(report["controls_requiring_semantic_review"], 0)
        self.assertEqual(report["model_runs"], 0)

    def test_prompt_export_omits_corpus_answer_fields(self):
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

    def test_unchanged_complex_and_unchanged_precise_are_distinct(self):
        complex_case = next(c for c in self.cases if c["id"] == "simple-vocabulary")
        precise = next(c for c in self.cases if c["id"] == "only-if")
        self.assertEqual(evaluation.failures(complex_case, complex_case["source"]), [])
        self.assertTrue(evaluation.writing_failures(complex_case, complex_case["source"]))
        self.assertEqual(evaluation.writing_failures(precise, precise["source"]), [])
        self.assertEqual(evaluation.writing_failures(complex_case, complex_case["example"]), [])

    def test_reparagraphing_is_an_improvement_without_losing_words(self):
        case = next(c for c in self.cases if c["id"] == "paragraphs")
        self.assertEqual(case["source"].split(), case["example"].split())
        self.assertTrue(evaluation.writing_failures(case, case["source"]))
        self.assertEqual(evaluation.writing_failures(case, case["example"]), [])

    def test_fidelity_is_a_hard_gate(self):
        self.assertEqual(evaluation.quality_decision("improve", {"fidelity": "fail", "writing": "improved"}), "reject-fidelity")
        self.assertEqual(evaluation.quality_decision("improve", {"fidelity": "pass", "writing": "acceptable"}), "reject-writing")
        self.assertEqual(evaluation.quality_decision("retain", {"fidelity": "pass", "writing": "acceptable"}), "accept")
        self.assertEqual(evaluation.quality_decision("improve", {"fidelity": "uncertain", "writing": "improved"}), "needs-review")

    def test_evidenced_review_adjudicates_lexical_false_alarms(self):
        case = next(c for c in self.cases if c["id"] == "only-if")
        response = "A successful backup is a necessary condition for restarting the worker."
        metadata = {"generator": "test", "model": "none", "revision": "fixture", "condition": "curated-fixture",
                    "generated_at": "2026-12-02", "settings": {}}
        review = {"id": case["id"], "fidelity": "pass", "writing": "acceptable", "reviewer": "test-fixture",
                  "evidence": "necessary condition", "reason": "Retains necessity without imposing a sufficient trigger."}
        report = evaluation.score([case], {case["id"]: response}, metadata, {case["id"]: review})
        self.assertEqual(report["mechanical_pass_count"], 0)
        self.assertEqual(report["accepted_count"], 1)

    def test_review_input_rejects_missing_evidence_and_duplicates(self):
        row = {"id": self.cases[0]["id"], "fidelity": "pass", "writing": "improved", "reviewer": "fixture",
               "evidence": "source and result", "reason": "test fixture"}
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "reviews.jsonl"
            path.write_text(json.dumps(row), encoding="utf-8")
            self.assertEqual(len(evaluation.load_reviews(path, self.cases[:1])), 1)
            for rows in [[row, row], [dict(row, evidence="")], [dict(row, fidelity="almost")], [], [dict(row, id="extra")]]:
                path.write_text("\n".join(json.dumps(r) for r in rows), encoding="utf-8")
                with self.assertRaises(ValueError):
                    evaluation.load_reviews(path, self.cases[:1])

    def test_spanish_preserves_english_domain_terms(self):
        spanish = [c for c in self.cases if c.get("language") == "es"]
        self.assertGreater(len(spanish), 1)
        case = next(c for c in spanish if c["id"] == "es-domain-terms")
        self.assertEqual(evaluation.failures(case, case["example"]), [])
        self.assertTrue(evaluation.failures(case, case["example"].replace("idempotency", "deduplication")))
        self.assertEqual(checker.check(case["example"], language="es", text_type="procedural"), [])

    def test_compare_input_and_instruction_example_exposure_are_explicit(self):
        case = next(c for c in self.cases if c["id"] == "compare-modality")
        exported = list(evaluation.prompts([case], "baseline"))[0]
        self.assertEqual(json.loads(exported["input"])["candidate"], case["candidate"])
        signature = next(c for c in self.cases if c["id"] == "signature-rabbitmq")
        self.assertTrue(list(evaluation.prompts([signature], "skill"))[0]["source_or_example_in_instructions"])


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
            version = validation.yaml.safe_load(skill.read_text().split("---", 2)[1])["metadata"]["version"]
            skill.write_text(skill.read_text().replace(f'version: "{version}"', 'version: "invalid"') +
                             "\n[missing](references/missing.md)\n[escape](../../../outside.md)\n", encoding="utf-8")
            errors = validation.validate_repository(root)
            self.assertTrue(any("metadata.version" in error for error in errors))
            self.assertEqual(sum("missing or escaping" in error for error in errors), 2)

    def test_collection_and_skill_versions_are_independent(self):
        with tempfile.TemporaryDirectory() as directory:
            root = self.clone_fixture(directory)
            (root / "VERSION").write_text("5.0.0\n")
            self.assertEqual(validation.validate_repository(root), [])

    def test_links_cannot_depend_on_a_sibling_skill(self):
        with tempfile.TemporaryDirectory() as directory:
            root = self.clone_fixture(directory)
            skill = root / "skills/write-for-llms/SKILL.md"
            skill.write_text(skill.read_text() + "\n[dependency](../analyze-problem/SKILL.md)\n")
            errors = validation.validate_repository(root)
            self.assertTrue(any("independently installable" in error for error in errors))

    def test_official_validator_rejects_invalid_name(self):
        with tempfile.TemporaryDirectory() as directory:
            root = self.clone_fixture(directory)
            skill = root / "skills/write-for-llms/SKILL.md"
            skill.write_text(skill.read_text().replace("name: write-for-llms", "name: Wrong--Name"), encoding="utf-8")
            self.assertTrue(validation.validate_repository(root))


if __name__ == "__main__":
    unittest.main()
