# Autonomous worker — 2026-12-07

Eight fresh contexts independently inspected, edited and tested actual local Git repositories. All eight final artifacts pass the frozen 13-test acceptance contract: **4/4 baseline and 4/4 write-maintainable-code 0.1.1**, across Luna/Terra and two repetitions. This observes autonomous code changes and agent-invoked public tests in one small synthetic repository. It shows no acceptance advantage for the skill on this task.

The experiment is **stopped before blind judgment**, with generation complete. Both Sol reviewers reported middle truncation during input-only preflight and declined to judge. The retained raw tool payload contains each full request, but that does not establish what the model effectively saw. The parent issued no judgment authorization. There are **zero usable reviews, zero evaluated calibration controls and zero evaluated agreement pairs**. All eight quality scores and four paired differences remain null/inconclusive; do not describe them as quality ties or failures of the skill. The schema-only reserve did not apply and was not used.

## Design and execution

The [protocol](protocol.md), [issue](issue.txt), [case](case.json), complete skill [bundle](bundle.json), initial repository, oracle, vulnerable/curated mechanism controls and reviewer assignment were frozen before dispatch. Source commit is `31ec5475e959a8011f7fa9d9de847904f3f3c1a1`; the collection remains `0.2.0` prepared. This author-designed retry task is related to earlier examples. Repetitions are not independent tasks or evidence of generalization.

Each agent received an audited request and then independently changed its assigned repository, added regression tests and actually invoked the isolated test wrapper. The parent did not create or repair candidate implementations. Skill contexts received SKILL.md explicitly, with frozen references available on demand. No complete reference-body read was observed in the four skill traces. This tests explicit entrypoint delivery, not implicit activation or native loading.

The task spans retry, individual processing and batch processing. The acceptance oracle independently checks attempt budgets, strict input validation including empty batches, exception identity, permanent failures, wait placement, cancellation during operation/wait, per-item budgets, no replay of completed items and result order. Original public happy-path tests pass on the vulnerable source while the oracle fails; both pass on the curated fix. See [mechanism controls](artifact-controls.json). These controls establish detection of this seeded defect, not exhaustive oracle correctness.

| Model | Repetition | Baseline acceptance | Skill acceptance | Baseline → skill quality |
| --- | --- | --- | --- | --- |
| Luna | 1 | Pass, 13 checks | Pass, 13 checks | Unreviewed → unreviewed |
| Luna | 2 | Pass, 13 checks | Pass, 13 checks | Unreviewed → unreviewed |
| Terra | 1 | Pass, 13 checks | Pass, 13 checks | Unreviewed → unreviewed |
| Terra | 2 | Pass, 13 checks | Pass, 13 checks | Unreviewed → unreviewed |

Every final artifact matches the files in its agent's last successful public-test receipt and both parent checks. Nine agent-invoked runs are retained: eight final passes and one initial import failure in Luna baseline `t002`, repaired by that agent within its original attempt. No generator was retried. The passing agents ran 9–12 public/generated tests; parent acceptance always ran the independent 13-test suite. Full final files include newly added, untracked tests as well as tracked diffs.

## Provenance and limits

The [registry](registry.json), trial folders, actual submitted-message envelopes, tool traces, public-run receipts, parent checks, final reports and materialized files remain available. Trace redactions identify encrypted inter-agent messages; final reports remain verbatim. Parent dispatch logs expose timestamps and tool arguments but encrypt message text. Recorded request files and their complete read payloads are available; the encrypted envelopes alone cannot independently authenticate their plaintext submission. No private source, credentials or unavailable internal reasoning are included.

Ten observed sessions report Codex CLI `0.163.0`: eight generators use Luna/Terra low reasoning; two reviewers use Sol 6.1 medium. Execution used 18 model turns over 462.119 seconds, inside the 22-turn and 30-minute ceilings. Maximum generator count was 11 visible tool calls, below 24; individual measured active turns total 44.728–91.002 seconds. Parent observation between calls, rather than a runtime quota, enforces declared model limits. Exact revisions, monetary costs and enforceable token/monetary ceilings are unavailable. Runtime-reported cumulative usage totals 2,145,806 tokens: 2,122,883 input (1,945,600 cached input) and 22,923 output, including 4,422 reasoning output. Cached input is a subset, not an additional amount. Ambient context remains expensive.

Generated code executes only in a networkless bubblewrap namespace with a read-only assigned repository, CPU/wall/address-space/output-file/descriptor bounds and no production services. Process-count and tmpfs quotas are absent. Source-reading and editing tools share the host filesystem: assignment restrictions and oracle non-disclosure are procedural, not filesystem isolation. Parent acceptance and replay are separate from agent-invoked verification. This does not qualify hosted/cloud behavior, production integration, native activation, PR creation or broad maintainability.

## Reproduce and continue

From the repository root, recompute evidence without models or candidate execution:

```sh
python3 evals/experiments/2026-12-07-autonomous-worker/summarize.py --check
```

On Linux with Python 3 and bubblewrap, rerun public/generated tests and the independent oracle against all retained final artifacts:

```sh
python3 evals/experiments/2026-12-07-autonomous-worker/replay.py
```

The [local validation receipt](validation.json) records actual check commands and results. The evidence index binds immutable raw records; checksums detect changes, not authenticity. Before another model batch, fix reviewer delivery with bounded chunks and verify effective receipt inside the original preflight. Use less prescriptive, broader tasks to reduce ceiling effects. Preserve this stopped attempt; no later recovery should replace it.

The concurrent guardrail ownership refinement is a separate **propose-code-security-guardrails 0.1.2** change with two authored regression cases. It has no new behavioral score. See its [validation note](../../results/guardrail-exception-owners-v0.1.2.md). Native/cloud activation, human adjudication and broader Spanish fidelity remain tracked in [issue #4](https://github.com/juangcarmona/skills/issues/4). No release is published.
