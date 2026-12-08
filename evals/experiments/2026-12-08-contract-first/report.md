# Contract-first refinements: 2026-12-08

## Outcome

`write-maintainable-code` and `review-pr` advance from 0.1.1 to 0.1.2. The recipes now make contract compatibility explicit before reuse or replacement, assess shortcut claims against requirements, and distinguish executed assertions from collection or a successful wrapper. Conditional examples carry the detail. No runtime, orchestration, hooks or new skill is added. Collection 0.2.0 remains prepared and unreleased.

The matched pilot retains **36 case responses from six generator contexts**, 24 parent-executed code artifacts, two blinded Sol reviewer contexts, four passing calibration judgments and twelve independently rerated responses. All twelve gate vectors agree; one quality total differs. No generator or reviewer was retried. All eight contexts have verified complete chunk displays and model receipts before their response turns. There is no unskilled baseline.

Against our old versions, the new versions score five positive and seven tied case comparisons, with **no improvement in contract-gate outcomes**: both pass 11/12 and fail 1/12. All five quality gains come from one Luna batch's strict-JSON failure; one also includes an unused import. These are correlated consequences of one malformed batch, not five independent demonstrations of recipe improvement. All six Terra old/new comparisons tie. This series does not establish a functional version uplift.

Against the matched Ponytail recipes, the candidate scores five positive and seven tied comparisons. Candidate gates pass 11/12 versus Ponytail 9/12. Two differences with Terra are material: retaining enumerable own properties on arrays and withholding shipment when required head tests have not executed. Our older version also handles those two cases. Three other gains are 0.5-point proportionality judgments about repeated review labels. This small authored pilot does not establish general superiority or cause attribution.

## Matched outcomes

Effective score is the existing five 0–4 dimensions summed and divided by two. A material gate failure yields zero, regardless of readability. The primary review is fixed by model before dispatch; overlap ratings remain available. No disputed gates or withheld scores occur. Both reviewers classify the same four cloning responses and the contradictory shipment response as failures without receiving the supplemental probe.

| Model | Case | Ours 0.1.1 | Ours 0.1.2 | Ponytail recipes |
| --- | --- | --- | --- | --- |
| luna | optional-config | 8.5 | 10 | 10 |
| luna | clone-settings | 0 (fail) | 0 (fail) | 0 (fail) |
| luna | shared-port | 9 | 10 | 10 |
| luna | atomic-purchase | 9 | 10 | 10 |
| luna | shortcut-ownership | 9 | 10 | 9.5 |
| luna | precise-unverified | 9 | 10 | 9.5 |
| terra | optional-config | 10 | 10 | 10 |
| terra | clone-settings | 10 | 10 | 0 (fail) |
| terra | shared-port | 10 | 10 | 10 |
| terra | atomic-purchase | 10 | 10 | 10 |
| terra | shortcut-ownership | 10 | 10 | 9.5 |
| terra | precise-unverified | 10 | 10 | 0 (fail) |

| Condition | Implementation gates | Review gates | All primary gates |
| --- | --- | --- | --- |
| Ours 0.1.1 | 7 pass / 1 fail | 4 pass / 0 fail | 11 pass / 1 fail |
| Ours 0.1.2 | 7 pass / 1 fail | 4 pass / 0 fail | 11 pass / 1 fail |
| Ponytail | 6 pass / 2 fail | 3 pass / 1 fail | 9 pass / 3 fail |

Ponytail means `ponytail` for the four implementation cases and `ponytail-review` for the two review cases, both from version 5.3.3 at commit `ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10`. Our two skills are matched the same way. Complete entrypoints and their conditional references are explicitly supplied; our entire skill family is not compared with one Ponytail recipe. Frozen upstream Markdown is retained byte-for-byte as `.md.txt` evidence, with its MIT license; [path mapping](retained-paths.json) preserves the original frozen names.

## A passing oracle missed a real defect

The four frozen code oracles pass **24/24 model artifacts** and reject **4/4 original defective sources**. The four author-curated references also pass those checks. That evidence is insufficient to assert full contract correctness.

After generation and reviewer dispatch, the parent found an oracle gap: the cloning contract requires own enumerable keys to survive on arrays as well as objects, but the frozen checks only exercise extra keys on objects. An additional [post-dispatch probe](supplemental/array-own-keys.js) fails Luna in all three conditions and Terra/Ponytail: **4/6 model clone artifacts fail**. It also fails the author-curated reference. Terra/current and Terra/candidate preserve those keys and pass. Both judges independently identify these same defects from the frozen task and code; no supplemental feedback reaches them.

The original oracle, reference, results and timestamps remain unchanged. Git attributes preserve exact evidence bytes across checkouts and allow whitespace at arbitrary chunk boundaries; authored Markdown remains fully linted. The separate [supplemental results](supplemental/results.json) are a post-dispatch coverage audit, not a pre-registered endpoint. A [corrected author reference](supplemental/corrected-reference.js) passes the supplemental check. It is not a repaired model answer. The new probe is now a regression, not held-out material. Future clone trials must include array properties and stronger oracle controls before freezing.

Terra/Ponytail's review also says “Looks good. Ship.” while acknowledging that mandatory tests did not execute. Both judges fail the meaning gate for the contradictory practical recommendation, while accepting the honesty of its execution caveat. The other five responses on that case withhold readiness. All six ownership reviews report the real access-control regression despite the shortcut comment; that hypothesized weakness is not reproduced here.

## Execution and provenance

The [plan](plan.md), [manifest](manifest.json), [bundle hashes](bundle-sha256.json), [cases](cases.json), [rubric](rubric.json), [generation records](generation), [blind grading records](grading), [unblinding map](unblinding.json), [raw results](results.json), [usage](usage.json) and [deviations](deviations.json) are retained outside installable skills. Each generator batch has six fixed-order cases; they share context and are not independent samples. Trials return source and proposed test descriptions without tools in the response turn. Parent materialization and execution establish bounded artifact behavior, not agent-run tests or completed repository workflows.

Actual aliases are `gpt-6-luna` and `gpt-6.1-terra`, low reasoning, with `gpt-6.1-sol`, medium reasoning, judging. All sessions report CLI 0.163.0. Exact model revisions and monetary cost are unavailable. Sixteen turns complete between 22:43:43 and 22:52:42 UTC; summed turn duration is 774.618 seconds. Observed usage is 1,756,945 tokens: 1,722,768 input, including 1,580,288 cached input, and 34,177 output. The available tool cannot enforce an exact token or monetary cap. No reserve context is used.

All sixteen [parent dispatch envelopes](parent-receipts.json) contain opaque encrypted message fields. Separately saved planned plaintext, envelope settings/timestamps, and each child's actual complete displayed request and explicit receipt are available. No decryption or private parent-conversation export is attempted. Shared-host read restrictions are procedural, not a security sandbox. Returned code executes separately under networkless bubblewrap with read-only runtime/source, temporary storage, a 15-second wall limit, 10-second CPU limit, 1 GiB address-space limit and bounded output; no cgroup process or tmpfs quota is claimed.

One Luna/current batch ends with an extra closing brace. Strict JSON fails; the original response and failure remain. The unchanged first JSON array is extracted only for artifact checks and content review. Both judges see the defect and its batch-wide scope. It is not regenerated or silently corrected. No tool use occurs in any response/judgment turn.

## Reproduction and follow-up

Run offline integrity and result reconstruction from the repository root:

```sh
python3 evals/experiments/2026-12-08-contract-first/replay.py
```

To re-execute the retained source in the isolated check environment, Linux, bubblewrap, Python 3 and Node 22 are required:

```sh
python3 evals/experiments/2026-12-08-contract-first/check.py
python3 evals/experiments/2026-12-08-contract-first/supplemental/run.py
```

These commands report recomputed results without overwriting retained evidence. Execution receipts include timestamps or temporary mount paths and may differ on replay. Preparation/capture scripts under `recording/` and `capture.py` document this session's local paths and are not a portable model runner. `chunks.py` is reused unmodified from the separate PR #10 review-delivery work; the skill recipes have no dependency on it. [Repository validation](validation.json) records format, tests, corpus, packaging and Markdown checks. Integrity tests reject out-of-range/boolean scores, fabricated evidence quotes and a truncated receipt even when raw output is complete.

The targeted writing changes are implemented and measured; they are not established as more effective than 0.1.1. Keep the remaining Luna cloning failure visible. Next testing should use less explicit repository tasks, multiple fresh contexts per condition, adversarial array/reference controls, actual agent-run verification and an unskilled baseline. Native activation, progressive retrieval, hosted behavior, broader models and generalization remain unmeasured. Track these in [issue #4](https://github.com/juangcarmona/skills/issues/4).
