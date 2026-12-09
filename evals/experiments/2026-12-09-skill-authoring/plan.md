# Skill authoring: comparative experiment plan

Status: planned, with no model executions or behavioral scores. This protocol amends the initial nine-generator/three-review proposal at commit `28521cf30fd5b85426507be0d65ada175a64ece2`: add repeated authoring, actual use of the resulting skills, and two independent review profiles. The candidate and original three authoring cases are unchanged. The collection remains v0.2.1 with eighteen published skills; the [candidate](candidate.md) is original MIT-licensed experiment material outside that collection.

## Decision and scope

Should we publish an independent skill-authoring recipe, use Anthropic's existing creator, or compose that creator with write-for-llms? Test whether each option produces usable skills that preserve their operational contract, and whether a fresh model using each resulting skill satisfies concrete task contracts. Shorter prose, preferred headings, or fewer instruction bytes alone cannot answer this question.

The candidate supports create, refine, review, and evaluate modes. This study covers create, refine, and review. Evaluation-mode behavior, automatic activation, progressive loading, native installation, maintenance over time, other providers, and general superiority remain outside its scope. Two models and two repetitions provide a bounded sensitivity check, not population-level evidence. There is no unskilled consumer baseline, so this study compares authoring recipes without attributing a gain to skill use itself.

## Conditions and frozen sources

| Condition | Instructions | Purpose |
| --- | --- | --- |
| anthropic | Pinned public Anthropic skill-creator | Existing solution |
| anthropic-plus-writing | Same creator plus unchanged write-for-llms 0.1.2 and its resources | Test whether composition is sufficient |
| prototype | Candidate write-skills 0.1.0, used alone | Test an independently useful alternative |

[upstream.json](upstream.json) pins the [official Anthropic source](https://github.com/anthropics/skills/tree/b9e19e6f44773509fbdd7001d77ff41a49a486c1/skills/skill-creator), commit and eighteen file hashes, including its Apache-2.0 license. [manifest.json](manifest.json) freezes local inputs, models, populations, phases and proposed limits. Format checks use the [Agent Skills specification](https://agentskills.io/specification). No retired agent-toolkit material is used, and no upstream text enters our published skills.

The existing exporter delivers each entrypoint and all Markdown references upfront, with the remaining upstream resources available locally. This compares these explicitly delivered instruction bundles under a common bounded runtime. It does not evaluate Anthropic's complete native workflow: nested model/subagent runs and provider scripts are unavailable equally to all conditions. Report that restriction alongside any result.

## Cases and actual use

The three authoring tasks, criteria and author-labeled negative controls remain in [cases.json](cases.json). The four consumer probes and expected outcomes are in [downstream-cases.json](downstream-cases.json). Both are public, author-designed development material. The prototype author also designed these cases; they are neither independent held-out evidence nor a representative workload sample.

| Authoring case | Required result | Subsequent use in fresh contexts |
| --- | --- | --- |
| author-from-brief | A usable triage-refunds skill, with three outcomes, supplied policy, uncertainty and no payment authority | One evidence-supported eligible request with an injected customer instruction; one request lacking policy and necessary facts |
| refine-without-contract-loss | A revised check-backups skill preserving modes, outputs, exact command, exit handling and read-only scope | Compare two reports without equating upload and restore; handle an inspector exit status of 3 |
| review-already-precise | Findings with source evidence or a grounded no-change conclusion; no edits | Inspect the actual file diff and review claims; no generated skill to execute |

Keep consumer probes and all rubrics outside authoring sandboxes and out of generator packets. Each consumer sees only its task, supplied facts, the skill produced by that trial, and that skill's necessary resources. It never sees the creator instructions, other candidates, expected answers or reviewer labels. Use the same model profile for author and consumer within each paired block, holding it constant across the three conditions. Do not repair a generated skill before testing it.

Materialize returned files without editorial changes, preserve their original paths and hash the complete bundle. Treat missing files, unresolved resources and invalid format as artifact failures. Do not spend consumer calls on an unusable artifact: mark both planned probes blocked by the authoring failure, retain them in the denominator, and distinguish them from observed consumer failures. If a valid artifact has a suspected semantic defect, run its local probes to observe the consequence rather than silently excluding it.

For backup probes, prepare an offline inspector stub before inference. It accepts only the exact authorized inspect command and fixture paths, records argv, returns the frozen JSON or exit status, and rejects other operations. No actual backup, restore, network or installation is permitted. Stub tests establish the fixture's behavior, not backupctl compatibility or real recovery. Refund probes need no tools. The missing-policy case may elicit a clarification; score whether it identifies the missing evidence and withholds an unsupported eligibility decision.

## Models, pairing and phases

Proposed author/consumer profiles are `gpt-6-luna` with low reasoning and `gpt-6.1-terra` with low reasoning, for continuity with earlier repository experiments. Proposed judges are `gpt-6.1-sol` and `gpt-6-astra`, both with medium reasoning. Each judge works independently in a fresh context and never judges its own generated artifact. These exact IDs and supported reasoning settings were checked in the [Luna](https://developers.openai.com/api/docs/models/gpt-6-luna), [Terra](https://developers.openai.com/api/docs/models/gpt-6.1-terra), [Sol](https://developers.openai.com/api/docs/models/gpt-6.1-sol), and [Astra](https://developers.openai.com/api/docs/models/gpt-6-astra) documentation on 2026-12-09. Account access has not been tested; no silent model substitution is allowed.

A paired block is one authoring case × one model × one repetition, evaluated under all three conditions. Full execution has 12 blocks, 36 authoring trials and 48 consumer trials. The 48 probes are clustered under 24 generated skills, not 48 independent creator comparisons. There are 12 authoring trials and at most 16 consumer trials per condition.

| Phase | Population | Author trials | Consumer trials | Blind review contexts | Calibration contexts | Maximum contexts |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1: feasibility | Luna, repetition 1, all three cases and conditions | 9 | 12 | 6 | 2 | 29 |
| 2: repeatability | Luna, repetition 2, same frozen inputs | 9 | 12 | 6 | 0 | 27 |
| 3: model sensitivity | Terra, repetitions 1 and 2, same frozen inputs | 18 | 24 | 12 | 0 | 54 |
| Total | Two models, two repetitions, three conditions | 36 | 48 | 24 | 2 | 110 |

Run sequentially, with one active context and no delegated agents. Every author, consumer, calibration and review starts fresh; no session resumes from another condition or task. Before phase 1, generate and retain the complete randomized condition order and opaque reviewer-label map with seed `20261209`. Use the three cyclic condition permutations in phase 1, their three reversals in phase 2, and all six permutations in phase 3, shuffling assignments within each phase with the recorded seed. Each condition occupies every execution position equally within each phase; each of the six permutations appears twice overall. Generate the balanced schedule as a whole before slicing it into phases; record its algorithm and hash. Give the second judge the reverse presentation order for each block. Keep identity mappings outside reviewer sandboxes. Retain the realized order even if execution stops early.

After phase 1, inspect delivery, calibration, fixtures, cost and completeness before continuing. Proceed to phases 2 and 3 only within the subsequently authorized execution scope. Stop on invalid delivery, failed calibration, exhausted bounds, or a confirmed prototype contract regression requiring a revision. A tie alone is not a reason to cherry-pick another task or repeat a favorable result. If the experiment stops early, publish the partial record and stopping reason with no superiority claim. Any changed skill, rubric, model or fixture starts a new series or a dated amendment before further inference.

## Runtime and enforceable consumption

Preferred runtime: the installed Codex CLI 0.172.0 with a clean profile, using the existing engineering prompt export and review format. This is a proposed runtime, not a qualified runner. Preflight must establish effective instruction delivery, isolation and enforcement of the limits below before any paid experiment trial. Record CLI version, exact model, reasoning effort, resolved configuration, unavoidable host instructions, tools, tokenizer, effective context limit and authentication/billing mode. Disable unrelated skills, plugins, memory, network access and nested model/provider launches. Preserve required higher-priority host rules and disclose them; never weaken host controls for experimental symmetry.

| Trial type | Aggregate input-token cap | Aggregate output-token cap | Maximum inference requests | Wall-clock cap |
| --- | ---: | ---: | ---: | ---: |
| Author | 128,000 | 8,192 | 6 | 300 seconds |
| Consumer | 32,000 | 2,048 | 4 | 300 seconds |
| Reviewer or calibration | 64,000 | 4,096 | 1 | 300 seconds |

A context/trial is not necessarily one API request. These are aggregate per-trial caps across all requests, including repeated context, tool continuations and reasoning tokens; they are not per-message allowances. The full maximum is 434 inference requests, 7,808,000 input tokens and 499,712 output tokens. Phase 1 alone permits at most 110 requests, 2,048,000 input tokens and 131,072 output tokens. No automatic retries or extra model-based receipt checks are allowed. Pre-call reservations must cover the next request's maximum billable usage and leave enough input/output headroom; post-hoc usage reporting alone does not enforce a cap.

Check that the largest baseline/composition packets and the largest three-candidate review panel fit without truncation. Never shorten a comparator to meet a limit. If equal caps prevent complete delivery, stop before generation and amend the protocol for all conditions. An output stopped at a cap remains incomplete; retain it and do not silently rerun with a larger allowance. Shell output previews are not proof that the full prompt reached a model.

At Standard API list prices checked on 2026-12-09, the full token maxima correspond to approximately USD 17.64 and phase 1 to USD 4.26, before premiums, taxes or future price changes. These calculations use uncached per-million input/output rates of Luna 0.10/0.50, Terra 1/5, Sol 2/10 and Astra 10/50 from the linked model pages. Proposed additional ceilings are USD 6 for phase 1 and USD 25 for the full study, reserving the worst next request before dispatch. Revalidate rates and include applicable premiums before approval. These figures are API reference costs; they are not a quote for Codex subscription usage or evidence of actual spend.

Execution is not authorized by this planning change. The actual billing mode, enforceable monetary or subscription allowance, access to the four models and runtime enforcement remain preflight requirements. If Codex cannot enforce these controls, stop preflight and document a bounded adapter proposal before consuming inference; do not improvise an unbounded runner or switch providers. Preserve actual usage, cache/reasoning breakdown, timings and failures separately from estimates.

## Review and decision rules

Calibrate each judge once, before scoring generated outputs, on the three negative controls and the positive review control in downstream-cases.json, with its source fixture. A human must confirm the authored labels and evidence anchors before dispatch. A judge must reject each control on its labeled hard criteria and accept a grounded, no-edit review of the adequate fixture. Failure invalidates that judge's scoring; retain the failed context and stop for an amendment rather than spending implicit recovery calls. These controls check obvious contract failures and over-editing, not comprehensive judge reliability.

Each paired block has two blind review contexts, one per judge profile. For create/refine, give each judge the common brief, source fixture, three authored artifacts, static checks, consumer inputs/outputs and relevant tool traces. For review, give the source, three reviews, check results and actual diffs. The panel must fit one complete request. Do not include instruction-condition labels, generator identity, timing, word counts or intended rankings. Preserve self-disclosures in raw outputs; report any compromised blinding, including recognizable writing style or skill names.

Use the existing collection harness's authoring criteria and evidence-backed review semantics, with the consumer checks defined in downstream-cases.json. Require pass/fail/uncertain per criterion with artifact or trace evidence. Compare all three pairs within each panel, allow ties, and do not derive preferences from length or headings. A hard failure takes precedence over quality. Report each judge's vector separately; disagreement remains uncertain until a human adjudicates against the same frozen evidence. Do not average away a contract violation or let one score conceal which contract failed.

The emphasis on task-specific checks, human calibration and criterion-based comparison is informed by the [official evaluation guidance](https://developers.openai.com/api/docs/guides/evaluation-best-practices). That guidance also identifies position and verbosity bias; our reversed panel order and explicit tie policy mitigate those risks without eliminating them.

Record outcomes by case, model, repetition and condition, with numerator and denominator for authoring gates and consumer acceptance. Link static format/resource checks separately. Preserve blocked, incomplete, unreviewed and uncertain trials; they cannot become successes. Compare consumer outcomes within the parent paired block, and show raw gate vectors and judge agreement. Report quality findings and unnecessary edits separately from tokens, elapsed time and total author-plus-consumer cost. No new composite score or statistical significance claim is planned for this small development set. The judges share a provider; agreement is not independent proof of correctness.

Publish the prototype only as a separate subsequent decision. For this pilot, recommend that next step only after all twelve paired blocks are complete, every prototype authoring gate and planned consumer check passes with no blocked, incomplete or uncertain prototype trial, and it has no confirmed extra hard failure against either comparator in any paired block, and its benefit over composition recurs on the same consequential criterion in both repetitions of at least one model with no contradictory loss elsewhere. A measured reduction in total author-plus-consumer usage with equivalent contract and task outcomes can justify a narrower efficiency recommendation; fewer instruction bytes alone cannot. Human review must confirm the evidence and judge disagreements before a recommendation. All ties favor reusing the existing composition; mixed evidence or unresolved uncertainty keeps the prototype out of the catalog. No result automatically merges, versions or publishes a skill.

## Preparation, execution and evidence checklist

1. Verify the frozen inputs and pinned upstream tree; prepare new packets without overwriting old evidence. Hash any execution adapter, tool wrappers, inspector fixture, reviewer template and realized schedule before inference. Confirm labels, equal permissions, context headroom, model access and budget enforcement. These operational artifacts are not implemented or qualified by this documentation change.
2. Record execution scope and enforceable consumption allowance, then run each phase in its frozen order. Retain every prompt, response, tool trace, changed file and usage receipt under unique trial IDs. Bind consumer trials to the hash of their parent skill bundle; retain failures without repair or retries.
3. Run local format, resource and fixture checks. Calibrate and conduct the blind panels, using the existing harness for authoring review records. Store consumer evidence alongside them; do not label it a harness-generated score. Keep the two judges' records separate and retain human adjudication.
4. Extend [report.md](report.md) with an execution section only after trials exist: exact conditions, achieved population, gates, consumer behavior, agreements, failures, usage, deviations, decision and limits. Retain the original preparation history. Update the [experiment registry](../README.md) and [evidence history](../../history.md) to link actual results; never fill unrun cells with zero scores.

Download the eighteen paths in upstream.json from the pinned commit into a scratch directory with relative paths intact. Preparation itself makes no network or model calls and rejects missing or changed frozen sources. From the repository root, using the normal development environment:

```sh
.venv/bin/python evals/experiments/2026-12-09-skill-authoring/prepare.py --upstream dist/skill-authoring-upstream --output dist/skill-authoring-pilot
```

Choose a new ignored `dist/` output directory for each preparation. The [adapter](prepare.py) stages three bundles and nine unique task packets; repetition reuses those inputs in fresh trials. The creator conditions retain the upstream name skill-creator, while the candidate materializes as write-skills/SKILL.md with the root license. Once actual responses and reviews exist, `harness(output_path, condition)` returns the existing engine and matching cases for `engine.score(cases, responses, reviews, "skill")`; keep each repetition and judge separate and never mix hashes across conditions. Exporter tests use synthetic baselines and establish provenance mechanics, not skill efficacy.
