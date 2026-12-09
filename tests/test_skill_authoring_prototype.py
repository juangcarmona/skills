"""Exporter/provenance checks; synthetic baselines are not model comparisons."""

import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

from skills_ref import validate


ROOT = Path(__file__).resolve().parents[1]
PROTOCOL = ROOT / "evals/experiments/2026-12-09-skill-authoring"
spec = importlib.util.spec_from_file_location("skill_authoring", PROTOCOL / "prepare.py")
authoring = importlib.util.module_from_spec(spec)
spec.loader.exec_module(authoring)


class AuthoringPrototypeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.here = self.root / "evals/experiments/test"
        shutil.copytree(PROTOCOL, self.here)
        shutil.copyfile(ROOT / "evals/engineering.py", self.root / "evals/engineering.py")
        shutil.copyfile(ROOT / "LICENSE", self.root / "LICENSE")
        shutil.copytree(ROOT / "skills/write-for-llms", self.root / "skills/write-for-llms",
                        ignore=shutil.ignore_patterns("__pycache__"))
        self.upstream = self.root / "upstream"
        (self.upstream / "references").mkdir(parents=True)
        (self.upstream / "SKILL.md").write_text(
            "---\nname: skill-creator\ndescription: Synthetic exporter fixture.\n---\nFixture baseline.\n")
        (self.upstream / "references/schema.md").write_text("Fixture resource.\n")
        self.write_fixtures()
        for field, value in (("ROOT", self.root), ("HERE", self.here)):
            p = patch.object(authoring, field, value)
            p.start()
            self.addCleanup(p.stop)
        self.output = self.root / "prepared"

    def write_fixtures(self):
        local = [self.here / "candidate.md", self.here / "cases.json", self.root / "LICENSE",
                 *list((self.root / "skills/write-for-llms").rglob("*"))]
        files = {p.relative_to(self.root).as_posix(): authoring.digest(p) for p in local if p.is_file()}
        (self.here / "manifest.json").write_text(json.dumps({"local_files": files}))
        files = {p.relative_to(self.upstream).as_posix(): authoring.digest(p)
                 for p in self.upstream.rglob("*") if p.is_file()}
        (self.here / "upstream.json").write_text(json.dumps({"files": files}))

    def test_paired_export_keeps_tasks_exact_and_hides_review_material(self):
        result = authoring.prepare(self.upstream, self.output)
        self.assertEqual((result["packets"], result["model_calls"], result["quality_claim"]), (9, 0, "none"))
        candidate = self.output / "bundles/prototype/skills/write-skills"
        self.assertEqual(validate(candidate), [])
        self.assertEqual((candidate / "LICENSE").read_bytes(), (self.root / "LICENSE").read_bytes())
        arms = {name: [json.loads(line) for line in (self.output / f"{name}.jsonl").read_text().splitlines()]
                for name in authoring.CONDITIONS}
        for triples in zip(*arms.values()):
            self.assertEqual(len({r["task_sha256"] for r in triples}), 1)
            self.assertEqual(len({r["instructions_sha256"] for r in triples}), 3)
            for row in triples:
                self.assertNotIn("negative_control", row)
                self.assertNotIn("criteria", row)
        for condition in authoring.CONDITIONS:
            engine, cases = authoring.harness(self.output, condition)
            responses = {r["id"]: {**r, "text": "Synthetic unreviewed output"} for r in arms[condition]}
            result = engine.score(cases, responses, None, "skill")
            self.assertTrue(all(r["decision"] == "unreviewed" for r in result["decisions"]))

    def test_changed_frozen_source_and_missing_baseline_are_rejected(self):
        p = self.here / "candidate.md"
        original = p.read_bytes()
        p.write_bytes(original + b"Changed")
        with self.assertRaisesRegex(ValueError, "changed frozen"):
            authoring.prepare(self.upstream, self.output)
        p.write_bytes(original)
        (self.upstream / "SKILL.md").unlink()
        with self.assertRaisesRegex(ValueError, "Missing"):
            authoring.prepare(self.upstream, self.output)

    def test_existing_packets_are_not_overwritten(self):
        authoring.prepare(self.upstream, self.output)
        p = self.output / "prototype.jsonl"
        original = p.read_bytes()
        with self.assertRaises(FileExistsError):
            authoring.prepare(self.upstream, self.output)
        self.assertEqual(p.read_bytes(), original)

    def test_source_paths_cannot_escape_or_use_leaf_symlinks(self):
        with self.assertRaises(ValueError):
            authoring.confined(self.root, "../outside")
        (self.root / "link").symlink_to(self.root / "LICENSE")
        with self.assertRaises(ValueError):
            authoring.confined(self.root, "link")

    def test_composed_resources_cannot_silently_replace_a_baseline_resource(self):
        path = self.upstream / "scripts/check_text.py"
        path.parent.mkdir()
        path.write_text("# Different synthetic baseline helper\n")
        self.write_fixtures()
        with self.assertRaisesRegex(ValueError, "resource collision"):
            authoring.prepare(self.upstream, self.output)
