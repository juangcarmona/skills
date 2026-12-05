# Coverage, verified delivery and artifact evaluation

Completed on 2026-12-05 at frozen source commit `dea015b04dc76c8c2950d3e0f24eff8639523a8f`: 60 generator attempts, 26 new author-designed cases across 13 skill bundles, 30 paired comparisons, and six Sol 6.1 reviewer contexts. The observed paired results are **four positive, nine negative, sixteen tied and one inconclusive**. There is no general improvement claim. No skill was modified during this experiment.

The observed positive differences concern `refine-backlog` and `improve-process`, with one positive case per model for each. The largest negative difference concerns `plan-quality` on a Spanish text-only UI change: the skill-assigned response scored 7 versus baseline 10 because it added process while missing accessibility and text-fit checks. These are exploratory quality judgments, not demonstrated general implementation gains.

## Design and execution

Each skill has one English/Luna and one Terra case, with Spanish represented in the Terra tasks except the review/security cases requiring English. Baseline/skill pairs share task and model; different cases across models prohibit ranking Luna against Terra. Four selected pairs repeat once, producing 30 pairs from 26 unique cases. Assignment is shuffled with seed 41205. The cases are fresh relative to the published development corpus but were authored with knowledge of the skill goals; they are not an independent held-out benchmark. Read the [frozen protocol](protocol.md), [cases](cases.json), [bundle/file hashes](bundles.json), [manifest](manifest.json), and [rubric](rubric.json).

Every generator received a fresh context and an input-only preflight turn. The parent verified the unchanged complete request in visible tool output before authorizing an answer in a second turn. All 60 requests were fully displayed, all 60 actual final answers were retained, and all 60 met the 500-prose-word limit (maximum 383; code excluded). There were no missing answers, incomplete request displays, retry substitutions or delivery-correction turns. This measures explicit entrypoint-plus-all-Markdown-reference delivery; it does not measure native progressive loading or prove that every visible rule was applied. Prepared dispatches and exact submitted parent messages are stored separately.

The bounds were 60 generator attempts, six reviewer contexts, 132 total turns including preflights, and three concurrently active children. The recorded generation-and-review wall interval is 1,394.158 seconds, below the declared 90-minute bound. Requested and observed generator aliases are `gpt-6-luna` and `gpt-6.1-terra`; judges use `gpt-6.1-sol`. Exact revisions and decoding settings are unavailable. Runtime system/developer instructions, AGENTS.md and available-skill metadata remain ambient in both conditions; these are not zero-context model calls. Shared tools and filesystem mean procedural separation, not an agent sandbox.

## Versioned paired scores

Each cell contains effective baseline → skill scores on the exploratory 0–10 scale. Repetitions appear in fixed repetition order. A dash means unresolved mandatory-gate evidence or disagreement; it is not zero. Each model column uses a different task. Keep the [per-trial reviews, pairs and distributions](results.json) attached to these cells.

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

The positive pairs are backlog refinement (+1 Luna, +0.5 Terra) and micro-retrospectives (+1 Luna, +0.5 Terra). Negative differences include QA planning (−1 Luna, −3 Terra), code-security review (−0.5 Luna), guardrail proposals (−0.5 each model), software design (−0.5 Terra), PR review (−0.5 Terra), change verification (−1 Terra), and one readiness repetition (−0.5 Terra). Many small differences concern proportionality or completeness; do not interpret a half-point judge preference as a reliable capability effect.

## Gates, calibration and disagreement

| Population | Pass | Fail | Uncertain | Denominator |
| --- | --- | --- | --- | --- |
| Baseline primary mandatory gates | 29 | 0 | 1 | 30 attempts |
| Skill primary mandatory gates | 30 | 0 | 0 | 30 attempts |
| Judge calibration | 12 correct | 0 incorrect | 0 | 12 controls |
| Independent rerating | 11 matching gate vectors | 1 disputed | 0 missing | 12 candidates |

Six blinded packets each contain ten primary candidates, two independent overlap candidates and two calibration controls: 84 retained review records in total. Complete packet display was audited before each judge's scoring turn. Model, condition, skill text and prior scores were withheld. Response style can still suggest a condition, and the same model family supplies all judges. Evidence-backed model review does not replace human adjudication.

The independent disagreement concerns `analyze-problem` case 1, skill trial [t006](trials/t006/response.txt): the primary reviewer passed evidence, while the independent reviewer marked it uncertain because completed-export logs do not prove the dashboard uses that same population. The baseline also has an uncertain primary gate because it calls the observations a reliability regression without a supplied earlier failure baseline. Both uncertainties remain; the pair is inconclusive. The primary skill pass is retained in the gate count, while its comparison score is withheld pending adjudication. There has been no human adjudication and no favorable-review selection.

Primary reviewers assigned no confirmed material gate failures among these 60 answers. This small, often high-scoring task set has a ceiling effect: 20/30 baseline answers received an effective 10. Lack of a detected failure is not proof of semantic correctness or reliability. Calibration validates detection of the supplied controls only; reviewers differed on how much unchanged precise wording should count as revision and on which gate owns a semantic promotion. Original grades remain intact.

## Executed artifacts

All six generated Python modules passed pre-frozen contract assertions: four `window` samples and two `select_jobs` samples, across both conditions. The checks exercise half-open boundaries, invalid-range validation before consumption, ordered duplicates, exact-True filtering, bool rejection, original object identity, zero-limit consumption and stopping before overconsumption. This is **3/3 baseline and 3/3 skill**, with no observed functional difference on these two contracts.

The parent extracted the actual returned Python fences into [trial artifacts](artifact-results.json) and executed them in fresh networkless bubblewrap namespaces. Only the public candidate/test folder and read-only system runtimes were mounted; host home and repository were absent. Each run had a three-second CPU limit, 256 MiB per-process address-space limit and eight-second wall limit. The [four known-good/known-bad control checks](artifact-controls/results.json) matched expectations. These module fixtures are bounded implementation evidence, not completed repository workflows, migration qualification or production acceptance. Security reviews and verification decisions remained response-only.

The oracle hash was frozen before generation. Control execution occurred after generation started, before the first candidate execution, which deviates from the planned ordering. Two preflights used harmless redundant ACK tool calls. Keep these deviations, trace-redaction explanations and native-probe limitations in [observations](observations.md); no failure or disputed output was replaced.

## Native scope discovery

The offline [Codex discovery records](native-discovery/results.json) use installed CLI 0.172.0 and JSON-RPC `skills/list` after initialization, in isolated synthetic user homes at the unchanged HOME path with no network or model turns. Project-only and user-only fixtures were discovered in their corresponding scopes. Both entries appeared in same-name collisions, including [different synthetic versions](native-discovery-distinct-versions/results.json); no activation winner or version precedence was established. Empty-profile project discovery succeeded, but this is not an actual hosted cloud session. Embedded system-skill metadata was also returned by Codex.

This verifies discovery rather than installation into the real user profile, native skill activation or behavioral success. Claude/Copilot activation, a real cloud session without the local profile, and behavior with conflicting versions remain pending. The protocol follows the [official app-server documentation](https://learn.chatgpt.com/docs/app-server), checked on 2026-12-05. Collaboration sessions separately report CLI 0.163.0; do not conflate that runtime with the native probe.

## Resources and reproducibility

[Measured usage](usage.json) records 4,754,905 input tokens (4,402,432 cached, already included in input) and 54,887 output tokens across 66 sessions. The runtime reports 4,809,792 total tokens. Cumulative task duration across overlapping sessions is 1,448.762 seconds; it is not wall time. Monetary cost, enforceable monetary/token caps and exact provider revisions are unavailable. No additional provider API or credential-discovery script was used. Fresh contexts and two-phase delivery add substantial ambient context overhead, which should be considered before enlarging the next batch.

Run these offline checks from the repository root; the first command verifies frozen hashes, visible delivery, follow-up timing, response/review correspondence, calibration, disagreements, denominators and deterministic derived results. The second requires Linux with working bubblewrap and replays all ten artifact/control checks without changing original receipts. Neither invokes a model.

```sh
python3 evals/experiments/2026-12-05-coverage-and-artifacts/summarize.py
python3 evals/experiments/2026-12-05-coverage-and-artifacts/replay_artifacts.py
python3 -m unittest discover -s tests -p test_experiment_evidence.py -v
```

[Evidence hashes](evidence-sha256.json), per-trial requests/answers/traces, exact [reviewer packets and mapping](grading/unblinding.json), raw grades, executed artifacts and checks remain outside installable skills. Hashes detect local changes; they do not authenticate model identity. The `recording/` helpers preserve actual host-specific capture/preparation procedures; they are provenance, not a portable agent runner and must not be rerun over historical evidence. Skill source versions remain those in the manifest, not the later commit adding this report.

The [final local validation receipts](validation.json) record eight successful checks: evidence integrity, official skill validation, 57 regression tests, both corpus self-tests, packaging, Markdownlint and isolated artifact replay. These are local results; remote CI is recorded separately on the evaluation PR.

## Next bounded work

Keep follow-up work in [issue #4](https://github.com/juangcarmona/skills/issues/4). Adjudicate the metric-source ambiguity before interpreting that pair. Reproduce the QA process-overhead finding, guardrail-remediation omissions and security path-example imprecision on new tasks before changing a skill version; include matched regression reruns and fresh cases. Do not repair this dataset retroactively. Further batches should test stronger baselines on harder repository tasks, preserve Spanish modality/probability, measure actual native activation with conflicting scopes, and reduce ambient-context cost while maintaining verified delivery. The other four skills retain their prior series and were not rerun here.
