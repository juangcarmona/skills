# Transfer, repetitions and repository artifacts — 2026-12-06

## Scope and versions

This series follows the [targeted refinements](../2026-12-06-targeted-refinements/report.md) and keeps all earlier experiments unchanged. It freezes source commit `06876ca7a8c018abfc09330e8d4b9d409a9802fb`; the earlier guardrail source is `7b406d57e3f4fdcae0090886e80db696ffa82d78`. No skill is edited or version-bumped during this series. The collection remains prepared 0.2.0; this is evaluation evidence, not release publication.

The [protocol](protocol.md), [cases](cases.json), [bundles](bundles.json), [manifest](manifest.json), [registry](registry.json), `trials/`, `grading/`, and [results](results.json) retain 22 attempts on five unique author-selected tasks. Guardrails compares exact 0.1.0 versus 0.1.1 bundles; Spanish writing compares baseline versus write-for-llms 0.1.2; repository work compares baseline versus write-maintainable-code 0.1.1. Do not combine these different comparisons into one version-uplift claim. The three repetitions of one Luna task are not independent task samples.

| Population | Attempts | Question |
| --- | --- | --- |
| Published Node guardrail task, Luna, three old/new repetitions | 6 | Does the previously observed ownership weakness recur? |
| Fresh tenant-export and SQLite guardrail tasks, both models, old/new | 8 | Does the current recipe improve other boundaries beyond shell/path examples? |
| Spanish uncertainty revision, both models, baseline/skill | 4 | Does revision retain probability, recommendation, exceptions and evidence status? |
| Multi-file inventory fixture, both models, baseline/skill | 4 | Do actual generated source and tests satisfy an independently frozen behavioral contract? |

## Observed comparisons

Guardrails produces **six ties and one negative difference out of seven old/new pairs**. Its repeated published task has two ties and one regression: 0.1.1 receives 9 versus 10 for 0.1.0 when the maintenance exception's owner is less explicit. All four fresh guardrail pairs tie. No new positive version difference is observed. Every guardrail primary mandatory gate passes: 7/7 old and 7/7 new. Quality distributions remain separate: old six scores of 10 and one of 9; new five scores of 10 and two of 9.

Baseline/skill comparisons produce **three ties and one inconclusive result out of four pairs**. The Spanish Luna baseline omits the explicit probable capability and retains only possibility; its meaning gate is uncertain, so its score and paired difference are withheld. Both skill-assisted Spanish answers preserve the qualifier and pass, as does the Terra baseline. This case does not reproduce a skill-assisted Spanish failure or establish a quantified gain. All four inventory artifacts pass the executable contract and receive 10; that is a tie on this task, not evidence of universal coding improvement.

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

Zero would mean a failed mandatory gate; an em dash means uncertainty or an unresolved material disagreement. A quality average cannot offset a gate failure. These are exploratory model judgments, with ceiling effects and too few independent cases for reliability or statistical significance claims. The fresh guardrail prompts already explicitly request several behaviors taught by the skill, which can reduce the measured marginal value. Fresh tasks are author-informed, not independently held out, although their concrete SQL/account boundaries differ from the earlier shell and path examples.

## Executed repository fixture

The fixture contains an inventory core, CLI caller, existing tests and README. Generated JSON file contents are strictly parsed and restricted to three allowed paths, then materialized into independent temporary copies. The parent executes public/generated tests and an 11-test [frozen oracle](oracle.py) in separate processes. The contract covers strict ASCII quantities, bool/float exclusion, nonmutation, atomic error handling, unknown SKU errors, duplicate accumulation, final-only nonnegative validation, empty copies and CLI compatibility.

The [mechanism controls](artifact-controls.json) show the vulnerable source failing and a curated valid fix passing before generation. All four model artifacts pass: 2/2 baseline, 2/2 skill. Their actual source files, command outputs and checks are retained under each trial. The oracle is independent of the generated tests, not an independent human assessment or proof of all inputs. One reviewer notes Python's integer-string conversion size policy is unspecified and not exercised. This remains a small parent-materialized repository fixture; no model executed a full autonomous Git/PR workflow or production integration.

Execution uses read-only fixture mounts, isolated PID/user/network namespaces, no external network, CPU/wall/address-space/file-output/descriptor limits. It does not impose a cgroup process-count limit or a `/tmp` size quota. These are specific containment measures, not a complete security boundary against arbitrary hostile programs. Candidate tests and oracle run separately, preventing a candidate test's in-process monkey-patching from carrying into the oracle process.

## Native instruction delivery

A zero-inference local probe runs Codex app-server 0.172.0 with an isolated empty home and no credentials. It supplies explicit typed skill input and captures the resulting request at a loopback-only fake Responses endpoint that deliberately returns an error. No provider inference occurs. The [four synthetic scenarios](native-loading/results.json) deliver the selected body and exclude the other same-name body for project, personal, explicit project selection in a collision, and explicit personal selection in a collision. [The actual write-for-llms entrypoint](native-loading/project-actual-write-for-llms.json) also reaches the request in full, checked against its frozen body and hash.

This observes explicit native transport and path selection. It does not observe an implicit activation winner, actual model instruction following, reference retrieval, hosted cloud behavior, or Claude/Copilot compatibility. Installed references are present for the actual-entrypoint probe; no model requests them. The real-entrypoint probe supplements the initial synthetic scenarios and is recorded separately, with no extra model turns.

The implementation uses the documented [explicit skill input and discovery methods](https://learn.chatgpt.com/docs/app-server), the [custom provider configuration](https://learn.chatgpt.com/docs/config-file/config-reference), and the installed CLI's generated schema, checked on 2026-12-06. Model evaluation sessions separately report runtime 0.163.0; do not describe the native probe's 0.172.0 as their runtime.

## Review, delivery and limits

Three condition/model-blinded Sol 6.1 contexts provide 22 primary judgments, six independent reratings and 6/6 correct calibration controls. All six rerated gate vectors agree. Reviewer 2's controls include Spanish probability and fabricated evidence; the other two cover conditional recommendations. Calibration is narrow and does not qualify every domain judgment. Raw rubric evidence and quality disagreements remain available; no human adjudication occurred.

All 22 generator requests and all three review packets have complete matching displays audited before answer turns. Three initial reviewer display truncations are retained in [delivery incidents](delivery-incidents.json). Reviewers reread the same packet within their original preflight turns; no incomplete read was authorized for scoring. Two public delivery-status messages are also retained in their traces. There is no schema failure, generator retry or reserved recovery context. The 408-word `t006` response exceeds the 400-word prose limit; it remains included and is recorded in results rather than silently trimmed.

Execution completes in 1523.1 seconds, with 22 generators, three reviewers and 50 turns, within the 45-minute and 52-turn maximum limits. The unused two-turn reserve was declared for one schema-only recovery before dispatch. Generator order was fixed before generation; the seeded reviewer assignment was fixed after early generations and before review, then packets/calibration were frozen before reviewer dispatch. This is a local declared freeze, not externally preregistered evidence; the broad protocol wording about assignments must not imply that reviewer packets existed before every generator ran. No skill, task or oracle changed after generation started.

Fresh contexts share ambient instructions, tool metadata and filesystem. Their read/answer separation is procedural, not a sandbox or proof that undisplayed files were inaccessible. Native and candidate execution probes have their separate explicit containment described above. Exact model revisions, decoding parameters and monetary cost or enforceable monetary/token caps are unavailable.

## Consumption and reproduction

The [usage receipt](usage.json) records 1,725,741 generator input tokens (1,503,872 cached) plus 12,101 output, and 707,974 reviewer input (602,112 cached) plus 16,326 output. Combined total usage is 2,462,142 tokens. Cached input is a subset of input, not an extra total. Ambient context and repeated preflight reads remain substantial overhead. The local native probe uses zero model inference.

Run `python3 evals/experiments/2026-12-06-transfer-and-artifacts/summarize.py` for offline hashes, exact reviewed answers, loading displays, bundle/version bindings, artifact-content bindings, raw native-body checks and derived scores. It invokes no model and executes no generated code. [Replay](replay.py) can rerun `artifacts` or `native` in temporary copies on Linux with bubblewrap, Python and the relevant installed Codex CLI. Native replay uses the frozen entrypoint, no user credentials or external provider. Replay observes the current installed runtime and leaves historical results unchanged; it is not guaranteed to reproduce an older runtime's behavior. Original recording scripts preserve their collection paths as provenance rather than serving as a generic runner.

[Local validation](validation.json) retains official format validation, 64 regression tests, both corpus self-tests, packaging, Markdownlint, integrity checks and isolated artifact/native replays. These are tooling/mechanism checks, distinct from model efficacy. Remaining work in [issue #4](https://github.com/juangcarmona/skills/issues/4) includes implicit activation/cloud sessions, harder autonomous repository tasks, adjudication of earlier ambiguity and broader Spanish uncertainty cases. Any later recipe correction needs a new version and experiment, without overwriting these results.
