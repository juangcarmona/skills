#!/usr/bin/env python3
"""Validate skill format using skills-ref, plus this repository's release rules."""

from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

import yaml
from skills_ref import validate


ROOT = Path(__file__).resolve().parents[1]


def installation_metadata_errors(metadata):
    """Check this collection's advisory convention, not a universal skill schema."""
    errors = []
    lists = {}
    for key, allowed in (("supported-scopes", {"user", "project"}),
                         ("context", {"text", "repository"})):
        value = metadata.get(key)
        tokens = [token.strip() for token in value.split(",")] if isinstance(value, str) else []
        if not tokens or any(token not in allowed for token in tokens) or len(tokens) != len(set(tokens)):
            errors.append(f"metadata.{key} must list distinct supported values: {', '.join(sorted(allowed))}")
        lists[key] = tokens
    recommended = metadata.get("recommended-scope")
    if not isinstance(recommended, str) or recommended not in {"user", "project"} or recommended not in lists["supported-scopes"]:
        errors.append("metadata.recommended-scope must be user or project and included in supported-scopes")
    if metadata.get("agent-portability") not in ("agnostic", "tool-specific"):
        errors.append("metadata.agent-portability must be agnostic or tool-specific")
    return errors


def validate_repository(root):
    errors = []
    version = (root / "VERSION").read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        errors.append("VERSION must be a semantic release version")
    skills = sorted((root / "skills").glob("*/SKILL.md"))
    if not skills:
        errors.append("No skills discovered")
    for path in skills:
        errors.extend(f"{path.relative_to(root)}: {error}" for error in validate(path.parent))
        text = path.read_text(encoding="utf-8")
        try:
            data = yaml.safe_load(text.split("---", 2)[1])
            skill_version = data.get("metadata", {}).get("version")
            errors.extend(f"{path}: {error}" for error in installation_metadata_errors(data.get("metadata", {})))
            if not isinstance(skill_version, str) or not re.fullmatch(r"\d+\.\d+\.\d+", skill_version):
                errors.append(f"{path}: metadata.version must be a semantic skill version")
            if data.get("license") != "MIT":
                errors.append(f"{path}: expected MIT license")
        except (IndexError, AttributeError, yaml.YAMLError) as error:
            errors.append(f"{path}: invalid frontmatter: {error}")
        if len(text.splitlines()) >= 500:
            errors.append(f"{path}: entrypoint must remain below 500 lines")
        if (path.parent / "LICENSE").read_bytes() != (root / "LICENSE").read_bytes():
            errors.append(f"{path}: bundled LICENSE differs from root")
    # Check all repository Markdown links; remote resources are deliberately not fetched.
    for path in sorted(root.rglob("*.md")):
        if any(part in {".git", ".venv", "dist", "node_modules"} for part in path.relative_to(root).parts):
            continue
        for target in re.findall(r"\]\(([^\s)]+)\)", path.read_text(encoding="utf-8")):
            parts = urlsplit(target)
            if parts.scheme or not parts.path:
                continue
            resolved = (path.parent / unquote(parts.path)).resolve()
            if not resolved.is_relative_to(root.resolve()) or not resolved.exists():
                errors.append(f"{path.relative_to(root)}: missing or escaping local link: {target}")
            # Installers can copy one skill folder without the rest of the repository.
            relative = path.relative_to(root)
            if relative.parts[0] == "skills" and len(relative.parts) > 2:
                folder = (root / "skills" / relative.parts[1]).resolve()
                if not resolved.is_relative_to(folder):
                    errors.append(f"{relative}: link escapes independently installable skill: {target}")
    return errors


def main():
    try:
        errors = validate_repository(ROOT)
    except (OSError, ValueError) as error:
        print(f"Validation error: {error}", file=sys.stderr)
        return 2
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1
    print("Official skill validation, versions, licenses, budgets, and local links passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
