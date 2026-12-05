# Skill evaluation history

This is the public index of evidence behind skill revisions. Behavioral scores belong to an exact skill version and bundle, evaluated cases/rubric, model/runtime, tool policy, and loading method. They are not a permanent property of a skill name. Preserve separate series when those conditions differ. See the [experiment recording convention](experiments/README.md).

## Behavioral evidence

The [first Luna/Terra response pilot](experiments/2026-12-05-luna-terra-pilot/report.md) completed 40 executor turns and two Sol 6.1 blind reviewer sessions. Scores below are exploratory model judgments, with one task per skill and one attempt per model/condition. They do not measure native loading, completed repository implementation, or reliable cross-model improvement. All evaluated bundles are frozen at source commit `64f22a61bedeae6e4559188fd24fc4291e9c7fac`; the collection remains `0.2.0` prepared.

| Skill | Version | Luna: baseline → skill | Terra: baseline → skill |
| --- | --- | --- | --- |
| analyze-problem | 0.1.0 | 10 → 10 | 10 → 10 |
| design-architecture | 0.1.1 | 8 → — | 10 → 10 |
| design-software | 0.1.0 | 10 → 10 | 10 → 10 |
| write-maintainable-code | 0.1.0 | 10 → 10 | 10 → 10 |
| manage-product | 0.1.0 | 8 → 10 | 10 → 10 |
| create-pr | 0.1.0 | 10 → 10 | 10 → 10 |
| review-pr | 0.1.0 | 10 → 10 | 10 → 10 |
| prepare-repo-for-ai | 0.1.0 | 10 → — | 10 → 10 |
| write-for-llms | 0.1.1 | 7 → 7 | 7 → 10 |
| write-like-human | 0.1.0 | 10 → 10 | 10 → 10 |

Each cell is baseline → skill on a 0–10 effective scale; an em dash means an uncertain mandatory gate. There were 16 tied pairs, two positive score differences, and two inconclusive pairs. The callback-direction fixture ambiguity and one missing executor artifact are retained. See [results and per-trial review links](experiments/2026-12-05-luna-terra-pilot/results.json), [frozen cases/rubric and runtime conditions](experiments/2026-12-05-luna-terra-pilot/manifest.json), and [measured usage](experiments/2026-12-05-luna-terra-pilot/usage.json). Different cases, rubrics, models or runtimes start separate comparison series.

## Repeated boundary cases

The [second series](experiments/2026-12-05-repeated-boundaries/report.md) evaluates four new skill versions at source commit `79526fd30228b202d03a6154bb8fc4b08cc2a715`: four new cases × two models × baseline/skill × three repetitions, with three Sol 6.1 reviewer sessions and 6/6 calibration. New cases and finer rubric anchors start a separate series. These scores are not changes from the first pilot.

Each cell lists three effective scores in repetition order. Zero means a failed mandatory gate; an em dash means uncertainty. Scores are exploratory model judgments. Nine of 24 skill-assigned reads were truncated without demonstrated complete-request recovery, affecting eight Luna and one Terra attempts; keep the [per-trial loading audit](experiments/2026-12-05-repeated-boundaries/loading-audit.json) attached to these scores.

| Skill | Version | Model | Baseline | Skill assigned | Skill read truncation |
| --- | --- | --- | --- | --- | --- |
| design-architecture | 0.1.2 | Luna | —, 10, 10 | 10, 8.5, 10 | 3/3 |
| design-architecture | 0.1.2 | Terra | 10, 10, 10 | 9.5, 10, 10 | 0/3 |
| prepare-repo-for-ai | 0.1.1 | Luna | 10, 8.5, — | 8.5, 10, 8.5 | 1/3 |
| prepare-repo-for-ai | 0.1.1 | Terra | 10, 10, 10 | 9, 9.5, 9.5 | 0/3 |
| manage-product | 0.1.1 | Luna | 9, 10, 9.5 | 10, 10, 9 | 1/3 |
| manage-product | 0.1.1 | Terra | 10, 10, 10 | 10, 9.5, 9.5 | 0/3 |
| write-for-llms | 0.1.2 | Luna | 0, 0, 0 | 9, 0, 0 | 3/3 |
| write-for-llms | 0.1.2 | Terra | 0, 10, 10 | 10, 10, 10 | 1/3 |

Baseline gates: 18 pass, four fail and two uncertain out of 24. Skill-assigned gates: 22 pass and two fail out of 24; one passing gate retains an uncertain criterion and remains needs-review. Paired quality/effective differences are mixed: four positive, nine negative, nine tied, two inconclusive. Two reviewers needed a disclosed delivery-correction turn; original and confirmed judgments remain, with complete final response display audited for 54/54 candidates. Keep [all results and rubric bindings](experiments/2026-12-05-repeated-boundaries/results.json), [runtime usage](experiments/2026-12-05-repeated-boundaries/usage.json), calibration, delivery incidents and length deviations. No complete-skill efficacy, version uplift, native-loading or reliability claim follows.

The metadata patches also created analyze-problem, design-software, write-maintainable-code, create-pr, review-pr and write-like-human 0.1.1. Those six versions are unmeasured; the older pilot scores remain attached to their older bundles.

## Pre-pilot inventory

The following inventory records the unmeasured state before the pilot. An em dash here means not measured, never zero percent. Its original planned experiment remains pending; it is broader than the completed pilot.

| Skill | Skill version | Reviewed task success | Activation | Comparison | Evidence |
| --- | --- | --- | --- | --- | --- |
| analyze-problem | 0.1.0 | — | — | Pending | [Planned](experiments/2026-12-05-adversarial-review/manifest.json) |
| design-architecture | 0.1.1 | — | — | Pending | [Planned](experiments/2026-12-05-adversarial-review/manifest.json) |
| design-software | 0.1.0 | — | — | Pending | [Planned](experiments/2026-12-05-adversarial-review/manifest.json) |
| write-maintainable-code | 0.1.0 | — | — | Pending | [Planned](experiments/2026-12-05-adversarial-review/manifest.json) |
| manage-product | 0.1.0 | — | — | Pending | [Planned](experiments/2026-12-05-adversarial-review/manifest.json) |
| create-pr | 0.1.0 | — | — | Pending | [Planned](experiments/2026-12-05-adversarial-review/manifest.json) |
| review-pr | 0.1.0 | — | — | Pending | [Planned](experiments/2026-12-05-adversarial-review/manifest.json) |
| prepare-repo-for-ai | 0.1.0 | — | — | Pending | [Planned](experiments/2026-12-05-adversarial-review/manifest.json) |
| write-for-llms | 0.1.1 | — | — | Pending | [Planned](experiments/2026-12-05-adversarial-review/manifest.json) |
| write-like-human | 0.1.0 | — | — | Pending | [Planned](experiments/2026-12-05-adversarial-review/manifest.json) |

When results exist, append versioned rows with the experiment/trial links, model and revision, runtime/configuration, corpus and rubric hashes, loading condition, pass/fail/uncertain counts and denominators, baseline differences, and resource measurements. Link the reviewed summary and raw evidence; do not turn this pending inventory into an unsupported score. Keep older results visible and mark invalidated records explicitly. Never silently replace a poor score with a rerun.

## Supervised delivery additions

The five new skills below have no observed model trial or behavioral score. Their authored development cases and distribution checks are documented in the [validation note](results/agile-delivery-v0.1.0.md). Future experiments remain tracked in [issue #4](https://github.com/juangcarmona/skills/issues/4); do not inherit another skill's score or turn fixture checks into performance evidence.

| Skill | Version | Behavioral score | Evidence |
| --- | --- | --- | --- |
| refine-backlog | 0.1.0 | — | Four development cases; model trial pending. |
| assess-readiness | 0.1.0 | — | Four development cases; model trial pending. |
| plan-quality | 0.1.0 | — | Four development cases; model trial pending. |
| verify-change | 0.1.0 | — | Four development cases; model trial pending. |
| improve-process | 0.1.0 | — | Four development cases; model trial pending. |

## Existing fixture and tooling evidence

| Collection / refinement | Evidence | Interpretation |
| --- | --- | --- |
| 0.1.0 | [Validation note](results/v0.1.0.md), [fixture report](results/v0.1.0-fixtures.json) | Historical deterministic checks, not observed model behavior. |
| 0.1.1 writing refinement | [Validation note](results/v0.1.1.md), [fixture report](results/v0.1.1-fixtures.json) | Semantic/writing checks and authored controls; no independent behavioral score. |
| 0.2.0 prepared collection | [Validation note](results/v0.2.0.md) | Collection tooling, authored tasks, packaging, and installation checks; no independent behavioral score. |
| Supervised delivery additions, each 0.1.0 | [Validation note](results/agile-delivery-v0.1.0.md) | Twenty authored tasks and existing evidence-bound checks; model efficacy and native loading unmeasured. |
| Code security additions, each 0.1.0 | [Validation note](results/code-security-v0.1.0.md) | Twelve authored tasks and an executable invoice fixture; no model trial, discovery qualification, or installed enforcement claim. |

These are different kinds of evidence with different scopes, not a trend in model quality. Release preparation, CI, installation, and marketplace discovery remain separate from task success.
