#!/usr/bin/env python3
"""Build a reproducible skill-only release archive and SHA256SUMS, offline."""

import argparse
import gzip
import hashlib
import io
from pathlib import Path
import re
import tarfile


ROOT = Path(__file__).resolve().parents[1]


def build(root, destination):
    version = (root / "VERSION").read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError("VERSION must be a semantic release version")
    paths = []
    for path in sorted((root / "skills").rglob("*")):
        if path.is_symlink():
            raise ValueError(f"Refusing symbolic link in distribution: {path}")
        if "__pycache__" in path.parts or path.suffix in {".pyc", ".pyo"}:
            continue
        if path.is_file():
            paths.append(path)
    if not paths or not any(path.name == "SKILL.md" for path in paths):
        raise ValueError("No distributable skills found")
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w", format=tarfile.PAX_FORMAT) as archive:
        for path in paths:
            data = path.read_bytes()
            info = tarfile.TarInfo(path.relative_to(root).as_posix())
            info.size = len(data)
            info.mode = 0o644
            info.mtime = 0
            archive.addfile(info, io.BytesIO(data))
    destination.mkdir(parents=True, exist_ok=True)
    output = destination / f"skills-v{version}.tar.gz"
    with output.open("wb") as raw:
        with gzip.GzipFile(filename="", fileobj=raw, mode="wb", mtime=0) as compressed:
            compressed.write(buffer.getvalue())
    checksum = hashlib.sha256(output.read_bytes()).hexdigest()
    (destination / "SHA256SUMS").write_text(f"{checksum}  {output.name}\n", encoding="utf-8")
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    try:
        print(build(ROOT, args.output))
    except (OSError, ValueError) as error:
        parser.exit(2, f"Packaging error: {error}\n")


if __name__ == "__main__":
    main()
