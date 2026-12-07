# Releases

The prepared collection version is `0.2.0`; `0.1.0` is the latest published release as checked on 2026-12-05. The 0.1.1 writing refinement is merged and included in this collection, with no standalone published 0.1.1 release. Preparing a version does not publish or merge it. Repository tags identify a whole collection snapshot; each skill's metadata identifies its independent version. The installation-metadata refinement moves design-architecture and write-for-llms to 0.1.2 and the eight other skills present at that refinement to 0.1.1. The later security pair and five supervised delivery skills start at 0.1.0. The later issue #4 refinement advances plan-quality and the security pair to 0.1.1, with exact old/new bundle comparisons recorded in the [evaluation history](../evals/history.md). The subsequent exception-ownership correction advances propose-code-security-guardrails to 0.1.2; its behavioral evidence remains unmeasured. That metadata refinement preserved recipe bodies while changing distributed frontmatter and bundle hashes. Prior experiment scores stay attached to their older versions and are not inherited.

Before a release, update VERSION, changed skills' metadata, CHANGELOG, the README install pin at publication, and the evaluation result note. Until publication, clearly distinguish the prepared version from the stable installation command. Run:

```sh
.venv/bin/python scripts/validate.py
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python evals/evaluate.py self-test
.venv/bin/python evals/engineering.py self-test
.venv/bin/python scripts/package.py
```

Update the [evaluation history](../evals/history.md) for changed skill versions and link any completed [experiment records](../evals/experiments/README.md). Retain prior scores and their exact bundles, cases/rubrics, models/runtimes, and loading conditions. If a changed version has no behavioral trial, mark it unmeasured rather than inherit the previous version's score. Static checks do not become behavioral evidence at release time.

The packager writes `dist/skills-v0.2.0.tar.gz` and `dist/SHA256SUMS`. The archive contains `skills/<name>/` with LICENSE and all skill resources, excludes Python bytecode, rejects symlinks, and fixes archive timestamps and permissions. The same inputs produce the same archive with the same Python/zlib implementation. GitHub also supplies source archives containing research, tests, and evaluations.

Check discovery and installation in a temporary project using the pinned Skills CLI. Install every skill in the collection with `--skill '*' --agent codex --copy --yes` and compare every installed folder with the source, including license and references. Also check that an individual skill installs with its own complete resources. Telemetry-disabled tests do not establish marketplace indexing or audit status.

Merge the checked commit through the repository's controls. Verify the GitHub full name `juangcarmona/skills`, numeric repository ID `1480468681`, remote URL, and release target immediately before remote writes. Create immutable tag `v0.2.0` on the verified commit, then publish a GitHub Release with the changelog and the two generated assets. Do not silently move a published tag.

After publication, verify the release target and asset checksums, then test:

```sh
npx skills@1.10.0 add juangcarmona/skills@v0.2.0 --list
```

Report GitHub publication, tested CLI installation, Skills.sh listing, and external security-audit results as separate facts. Skills.sh's automatic indexing depends on installation telemetry; no listing or security endorsement follows from a tag.

## Autonomous worker evidence

The [2026-12-07 batch](../evals/experiments/2026-12-07-autonomous-worker/report.md) completes eight autonomous fixture implementations with passing independent acceptance. Its blind reviews stop at input delivery; no quality score is available. The separate guardrail 0.1.2 patch is behaviorally unmeasured. Neither this evidence nor the merged earlier PRs publishes collection 0.2.0 or changes its prepared status.
