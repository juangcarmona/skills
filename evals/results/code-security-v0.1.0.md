# Code security skills 0.1.0: validation scope

Recorded on 2026-12-05 for `review-code-security` 0.1.0 and `propose-code-security-guardrails` 0.1.0, added to prepared collection 0.2.0. The implementation is based on collection commit `79526fd`, in a separate worktree. Earlier model experiments and skill versions retain their original scope. These checks do not publish a release or install enforcement in another repository.

## Observed fixture checks

The Python regression suite passed 47 tests, including nested-reference prompt export and hashing, answer concealment, and invoice calibration. The writing self-test retained 42 cases and 58 negative controls. The collection self-test passed with 46 tasks across eleven evaluated skills, including six security-review tasks and six control-proposal tasks. Calibration labels were structurally validated; recognition of their semantic defects still requires review.

The invoice fixture uses Node.js 22.22.1 and synthetic data. Its vulnerable handler fails exactly the cross-owner and cross-tenant access tests. The curated fix passes all five tests, preserving owner access, rejecting missing identity, and returning absence for an unknown identifier. This verifies a regression signal and a reference fix. It does not establish that a model finds the defect or writes the fix. Child processes receive an empty environment; fixture code makes no network calls, but the test runner does not provide an operating-system sandbox.

The paired exporter includes nested stack and mechanism references and binds them to instruction hashes. Changing a nested profile changes that hash without changing the paired task. It deliberately bundles all references, so this check does not qualify native discovery, activation, or progressive loading.

## Distribution checks

Local Skills CLI 1.10.0 copied each new skill independently into a disposable Codex project with telemetry disabled. The review skill's five files and the proposal skill's six files matched their sources byte for byte, including nested references and LICENSE. This demonstrates copied resources, not agent loading or successful security analysis.

Both entrypoints remain below 500 body words: 430 for review and 419 for proposals, counted by whitespace. Official skills-ref repository validation, skill-creator validation for both new folders, Markdownlint, and skill-only packaging passed. Bundled licenses match the root license. Package inspection confirmed all eleven new skill resources are present and evaluation fixtures are excluded. The resulting collection archive has SHA256 `3cd41c10e8439206c1a9db2d7a4e1ab28e8e16965b0367edde6ad603b9ece7be`. The regression suite also checks reproducible archive construction. Retained historical validation notes describe earlier snapshots separately.

## Reproduce

Use the development dependencies from README, Python 3.11+ and Node.js 22. The observed Python run used 3.14.4.

```sh
npx --yes markdownlint-cli2@0.24.2
.venv/bin/python scripts/validate.py
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python evals/evaluate.py self-test
.venv/bin/python evals/engineering.py self-test
.venv/bin/python scripts/package.py
```

For standalone installation verification, run from a disposable project with the absolute source checkout path:

```sh
DISABLE_TELEMETRY=1 npx --yes skills@1.10.0 add /absolute/path/to/skills --skill review-code-security --agent codex --copy --yes
```

Repeat in a fresh disposable project for `propose-code-security-guardrails` and compare installed resources with the source folder. The source branch is not a published release.

## Unmeasured behavior

No additional model sessions, paid providers, independent graders, or native agent trials were run. Detection precision/recall, model compliance, review-to-proposal transfer, real .NET analyzer execution, dependency-service behavior, remote CI results, and protected integration/deployment remain unmeasured. The invoice fixture exercises a handler with injected identity and an in-memory store; HTTP routing, token validation, middleware wiring, and a real database need separate evidence.

## Rebase and collection alignment

Rebased onto fetched `origin/main` at `f1b81cdadbe862bdae6d291d9fc10e522fbcbe7a` on 2026-12-05. The changelog conflict was resolved by retaining both the upstream evaluation entry and the security addition. Upstream repeated-trial evidence remains separate from these skills' unmeasured model behavior.

All twelve skills use the same frontmatter and metadata fields, with string-valued metadata. Both security skills retain independent version 0.1.0, the security category, recommended project scope, user/project support, repository context, and agnostic portability. Their names, descriptions, conditional reference routing, authorization boundaries, MIT licenses, independent packaging, and evidence distinctions match the collection conventions. The ten upstream skill folders are unchanged relative to main; neither new skill's distributed content needed alteration.

After the rebase, all 51 Python regression tests, both corpus self-tests, official repository validation, Markdownlint, and packaging passed. The added upstream evidence tests account for the increase from the original 47 tests. The skill-only archive retains the SHA256 recorded above. These checks do not add native-loading, model-quality, or remote-enforcement evidence.
