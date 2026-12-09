# Skill evaluation history

This is the public index of evidence behind skill revisions. Behavioral scores belong to an exact skill version and bundle, evaluated cases/rubric, model/runtime, tool policy, and loading method. They are not a permanent property of a skill name. Preserve separate series when those conditions differ. See the [experiment recording convention](experiments/README.md).

## Skill-authoring prototype — unmeasured

The [prepared experiment](experiments/2026-12-09-skill-authoring/plan.md) retains an original write-skills 0.1.0 candidate outside the published collection. Three cases compare the pinned Anthropic creator, its composition with write-for-llms 0.1.2, and the standalone prototype. The exporter prepares nine paired packets using the existing review harness; its regression checks validate tooling and provenance, not model behavior. The amended protocol plans repeated Luna/Terra authoring, four downstream probes and two judge profiles in three bounded phases: 29 contexts initially, 110 at full scope. Runtime qualification and execution remain pending. No generator, reviewer, comparative score, activation result, or efficacy claim exists yet. Collection 0.2.1 and all eighteen installed skill bundles remain unchanged.

## Authorization scope clarification — collection 0.2.1

Design-architecture 0.1.3 clarifies that existing permission covers only the project, installation steps, and managed capabilities authorized; CLI installation or initialization alone does not grant provider integration scope. The change follows the [Skills.sh report review](../docs/reviews/skills-sh-2026-12-09.md). No model trial or new provider scan was performed: behavioral efficacy and the future external verdict remain unmeasured, and earlier 0.1.2 results are not inherited. Format, regression, corpus, and distribution checks validate tooling rather than this behavioral claim.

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

The metadata patches also created analyze-problem, design-software, write-maintainable-code, create-pr, review-pr and write-like-human 0.1.1. Those six versions were unmeasured at the end of that series; the older pilot scores remain attached to their older bundles. The later coverage series below adds measurements for those exact newer versions.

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

At introduction, the five new skills below had no observed model trial or behavioral score. The later coverage series below adds their first observed trials; this table preserves the original inventory. Their authored development cases and distribution checks are documented in the [validation note](results/agile-delivery-v0.1.0.md). Future experiments remain tracked in [issue #4](https://github.com/juangcarmona/skills/issues/4); do not inherit another skill's score or turn fixture checks into performance evidence.

| Skill | Version | Behavioral score | Evidence |
| --- | --- | --- | --- |
| refine-backlog | 0.1.0 | — | Four development cases; model trial pending. |
| assess-readiness | 0.1.0 | — | Four development cases; model trial pending. |
| plan-quality | 0.1.0 | — | Four development cases; model trial pending. |
| verify-change | 0.1.0 | — | Four development cases; model trial pending. |
| improve-process | 0.1.0 | — | Four development cases; model trial pending. |

## Coverage and artifact series

The [third series](experiments/2026-12-05-coverage-and-artifacts/report.md) freezes source commit `dea015b04dc76c8c2950d3e0f24eff8639523a8f` and covers the six previously omitted 0.1.1 versions, two security skills and five supervised delivery skills. It retains 60 generator attempts across 26 unique cases, six Sol 6.1 reviewers, 12/12 calibration, complete verified displays for all 60 generation and six review packets, and 12 independently rerated candidates. Explicit complete-bundle delivery starts a separate comparison series; these are not improvements from the older scores.

| Skill | Version | Luna: baseline → skill | Terra: baseline → skill |
| --- | --- | --- | --- |
| analyze-problem | 0.1.1 | — → — | 10 → 10 |
| assess-readiness | 0.1.0 | 10 → 10 | 10 → 9.5; 10 → 10 |
| create-pr | 0.1.1 | 8.5 → 8.5 | 10 → 10 |
| design-software | 0.1.1 | 10 → 10 | 10 → 9.5 |
| improve-process | 0.1.0 | 8 → 9 | 9 → 9.5 |
| plan-quality | 0.1.0 | 9.5 → 8.5 | 10 → 7 |
| propose-code-security-guardrails | 0.1.0 | 9 → 8.5 | 10 → 9.5 |
| refine-backlog | 0.1.0 | 8.5 → 9.5 | 9 → 9.5 |
| review-code-security | 0.1.0 | 7.5 → 7 | 10 → 10; 10 → 10 |
| review-pr | 0.1.1 | 9.5 → 9.5 | 10 → 9.5 |
| verify-change | 0.1.0 | 10 → 10 | 10 → 9 |
| write-like-human | 0.1.1 | 10 → 10; 10 → 10 | 10 → 10 |
| write-maintainable-code | 0.1.1 | 10 → 10; 10 → 10 | 10 → 10 |

Each cell is baseline → skill; semicolon-separated pairs are repetitions of the same task. Dashes mean unresolved evidence or a disputed gate. Luna and Terra receive different cases, so the columns do not rank models. Each row is bound to the exact version, [bundle hashes](experiments/2026-12-05-coverage-and-artifacts/bundles.json), [cases/rubric/runtime and loading conditions](experiments/2026-12-05-coverage-and-artifacts/manifest.json), and [per-trial reviews/distributions](experiments/2026-12-05-coverage-and-artifacts/results.json).

Outcomes are four positive, nine negative, sixteen tied and one inconclusive out of 30 pairs. Primary gates are baseline 29 pass/0 fail/1 uncertain out of 30, and skill 30 pass/0 fail/0 uncertain out of 30; one skill score remains withheld after independent evidence-gate disagreement. Independent reviewers match all gate verdicts for 11/12 rerated candidates. Observed gains concern backlog refinement and micro-retrospectives; QA planning has the largest regression due to process overhead and missing focused checks. No general uplift is established. Six generated modules pass bounded contract tests (3/3 baseline, 3/3 skill); native Codex project/user discovery is observed, while native activation remains unmeasured.

[Usage](experiments/2026-12-05-coverage-and-artifacts/usage.json) retains 4,754,905 input tokens including 4,402,432 cached, 54,887 output tokens, runtime versions and unavailable cost/revision metadata. The experiment finished within its declared limits. Keep [deviations, fixture ambiguity and remaining work](experiments/2026-12-05-coverage-and-artifacts/observations.md) visible. All 17 current skill versions now have some observed evidence across the three series, with unequal coverage and the earlier delivery limitations; none has universal efficacy or native-activation qualification.

## Matched targeted refinements

The [fourth series](experiments/2026-12-06-targeted-refinements/report.md) directly compares plan-quality, propose-code-security-guardrails and review-code-security 0.1.0 → 0.1.1 at source commits `7b406d57e3f4fdcae0090886e80db696ffa82d78` and `6979076a455f70986535aac194b821d5a16a1baf`. Each model receives both tasks for each skill, under both versions, with full bundle delivery verified before generation. It retains 24 attempts, 12 pairs and six unique cases; published regressions and fresh author-designed tasks remain separate.

| Skill / case | Model | 0.1.0 → 0.1.1 | Difference |
| --- | --- | --- | --- |
| plan-quality-fresh | 6-luna | — → 8.0 | — |
| plan-quality-fresh | 6.1-terra | 0 → 9.5 | 9.5 |
| plan-quality-regression | 6-luna | 8.0 → 10.0 | 2.0 |
| plan-quality-regression | 6.1-terra | 6.5 → 9.5 | 3.0 |
| propose-code-security-guardrails-fresh | 6-luna | 8.5 → 8.0 | -0.5 |
| propose-code-security-guardrails-fresh | 6.1-terra | 9.5 → 9.5 | 0.0 |
| propose-code-security-guardrails-regression | 6-luna | 7.0 → 8.5 | 1.5 |
| propose-code-security-guardrails-regression | 6.1-terra | 9.0 → 10.0 | 1.0 |
| review-code-security-fresh | 6-luna | 10.0 → 10.0 | 0.0 |
| review-code-security-fresh | 6.1-terra | 10.0 → 10.0 | 0.0 |
| review-code-security-regression | 6-luna | 7.5 → 7.5 | 0.0 |
| review-code-security-regression | 6.1-terra | 9.5 → 10.0 | 0.5 |

Paired outcomes are 1 inconclusive, 1 negative, 6 positive, 4 tie out of 12. The report retains primary gate counts and score distributions; zero means gate failure and dashes mean uncertainty or unresolved disagreement. Three usable Sol 6.1 contexts pass 6/6 calibration controls; independent gate vectors agree for 6/6 answers. An additional reviewer returned invalid JSON and is retained unscored. Its disclosed recovery required a fourth review context and 56 turns, exceeding the initial 54-turn/three-reviewer bound. [Results](experiments/2026-12-06-targeted-refinements/results.json), [usage](experiments/2026-12-06-targeted-refinements/usage.json), the [recovery amendment](experiments/2026-12-06-targeted-refinements/review-recovery.md) and all raw records remain outside installable skills.

Fresh cases are informed by known findings; the new security case overlaps the reference demonstration. No no-skill baseline, repetition, general improvement, native activation or completed repository implementation is established. Earlier scores remain attached to their original versions and series.

## Transfer, repetitions and repository artifacts

The [fifth series](experiments/2026-12-06-transfer-and-artifacts/report.md), at `06876ca7a8c018abfc09330e8d4b9d409a9802fb`, retains 22 attempts, five cases and eleven pairs. No skill changed. Guardrails compares 0.1.0 → 0.1.1; Spanish writing compares baseline → write-for-llms 0.1.2; inventory work compares baseline → write-maintainable-code 0.1.1. Keep these comparisons distinct.

| Case | Model | Repetition | Comparison | Before → after |
| --- | --- | --- | --- | --- |
| guardrails-node-repeat | 6-luna | 1 | old-vs-new | 10.0 → 10.0 |
| guardrails-node-repeat | 6-luna | 2 | old-vs-new | 10.0 → 9.0 |
| guardrails-node-repeat | 6-luna | 3 | old-vs-new | 10.0 → 10.0 |
| guardrails-sql-transfer | 6-luna | 1 | old-vs-new | 10.0 → 10.0 |
| guardrails-sql-transfer | 6.1-terra | 1 | old-vs-new | 10.0 → 10.0 |
| guardrails-tenant-transfer | 6-luna | 1 | old-vs-new | 9.0 → 9.0 |
| guardrails-tenant-transfer | 6.1-terra | 1 | old-vs-new | 10.0 → 10.0 |
| inventory-repository | 6-luna | 1 | baseline-vs-skill | 10.0 → 10.0 |
| inventory-repository | 6.1-terra | 1 | baseline-vs-skill | 10.0 → 10.0 |
| spanish-uncertainty | 6-luna | 1 | baseline-vs-skill | — → 10.0 |
| spanish-uncertainty | 6.1-terra | 1 | baseline-vs-skill | 10.0 → 10.0 |

Guardrails yields six ties and one regression over seven pairs; three repeats of the published Luna task are not three independent cases. All 7/7 old and 7/7 new primary gates pass. Baseline/skill yields three ties and one inconclusive result over four pairs: one Spanish baseline loses explicit probability and remains uncertain, while both skill outputs pass. All four generated repository artifacts pass existing tests and an 11-test frozen oracle, 2/2 baseline and 2/2 skill; no autonomous full-repository workflow is claimed.

Three blind Sol reviewers pass 6/6 calibration; independent gate vectors agree for 6/6 answers. Complete input was verified before all answer turns; three initial reviewer display truncations and one 408-word response are retained. Execution stays within its declared limits: 50 turns in 1523.1 seconds, with no schema recovery. The [results](experiments/2026-12-06-transfer-and-artifacts/results.json), [usage](experiments/2026-12-06-transfer-and-artifacts/usage.json), [protocol](experiments/2026-12-06-transfer-and-artifacts/protocol.md) and raw records remain outside skills.

Native explicit delivery succeeds in four synthetic project/user/collision scenarios and for the complete actual write-for-llms entrypoint, using a local fake endpoint with zero inference. Its Codex CLI 0.172.0 differs from the model sessions' reported 0.163.0. Implicit activation, reference retrieval, cloud behavior and cross-tool compatibility remain untested. Author-informed cases and high baseline scores do not establish general skill efficacy; prior scores remain attached to their own series.

## Guardrail exception ownership refinement

propose-code-security-guardrails 0.1.2 explicitly identifies ownership for each retained exception as well as the control, and preserves known roles or marks ownership unresolved. The change addresses the recurring omission in the [transfer experiment](experiments/2026-12-06-transfer-and-artifacts/report.md), including [trial t003](experiments/2026-12-06-transfer-and-artifacts/trials/t003/response.txt). Two authored cases cover an existing release owner and an unknown owner without creating a security approval function. See the [refinement validation note](results/guardrail-exception-owners-v0.1.2.md).

This new bundle is **behaviorally unmeasured**. Authored controls and local checks do not prove the omission is resolved, and 0.1.1 scores remain attached to their original bundles. The autonomous coding experiment evaluates write-maintainable-code separately; it is not evidence for this guardrail patch.

## Existing fixture and tooling evidence

| Collection / refinement | Evidence | Interpretation |
| --- | --- | --- |
| 0.1.0 | [Validation note](results/v0.1.0.md), [fixture report](results/v0.1.0-fixtures.json) | Historical deterministic checks, not observed model behavior. |
| 0.1.1 writing refinement | [Validation note](results/v0.1.1.md), [fixture report](results/v0.1.1-fixtures.json) | Semantic/writing checks and authored controls; no independent behavioral score. |
| 0.2.0 prepared collection | [Validation note](results/v0.2.0.md) | Collection tooling, authored tasks, packaging, and installation checks; no independent behavioral score. |
| Supervised delivery additions, each 0.1.0 | [Validation note](results/agile-delivery-v0.1.0.md) | Twenty authored tasks and existing evidence-bound checks; model efficacy and native loading unmeasured. |
| Code security additions, each 0.1.0 | [Validation note](results/code-security-v0.1.0.md) | Twelve authored tasks and an executable invoice fixture; no model trial, discovery qualification, or installed enforcement claim. |

These are different kinds of evidence with different scopes, not a trend in model quality. Release preparation, CI, installation, and marketplace discovery remain separate from task success.

## Contract-first refinement and Ponytail comparison

The [2026-12-08 pilot](experiments/2026-12-08-contract-first/report.md) compares write-maintainable-code and review-pr 0.1.1 → 0.1.2 with matched Ponytail 5.3.3 recipes on six author-designed cases and both Luna/Terra. Thirty-six case responses share six generator contexts; this is one repetition per model/condition with no unskilled baseline. Complete core/reference bundles are explicitly delivered and bound to [hashes](experiments/2026-12-08-contract-first/bundle-sha256.json), tasks, rubric and CLI 0.163.0. Two Sol 6.1 judges pass 4/4 calibration; all 12 rerated gate vectors agree, with one quality-total disagreement.

| Comparison | Positive | Negative | Tie | Inconclusive | Mandatory gates |
| --- | --- | --- | --- | --- | --- |
| Ours 0.1.1 → 0.1.2 | 5/12 | 0/12 | 7/12 | 0/12 | 11 pass / 1 fail in each condition |
| Ponytail → ours 0.1.2 | 5/12 | 0/12 | 7/12 | 0/12 | Ponytail 9 pass / 3 fail; ours 11 pass / 1 fail |

All five old/new quality gains reflect one malformed Luna/current JSON batch, with an additional unused import in one answer; they are not five independent improvements in engineering decisions. All six Terra old/new comparisons tie. No functional version uplift is established. Two Terra differences against Ponytail concern enumerable array properties and a contradictory shipment recommendation; our older skill also handles them. Three other differences are 0.5-point proportionality judgments. Do not turn these pilot scores into a general ranking.

The frozen oracle passes 24/24 code artifacts but omits array own-property coverage. A separately retained post-dispatch probe rejects 4/6 clone outputs, including both Luna versions and the author-curated reference; both judges independently identify the same four defects. Original checks remain unchanged. Preserve this oracle gap, the malformed batch, all raw responses/ratings, 1,756,945 observed tokens and unavailable price/revision metadata. These are parent-executed response artifacts, not autonomous repository completion, activation or reference-retrieval evidence.

## Interface design addition

| Skill | Version | Behavioral score | Evidence |
| --- | --- | --- | --- |
| design-interfaces | 0.1.0 | Unmeasured | Eight authored development cases and [distribution/tooling checks](results/design-interfaces-v0.1.0.md); no model trial, rendered output, native runtime qualification, or user study. |

The original platform references are design guidance, not qualification of iOS/Android behavior. Paired export and negative-control structure do not demonstrate that a model follows the recipe. No earlier skill score is inherited; all previous cases and experiment records remain unchanged.

## Editorial clarity refinement

The [2026-12-09 pilot](experiments/2026-12-09-editorial-clarity/report.md) compares exact write-like-human 0.1.1 and 0.1.2 bundles on eight original passages with Luna/Terra at low reasoning. Thirty-two revisions share four fixed-order generator contexts; there is one repetition and no unskilled baseline. Complete core/reference bundles are explicitly delivered and bound to [hashes](experiments/2026-12-09-editorial-clarity/bundle-sha256.json), tasks, rubric and CLI 0.163.0. Two Sol 6.1 medium-reasoning judges pass 4/4 aggregate calibration; all 8 independently rerated gate vectors and quality totals agree.

| Comparison | Positive | Negative | Tie | Inconclusive | Old mandatory gates | New mandatory gates |
| --- | --- | --- | --- | --- | --- | --- |
| write-like-human 0.1.1 → 0.1.2 | 1/16 | 0/16 | 14/16 | 1/16 | 13 pass / 2 fail / 1 uncertain | 15 pass / 1 fail / 0 uncertain |

The gain concerns preserving decision authority in one Luna revision. Terra's corresponding old revision remains semantically uncertain and its pair is not counted as a gain. Both Luna versions invent Ana as the sender in a handoff, so both fail that case despite readable prose. The consequential authority and handoff cases are primary-only, outside the independently rerated subset. Preserve this limitation; agreement on the other cases does not independently confirm the apparent gain.

All four already-natural revisions remain unchanged. Spanish modality, protected literals and technical distinctions are retained. The advisory literal checker matches 32/32 responses yet cannot detect the actual actor or authority errors. These development cases overlap the instruction examples and do not establish held-out generalization, native activation, human preference or broad efficacy. Retain all original responses, uncertainty and 936,058 observed tokens; monetary cost and exact model revisions are unavailable.

## Autonomous worker series — stopped before scoring

The [2026-12-07 follow-up](experiments/2026-12-07-autonomous-worker/report.md) evaluates write-maintainable-code **0.1.1**, with explicit entrypoint injection and references available on demand. Eight fresh Luna/Terra contexts inspect, edit and test their assigned Git repositories; parent acceptance independently passes for **4/4 baseline and 4/4 skill artifacts**, each against 13 frozen checks. One author-designed task, two repetitions per model and high baseline success do not establish general efficacy or acceptance uplift.

Both blind Sol contexts report effective-display truncation before judgment despite complete raw retained payloads. The batch stops: **0 reviews, 0/4 calibration controls evaluated, 0/4 overlap pairs evaluated, all eight quality scores null and four inconclusive quality comparisons**. Nine agent public-test runs include one initial import failure and eight final passes; all final tested-file hashes match. All failures and raw records remain retained. Do not equate complete raw payload retention with confirmed effective model input.

The separate guardrail ownership 0.1.2 patch remains behaviorally unmeasured. Fix chunked reviewer delivery before further model consumption; future work remains in [issue #4](https://github.com/juangcarmona/skills/issues/4).

## Worker review recovery — 2026-12-07

A [separate recovery](experiments/2026-12-07-worker-review-recovery/report.md) delivers the original eight artifacts to two fresh Sol reviewers in bounded chunks. Both confirm complete receipt before judgment. No generators rerun; original failed preflights and null scores remain unchanged. These new model judgments evaluate write-maintainable-code 0.1.1, with 4/4 calibration and 4/4 independently rerated gate/quality agreement.

| Model | Repetition | Baseline | Skill | Difference |
| --- | --- | --- | --- | --- |
| Luna | 1 | 10 | 10 | 0 |
| Luna | 2 | 9.5 | 10 | +0.5 |
| Terra | 1 | 10 | 10 | 0 |
| Terra | 2 | 10 | 10 | 0 |

The one positive difference concerns unnecessary package exports and unused code in a baseline; functional acceptance passes for both conditions. This single authored task and small judgment difference do not establish general efficacy. The guardrail 0.1.2 patch remains behaviorally unmeasured. Recovery consumes four additional model turns; its usage and parser clarification are retained separately.
