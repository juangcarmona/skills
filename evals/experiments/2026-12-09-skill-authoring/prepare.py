#!/usr/bin/env python3
"""Prepare paired authoring tasks offline; reuse the collection review harness."""

import argparse
import importlib.util
import json
from pathlib import Path
import shutil


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONDITIONS = ("anthropic", "anthropic-plus-writing", "prototype")


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(path):
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def confined(root, relative):
    original = root / relative
    path = original.resolve()
    if not path.is_relative_to(root.resolve()) or original.is_symlink():
        raise ValueError(f"Escaping source path: {relative}")
    return path


def verify(root, files):
    for relative, expected in files.items():
        path = confined(root, relative)
        if not path.is_file() or digest(path) != expected:
            raise ValueError(f"Missing or changed frozen source: {relative}")


def harness(output, condition):
    if condition not in CONDITIONS:
        raise ValueError("Unknown condition")
    spec = importlib.util.spec_from_file_location("authoring_engineering", ROOT / "evals/engineering.py")
    engine = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(engine)
    engine.ROOT = output / "bundles" / condition
    engine.CORPUS = HERE / "cases.json"
    engine.SKILLS = {"write-skills"}
    cases = engine.load_cases(engine.CORPUS)
    if condition != "prototype":
        for case in cases:
            case["skill"] = "skill-creator"
    return engine, cases


def prepare(upstream, output):
    manifest = read(HERE / "manifest.json")
    source = read(HERE / "upstream.json")
    verify(ROOT, manifest["local_files"])
    verify(upstream, source["files"])
    if output.exists():
        raise FileExistsError("Choose a new output directory; retained packets are not overwritten")
    output.mkdir(parents=True)
    for condition in CONDITIONS:
        name = "write-skills" if condition == "prototype" else "skill-creator"
        folder = output / "bundles" / condition / "skills" / name
        folder.mkdir(parents=True)
        if condition == "prototype":
            shutil.copyfile(HERE / "candidate.md", folder / "SKILL.md")
            shutil.copyfile(ROOT / "LICENSE", folder / "LICENSE")
        else:
            for relative in source["files"]:
                target = confined(folder, relative)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(confined(upstream, relative), target)
            if condition == "anthropic-plus-writing":
                writing = ROOT / "skills/write-for-llms"
                core = folder / "SKILL.md"
                core.write_text(core.read_text(encoding="utf-8") +
                                "\n\n# Additional writing guidance: write-for-llms\n\n" +
                                (writing / "SKILL.md").read_text(encoding="utf-8"), encoding="utf-8")
                prefix = "skills/write-for-llms/"
                for relative in manifest["local_files"]:
                    if not relative.startswith(prefix) or relative == prefix + "SKILL.md":
                        continue
                    path = ROOT / relative
                    target = folder / relative[len(prefix):]
                    if target.exists():
                        raise ValueError(f"Composition resource collision: {target.name}")
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(path, target)
        engine, cases = harness(output, condition)
        rows = list(engine.prompts(cases, "skill"))
        (output / f"{condition}.jsonl").write_text(
            "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")
    return {"conditions": len(CONDITIONS), "tasks_per_condition": len(cases),
            "packets": len(CONDITIONS) * len(cases), "model_calls": 0, "quality_claim": "none"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--upstream", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(prepare(args.upstream, args.output), indent=2))


if __name__ == "__main__":
    main()
