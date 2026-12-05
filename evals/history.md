# Skill evaluation history

This is the public index of evidence behind skill revisions. Behavioral scores belong to an exact skill version and bundle, evaluated cases/rubric, model/runtime, tool policy, and loading method. They are not a permanent property of a skill name. Preserve separate series when those conditions differ. See the [experiment recording convention](experiments/README.md).

## Behavioral evidence

No independent model experiment has been completed for this collection. An em dash means not measured, never zero percent. The following inventory is frozen at source commit `64f22a61bedeae6e4559188fd24fc4291e9c7fac`, collection `0.2.0` prepared, and links to the first planned experiment.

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

## Existing fixture and tooling evidence

| Collection / refinement | Evidence | Interpretation |
| --- | --- | --- |
| 0.1.0 | [Validation note](results/v0.1.0.md), [fixture report](results/v0.1.0-fixtures.json) | Historical deterministic checks, not observed model behavior. |
| 0.1.1 writing refinement | [Validation note](results/v0.1.1.md), [fixture report](results/v0.1.1-fixtures.json) | Semantic/writing checks and authored controls; no independent behavioral score. |
| 0.2.0 prepared collection | [Validation note](results/v0.2.0.md) | Collection tooling, authored tasks, packaging, and installation checks; no independent behavioral score. |

These are different kinds of evidence with different scopes, not a trend in model quality. Release preparation, CI, installation, and marketplace discovery remain separate from task success.
