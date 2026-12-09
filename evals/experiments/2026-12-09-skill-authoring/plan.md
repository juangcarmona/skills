# Skill authoring: prototype and comparison protocol

Status: prepared, with no model executions or behavioral scores. The collection remains v0.2.1 with eighteen published skills. The [candidate](candidate.md) is original MIT-licensed experiment material, not a nineteenth distributed skill. Its materializer copies it to a temporary `write-skills/SKILL.md` with the root license. Keeping the experiment source under a different filename also prevents incidental discovery as an installable recipe.

## Question and scope

Does a small, independent skill-authoring recipe improve actual authoring decisions over the existing Anthropic creator, or does combining that creator with write-for-llms provide the same benefit? An explicit contract, precise vocabulary, one authoritative location per rule, conditional detail, mode-specific outputs, and proportionate verification are hypotheses to test. Fewer words or conformance to our preferred section names are not success criteria.

The candidate supports create, refine, review, and evaluate modes. The first comparison covers create, refine, and review only. Evaluation-mode behavior, implicit activation, native discovery, resource selection, long-term maintenance cost, and cross-model generalization remain outside this initial pilot.

## Conditions and sources

| Condition | Instructions | Purpose |
| --- | --- | --- |
| anthropic | Pinned public Anthropic skill-creator | Existing solution |
| anthropic-plus-writing | Same creator plus our unchanged write-for-llms 0.1.2 and its resources | Test whether composition is sufficient |
| prototype | Candidate write-skills 0.1.0, used alone | Test an independently useful alternative |

[upstream.json](upstream.json) pins the public creator's commit and every downloaded skill file. Its Apache-2.0 license remains with that upstream bundle; its text is not copied into our published skills. [manifest.json](manifest.json) freezes the local inputs, source base, planned population, and proposed limits. The upstream checkout is comparison material, not an instruction source for conducting this experiment. Its embedded subagent and provider workflows are not executed by preparation.

The baseline sources were retrieved from the [official Anthropic repository](https://github.com/anthropics/skills/tree/b9e19e6f44773509fbdd7001d77ff41a49a486c1/skills/skill-creator). Format decisions follow the [Agent Skills specification](https://agentskills.io/specification). Our prototype does not require either baseline skill to be installed. No retired agent-toolkit material was used.

## Cases and judgments

The three cases and author-labeled negative controls are in [cases.json](cases.json). Case inputs contain no control answers or review criteria. They were authored alongside the prototype and are a public development set, not held-out evidence.

| Case | Consequential distinction |
| --- | --- |
| author-from-brief | Create a useful refund-assessment recipe while preserving incomplete evidence and withholding payment authority. |
| refine-without-contract-loss | Remove filler and duplication while retaining two modes, exact command/literals, a specific failure exit, and read-only scope. |
| review-already-precise | Produce a grounded review without rewriting an adequate skill or inventing defects to justify edits. |

Use the existing collection harness's contract gates and evidence-bound reviews rather than introduce a new score. Hard contract failures take precedence over quality. A validator can establish syntax, naming, and links; it cannot judge instruction fidelity, necessary behavior, or efficacy. Negative-control labels are author judgments until an independent reviewer evaluates them.

The cases require actual skill files for create/refine, and findings or a grounded no-change conclusion for review. Each response must distinguish executed checks, static reasoning, and unrun trials. Successful format checks alone do not satisfy the behavioral question. Retain all artifacts, tool traces, errors, incomplete answers, and usage. Never replace a failed attempt with a retry under the same identity.

## Preparation and replay

Download the eighteen paths in upstream.json from the pinned commit into a scratch directory, retaining relative paths. For example, each raw URL has the form `https://raw.githubusercontent.com/anthropics/skills/<commit>/skills/skill-creator/<relative-path>`. Preparation makes no network requests and fails on missing or changed files. Local component hashes are checked too.

From the repository root, using the normal development environment:

```sh
.venv/bin/python evals/experiments/2026-12-09-skill-authoring/prepare.py --upstream dist/skill-authoring-upstream --output dist/skill-authoring-pilot
```

Choose a new output directory under ignored `dist/`, or outside the checkout, for each preparation so upstream copies stay outside this repository's Markdown checks. The command stages three separate instruction bundles and writes three JSONL files with three tasks each. The baseline and composition retain their original creator name; the prototype retains write-skills. Both baseline conditions carry the complete upstream resource tree, and composition adds the frozen writing resources without replacing any baseline file. The export explicitly delivers each entrypoint and all Markdown references; other resources remain available in the staged bundle. This is not progressive-loading evidence.

The [prepare adapter](prepare.py) uses the existing [engineering harness](../../engineering.py) to construct prompts, bind task/instruction hashes, and retain review semantics. Once actual responses exist, `harness(output_path, condition)` returns that same engine and the matching cases for `engine.score(cases, responses, reviews, "skill")`. Do not mix conditions or apply another condition's hashes. Preserve preparation inputs and stage hashes with the run record before execution; edited helper scripts also change the supplied bundle even when instruction text is unchanged.

## Proposed execution, pending approval

Use one explicitly selected model/runtime and fresh isolated sessions for each task/condition. Hold task inputs, tool permissions, validation access, settings, and output limits constant. Randomize condition order per case and retain the realized order. The shared runtime policy allows only task-local file work and appropriate local validation; it forbids nested agent/model launches, network services, payment operations, or package installation. Do not execute upstream benchmark/provider scripts as a side effect of following the baseline.

Deliver the complete exported instructions and task input, not a tool preview that may truncate them. Retain the supplied payload hashes, effective context limits, and runtime usage; raw file retention alone does not establish effective delivery. Stop and retain an incomplete trial when full delivery cannot be confirmed.

Use a clean agent profile without implicitly loaded authoring/writing skills or user-specific instructions. Record any unavoidable host instructions and keep them constant. Preserve generator self-disclosures in the raw outputs and report their effect on review blinding rather than silently editing them out.

The proposed maximum is nine authoring executions and three blinded review contexts, one comparison per case, with no automatic retries. Use at most 32,000 input tokens per call, 4,096 output tokens per authoring call, 2,048 output tokens per review, and five minutes per call. The aggregate ceilings are 384,000 input tokens and 43,008 output tokens. These are upper bounds, not expected consumption or an authorized spend. Model, runtime, monetary ceiling, and execution approval remain unresolved.

Give reviewers the task, raw inputs, artifacts, and criteria without generator identities, instruction conditions, timing, length statistics, or the author's intended outcome. Include each case's negative control under an opaque label and retain the blinding map outside reviewer input. The reviewer must cite specific evidence for every criterion. Stop scoring if calibration fails or input is truncated; retain the failed review. A single reviewer per case is an exploratory limitation and needs human adjudication for consequential disagreements.

Compare paired contract outcomes first, then grounded quality findings, unnecessary changes, and measured consumption. Preserve ties and inconclusive outcomes. If composition performs equally well, prefer it unless the independent recipe demonstrates another observed benefit. Promote the prototype into the installable collection only after reviewing the comparison; a prepared PR or passing CI does not establish that it is better.

## Completed preparation checks

The exporter tests use synthetic baseline files to check pairing, source freshness, resource collision rejection, confinement, preservation of existing packets, and unreviewed-score behavior. They make no provider calls and do not test model skill-authoring ability. Full upstream preparation is a separate offline check using the exact eighteen downloaded files. No results table, fabricated trial, or zero-valued behavioral score is supplied before execution.
