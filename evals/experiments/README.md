# Experiment records

Keep the evidence used to refine skills here, outside `skills/`. Installed skills and skill-only release archives do not include experiment records. The repository retains the protocols, public test materials, outputs, reviews, and conclusions; the [history](../history.md) makes results discoverable by skill version.

## Current experiment

| Experiment | Status | Evidence |
| --- | --- | --- |
| [2026-12-09 skill authoring](2026-12-09-skill-authoring/plan.md) | Planned in three phases: 36 authoring trials, 48 consumer trials and 26 review/calibration contexts at full scope; nine offline packet templates prepared; no inference executed | [Candidate](2026-12-09-skill-authoring/candidate.md), [frozen inputs](2026-12-09-skill-authoring/manifest.json), [upstream provenance](2026-12-09-skill-authoring/upstream.json) |
| [2026-12-08 contract-first](2026-12-08-contract-first/report.md) | Completed: 36 case responses in six batches, old/new/Ponytail, Luna/Terra, two blind Sol judges; retain oracle gap and format failure | [Results](2026-12-08-contract-first/results.json), [usage](2026-12-08-contract-first/usage.json), [replay](2026-12-08-contract-first/replay.py) |
| [2026-12-09 editorial clarity](2026-12-09-editorial-clarity/report.md) | Completed: 32 old/new Luna/Terra revisions, two blind Sol judges; 1 gain, 14 ties, 1 inconclusive; actor failure retained | [Results](2026-12-09-editorial-clarity/results.json), [usage](2026-12-09-editorial-clarity/usage.json), [replay](2026-12-09-editorial-clarity/replay.py) |
| [2026-12-06 transfer and artifacts](2026-12-06-transfer-and-artifacts/report.md) | Completed: 22 attempts, repeated guardrails, Spanish uncertainty, four executed repository artifacts, explicit native delivery | [Results](2026-12-06-transfer-and-artifacts/results.json), [usage](2026-12-06-transfer-and-artifacts/usage.json), [replay](2026-12-06-transfer-and-artifacts/replay.py) |
| [2026-12-06 targeted refinements](2026-12-06-targeted-refinements/report.md) | Completed with recovery deviation: 24 attempts, 12 old/new pairs, four reviewer contexts including one schema failure | [Results](2026-12-06-targeted-refinements/results.json), [usage](2026-12-06-targeted-refinements/usage.json), [amendment](2026-12-06-targeted-refinements/review-recovery.md) |
| [2026-12-05 coverage and artifacts](2026-12-05-coverage-and-artifacts/report.md) | Completed: 60 attempts, 13 skills, six blind reviewers, six executed modules | [Results](2026-12-05-coverage-and-artifacts/results.json), [native discovery](2026-12-05-coverage-and-artifacts/native-discovery/results.json), [usage](2026-12-05-coverage-and-artifacts/usage.json) |
| [2026-12-05 repeated boundary cases](2026-12-05-repeated-boundaries/report.md) | Completed: 48 attempts, three Sol 6.1 reviewers, material loading limitation | [Results](2026-12-05-repeated-boundaries/results.json), [loading audit](2026-12-05-repeated-boundaries/loading-audit.json), [usage](2026-12-05-repeated-boundaries/usage.json) |
| [2026-12-05 Luna/Terra response pilot](2026-12-05-luna-terra-pilot/report.md) | Completed: 40 executor turns, 39 substantive responses, two Sol 6.1 reviewers | [Results](2026-12-05-luna-terra-pilot/results.json), [usage](2026-12-05-luna-terra-pilot/usage.json) |
| [2026-12-05 adversarial review](2026-12-05-adversarial-review/plan.md) | Planned; no model executions or behavioral scores | [Frozen inventory and plan metadata](2026-12-05-adversarial-review/manifest.json) |

The existing [writing](../README.md) and [collection](../engineering/README.md) harnesses remain the evaluation tools. This directory adds a publication and retention convention, not a model runner, agent framework, or automatic certification service.

## Record layout

Use a unique dated directory for each experiment. Create trial files only when there is actual evidence to save:

```text
evals/experiments/<date>-<experiment>/
  plan.md
  manifest.json
  cases.json
  rubric.json
  trials/<trial-id>/
    run.json
    prompt.json
    response.txt
    trace.jsonl
    artifacts/
    checks.json
    review.json
  results.json
  report.md
```

The names describe the records to retain, not a replacement for existing harness formats. Preserve original harness exports, response/review JSONL, and reports under the experiment and reference them from `results.json`; do not transcribe them into a second scoring system. A runtime may emit a different trace format: retain that format and record its filename. Unavailable data stays explicitly unavailable. Empty directories, fabricated traces, and zero-filled placeholder scores are unnecessary.

## Provenance and lifecycle

An experiment progresses from `planned` to `running` to `completed` or `stopped`. Completion describes execution of the declared protocol, not a passing skill. Record partial execution and the stopping reason. The manifest identifies the source commit, collection version, evaluated skills and independent versions, complete skill-file hashes, protocol, dataset/rubric hashes, execution conditions, and resource limits. In a plan, unresolved fields can be null; populate them before running the affected condition.

Each trial records its experiment/case/condition/repetition IDs, timestamps, exact model and runtime versions, settings, available tools, instruction-loading method, permitted effects, and resource limits. Record the actual loaded files when observable. Preserve the submitted prompt, source inputs, response, resulting files or patch, available tool events, checks, review evidence, and measured usage. A supplied identity or hash is provenance metadata, not proof that a model ran or a reviewer was independent.

Use new IDs and files for retries, corrections, or another skill revision. Never replace a failed attempt with a successful retry. If evidence is later invalidated, retain it with the reason and a reference to its replacement. Link each refinement to the finding, reproduction, changed commit and skill version, rerun, and remaining limitations. A documentation-only record update does not change a skill's version.

The current inventory hashes every distributable skill file, excluding Python bytecode and cache directories, as the packager does. Its `bundle_sha256` is SHA-256 of the UTF-8 JSON encoding of the path-to-file-hash map with sorted keys and separators `(',', ':')`. Paths are relative to the skill folder. Record the source commit as well: hashes detect content changes but do not authenticate authorship. Do not silently use two different bundles as the same released skill version.

## Scoring and history

Record a result per skill version, bundle, dataset/rubric, model/runtime configuration, loading condition, and language or task slice. The scored population is all declared attempts; account separately for completed, failed, unreviewed, inconclusive, and infrastructure-invalid attempts. Record exclusions and reasons. A timed-out task is not silently discarded. Never report only the best attempt.

| Dimension | Evidence to publish |
| --- | --- |
| Contract | Pass/fail/uncertain counts for meaning, technical and logical correctness, scope, authority, and trust boundaries, as applicable. A material violation rejects the candidate. |
| Task quality | Case-specific outcomes and grounded review; compare quality only after mandatory gates. Preserve ties, reviewer identity, evidence, and disagreements. |
| Activation | Expected and observed loading, false activations, missed activations, and a confusion table with all competing skills available. Static overlap is diagnostic, not empirical activation evidence. |
| Efficiency | Measured input/output tokens, duration, tool calls, errors, and cost when available. Missing usage is null, not zero. Efficiency cannot compensate for a contract failure. |
| Comparative value | Paired baseline/skill outcomes, raw counts and denominators, differences, and limitations. Separate workflow-preference adherence from improvements in task capability. |

Use fractions such as `8/10` with any percentage. Report uncertainty and small sample limits; an observed `10/10` is not a guarantee of reliability. A blind comparison can produce a tie or remain inconclusive. A model judge's verdict requires calibration and evidence; it does not replace executable verification or human adjudication.

Update [history.md](../history.md) after each reviewed experiment. Keep separate rows when the model, runtime, task population, rubric, tool permissions, or loading method changes. Claim a version improvement only through a matched comparison on common cases under the same conditions. Re-evaluate the earlier version when necessary. New tests start a new comparison series; do not make an easier dataset look like a better skill. A composite score or badge must not hide contract failures, unreviewed outputs, or missing evidence. There is currently no universal skill-quality score.

## Publication

Stage transient work under ignored `evals/runs/`. Before committing an experiment, promote the complete public evidence into its dated directory, check it for secrets and private material, and verify paths and checksums. Use original synthetic fixtures or authorized public inputs. Save visible actions and runtime-provided events; do not invent unavailable internal reasoning. Mark redactions and their effect on reproducibility. Never publish credentials, private corporate data, or confidential repository content.

Keep prompts, fixtures, raw responses, relevant traces, patches, checks, reviews, and summaries in this repository. CI artifacts may provide a convenient copy but are not the durable evidence store. Do not rely on an expiring Actions download link. Keep hidden verification material outside the evaluated agent's filesystem during execution, then publish it with the completed experiment when appropriate. Once a test has been exposed during development or publication, it is a regression case rather than fresh held-out evidence for later refinement.

The broader adversarial protocol remains planned. The response pilot and second repeated-case series have completed under their own declared limits and limitations. New experiments require their own fixed execution conditions and consumption limits; retaining records neither installs an execution service nor publishes a release.

## Autonomous repository follow-up

The [2026-12-07 worker batch](2026-12-07-autonomous-worker/report.md) retains actual agent edits, added tests and nine agent-invoked public checks, followed by separate parent acceptance. All eight final artifacts pass. Both reviewers decline scoring after reported effective-input truncation; generation completes and review stops. Raw full payloads do not establish full ingestion. Keep null scores and the failed delivery records visible, and fix reviewer chunking before another batch.

The [separate worker review recovery](2026-12-07-worker-review-recovery/report.md) now records bounded chunk delivery, explicit effective-view confirmations, 4/4 calibration and 4/4 reviewer agreement. It yields one small proportionality gain and three ties on the same artifacts; the original stopped records remain untouched.
