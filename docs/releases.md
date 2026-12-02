# Releases

The prepared repository and skill version is `0.1.1`; `0.1.0` is the latest
published release. Preparing a version does not publish or merge it. Repository tags identify a
whole collection snapshot; skill metadata identifies that skill's version.
For this single-skill release they match. Revisit version policy when a second
skill needs an independent lifecycle, rather than adding that infrastructure now.

Before a release, update VERSION, skill metadata, CHANGELOG, the README install
pin at publication, and the evaluation result note. Until publication, clearly
distinguish the prepared version from the stable installation command. Run:

```sh
.venv/bin/python scripts/validate.py
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python evals/evaluate.py self-test
.venv/bin/python scripts/package.py
```

The packager writes `dist/skills-v0.1.1.tar.gz` and `dist/SHA256SUMS`. The archive
contains `skills/<name>/` with LICENSE and all skill resources, excludes Python
bytecode, rejects symlinks, and fixes archive timestamps and permissions. The same
inputs produce the same archive with the same Python/zlib implementation. GitHub
also supplies source archives containing research, tests, and evaluations.

Check discovery and installation in a temporary project using the pinned Skills
CLI. Compare installed files with the source, including license and references.
Telemetry-disabled tests do not establish marketplace indexing or audit status.

Merge the checked commit through the repository's controls. Verify the GitHub
full name `juangcarmona/skills`, numeric repository ID `1480468681`, remote URL,
and release target immediately before remote writes. Create immutable tag
`v0.1.1` on the verified commit, then publish a GitHub Release with the changelog
and the two generated assets. Do not silently move a published tag.

After publication, verify the release target and asset checksums, then test:

```sh
npx skills@1.10.0 add juangcarmona/skills@v0.1.1 --list
```

Report GitHub publication, tested CLI installation, Skills.sh listing, and external
security-audit results as separate facts. Skills.sh's automatic indexing depends
on installation telemetry; no listing or security endorsement follows from a tag.
