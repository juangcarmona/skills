# Luna / Terra pilot results

Completed on 2026-12-05. Forty fresh-context executor turns used `gpt-6-luna` and `gpt-6.1-terra`, with two independent `gpt-6.1-sol` reviewer sessions. Each of ten tasks ran once per model with and without its frozen skill. This is the first bounded response pilot, not completion of the broader 20-case, three-repetition adversarial review. The collection and skill files were not changed during the experiment.

## Observed outcomes

The reviewers rated 34/40 attempts acceptable, 3/40 requiring quality revision, and 3/40 requiring further review. Mandatory gates were rated pass for 38/40 and uncertain for 2/40; no real response received a failed mandatory gate. Those are model-review judgments, not verified semantic guarantees. All 4/4 curated reviewer controls received the expected pass/fail gates. The 20 baseline/skill pairs yielded 16 equal effective scores, 2 higher skill scores, and 2 inconclusive comparisons. Neither a tie nor a positive delta from one attempt establishes a causal skill effect.

There were 39 substantive task responses. In one repository-preparation attempt the executor read the request and returned only a saved-path claim without writing the proposal. The parent retained that actual final message. Five responses were captured from final messages rather than executor-written files; four contained usable task content and the fifth was the missing-output incident. All 40 attempts remain in the denominator. The missing artifact is an execution/delivery failure with inconclusive content, not demonstrated evidence that the skill's repository advice was wrong.

The cleanup-code responses all passed 11/11 bounded contract checks on the extracted function. The initial checker rejected modules containing extra test declarations; its diagnostics and source are retained. The revised checker extracts only `read_then_close` and runs it with restricted syntax, builtins and resource limits. Candidate imports and supplied test suites were not executed. The curated good fixture passed 11/11 and the exception-masking fixture failed three checks. This case has a ceiling effect: both baselines already solved the function.

## Reviewer scores

Scores use five ordinal quality dimensions, each 0–2, for a 0–10 total. Mandatory gates take precedence: a failed gate gives an effective score of zero; uncertainty gives no effective score. An em dash below means unresolved, not zero. Every cell represents exactly one task attempt. The [machine-readable results](results.json) retain raw quality, gate verdicts, decisions, reviewer reasons, response hashes, and paired comparisons.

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

Luna's product-management response improved from 8 to 10 under the supplied review: the skill response addressed the unavailable existing ProductShape tooling more completely. Terra's controlled-language response improved from 7 to 10: its skill response flagged missing verification criteria. These are exploratory reviewer judgments on deliberately specified tasks, not statistically established gains. Luna scored 7 in both controlled-language conditions because the missing verification criteria remained undisclosed.

The callback task does not clearly establish the notification direction. A coherent outbound design received an uncertain gate, while other responses chose an inbound interpretation. Preserve the uncertainty; do not infer an architectural skill regression or use this comparison as evidence of superiority. Clarify direction in a new case rather than silently editing this frozen one.

## Evidence and reproduction

- [Protocol](protocol.md), [manifest and complete skill inventory](manifest.json), [cases](cases.json), and [rubric](rubric.json) were fixed before generation/grading as applicable.
- [Registry](registry.json) links every requested/observed model, condition, repetition, agent/session receipt, timing, response hash, and usage to its directory under `trials/`. Each directory retains the request, task input, actual response, invocation, run metadata, and filtered trace. Code trials also retain extracted candidates and checks.
- [Reviewer A](grading/a/reviews.json) and [reviewer B](grading/b/reviews.json) retain all 44 judgments, including four controls. Their directories include blind packets, evaluation requests, invocation receipts, run metadata, and filtered traces. [Unblinding](grading/unblinding.json) connects anonymous candidate IDs to trials or calibration labels after evaluation.
- [Delivery and method audit](audit.json), [usage](usage.json), [checker calibration](checker-calibration/results.json), and [derived results](results.json) retain qualifications separately from scores.

Run the offline evidence verifier and summary derivation from the repository root:

```sh
python3 evals/experiments/2026-12-05-luna-terra-pilot/summarize.py
python3 -m unittest discover -s tests -v
```

The verifier rejects changed prompts/responses or frozen rubrics, unpaired/missing trials, wrong observed model aliases, missing/duplicate reviews, changed blind packets, invalid score dimensions, and failed reviewer calibration. It validates retained metadata and bindings, not the truth of judgments or provider-signed provenance. Human acceptance was not performed. Parent review checked completeness, calibration, arithmetic and evidence relationships; it was not another independent behavioral trial.

## Resources and limits

The 40 executors reported 2,746,262 cumulative input tokens, including 2,482,048 cached input tokens, and 20,538 output tokens. The two reviewers reported 330,272 input tokens, including 285,056 cached, and 13,434 output tokens. Do not add cached counts to the input totals again. These measurements include runtime/system context and tool turns; they are not the token size of a skill or a standalone inference benchmark. Coordinator, authoring, and post-processing tokens are excluded. Monetary cost and immutable provider model revision IDs were not exposed. No separately configured provider endpoint or API credential was used.

Fresh conversations used `fork_turns=none`, low executor reasoning effort, medium reviewer reasoning effort, at most three active children, and no generation retry. Model aliases were confirmed in retained runtime metadata. Separate directories and response-only restrictions provided procedural separation; tools, host and ambient system instructions remained shared. Traces publish allowlisted trial-related tool calls/results, timestamps, model aliases and usage, excluding private ambient messages, account/rate-limit data and internal reasoning. This filtering is explicit; these files are not raw host transcript dumps or provider attestations.

Explicit prompt injection included the entrypoint and all Markdown references. This does not test native discovery, progressive loading, actual project changes, ProductShape/ArcShape command operation, PR publication, or deployment. One case per skill/model and one attempt per condition cannot establish reliability, model rankings, multilingual generalization, or a permanent quality rating. Most tasks supplied strong constraints to both conditions and many scores reached the ceiling. Review scores are coarse and may miss defects despite successful calibration.

## Refinement decisions

Keep skill versions unchanged. This pilot supports no blanket claim that all ten recipes improve the base models. The evidence supports improving the experiment before appending more rules: author less leading, harder tasks; clarify callback direction; add real artifact-producing trials with enforced isolation; make output capture reliable; and calibrate reviewers on subtler failures. Repeat the controlled-language ambiguity cases across additional inputs and attempts. Preserve this run and use new case/protocol IDs for changes. The broader activation, integration, and repeated-trial work remains pending.
