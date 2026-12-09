# Releases

Collection `0.2.0` is the release snapshot dated 2026-12-09. It contains eighteen independently installable skills, including design-interfaces 0.1.0, write-like-human and propose-code-security-guardrails 0.1.2, and the write-maintainable-code/review-pr 0.1.2 refinements. The 0.1.1 writing refinement is included, with no standalone published 0.1.1 release. Repository tags identify a whole collection snapshot; each skill's metadata identifies its independent version. See the [release verification](../evals/results/release-v0.2.0.md), [changelog](../CHANGELOG.md), and [evaluation history](../evals/history.md) for exact scope and evidence. Prior experiment scores stay attached to their older versions and bundles; they are not inherited by a release.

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

Before each release, manually review the public Skills.sh audit results for every included skill. Record the observation date, provider timestamps, findings, unavailable results, and decisions on unresolved findings; use the [2026-12-09 review](reviews/skills-sh-2026-12-09.md) as an example. Check relevant findings against the candidate's entrypoint and resources. A missing or older result does not validate the candidate, and a cached public badge does not identify the analyzed release revision. This is a review step, not an automated CI gate or a requirement to eliminate justified capability warnings.

Merge the checked commit through the repository's controls. Verify the GitHub full name `juangcarmona/skills`, numeric repository ID `1480468681`, remote URL, and release target immediately before remote writes. Create the new immutable release tag on the verified commit, then publish a GitHub Release with the changelog and the two generated assets. Do not silently move a published tag.

After publication, verify the release target and asset checksums, then test:

```sh
npx skills@1.10.0 add juangcarmona/skills@v0.2.0 --list
```

Report GitHub publication, tested CLI installation, Skills.sh listing, and external security-audit results as separate facts. Skills.sh's automatic indexing depends on installation telemetry; no listing or security endorsement follows from a tag.

## Autonomous worker evidence

The [2026-12-07 batch](../evals/experiments/2026-12-07-autonomous-worker/report.md) completes eight autonomous fixture implementations with passing independent acceptance. Its blind reviews stop at input delivery; no quality score is available. The separate guardrail 0.1.2 patch is behaviorally unmeasured. Neither this evidence nor the merged earlier PRs publishes collection 0.2.0 or changes its prepared status.
