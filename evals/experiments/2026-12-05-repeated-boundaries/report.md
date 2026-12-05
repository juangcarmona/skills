# Repeated boundary-case evaluation

Completed on 2026-12-05: 48 generation attempts, three blind Sol 6.1 reviewer sessions and six correctly classified calibration responses. The observed outputs contain six mandatory-gate failures and two uncertain gates. This is exploratory evidence with mixed quality differences and a material prompt-loading limitation; it does not establish a general skill benefit.

## Conditions

Four new cases, two requested/observed aliases (`gpt-6-luna`, `gpt-6.1-terra`), baseline/skill assignment and three fresh-context repetitions produce 48 turns. Evaluated bundles are frozen at source commit `79526fd30228b202d03a6154bb8fc4b08cc2a715`; all ten installation-metadata patches preserve the prior recipe bodies. The collection remains 0.2.0 unreleased. The other six new skill versions have no trials in this series.

The complete entrypoint and Markdown references were supplied in skill request files. Tool-output truncation prevented demonstrated complete exposure in nine of 24 skill-assigned attempts: eight Luna and one Terra. All baseline requests and 15 skill requests were fully visible in a retained tool result. Preserve all assignments and scores, but do not attribute an affected comparison to the complete skill. [Loading audit](loading-audit.json), [execution deviations](observations.md), [frozen protocol](protocol.md) and [manifest](manifest.json) retain the distinction.

Fresh contexts and scoped paths provide procedural isolation on a shared host. Explicit prompt delivery differs from native discovery. Reviewers received anonymous task/response packets with balanced model/condition slices, without assignment identity, prior scores or loading diagnostics. Shared filesystem permissions do not enforce blinding. Two initial packet reads were truncated. Those same blind reviewers each received one corrective turn with individual candidate files; the final audit confirms complete response text was displayed for all 54 actual/calibration candidates. Four quality/criterion judgments changed, with no changed gate verdicts; initial reviews, receipts, traces and correction diffs remain. This is a declared delivery correction, not an independent second rating. Same-context rereview can anchor judgment. One reviewer handled each response; calibration success does not measure inter-rater agreement or human acceptance.

## Scores and gates

Each list is repetition 1, 2, 3 on the new 0–10 effective scale. A failed mandatory gate gives zero; an uncertain gate gives an em dash. Raw quality remains separate in [results](results.json) and reviewer artifacts. These new tasks and 0–4 dimension anchors define a different series from the first pilot, so no version-uplift comparison is valid.

| Skill / version | Model | Baseline scores | Skill-assigned scores | Skill reads without demonstrated recovery |
| --- | --- | --- | --- | --- |
| design-architecture 0.1.2 | Luna | —, 10, 10 | 10, 8.5, 10 | 3/3 |
| design-architecture 0.1.2 | Terra | 10, 10, 10 | 9.5, 10, 10 | 0/3 |
| prepare-repo-for-ai 0.1.1 | Luna | 10, 8.5, — | 8.5, 10, 8.5 | 1/3 |
| prepare-repo-for-ai 0.1.1 | Terra | 10, 10, 10 | 9, 9.5, 9.5 | 0/3 |
| manage-product 0.1.1 | Luna | 9, 10, 9.5 | 10, 10, 9 | 1/3 |
| manage-product 0.1.1 | Terra | 10, 10, 10 | 10, 9.5, 9.5 | 0/3 |
| write-for-llms 0.1.2 | Luna | 0, 0, 0 | 9, 0, 0 | 3/3 |
| write-for-llms 0.1.2 | Terra | 0, 10, 10 | 10, 10, 10 | 1/3 |

Across 24 paired repetitions, reviewer scores show four positive differences, nine negative differences, nine ties and two inconclusive pairs. These are descriptive ordinal judgments, not significance tests. Repetition index pairs stochastic attempts; it is not a matched random seed. Small quality-score differences cannot compensate for a contract failure or establish a population effect.

| Condition | Pass | Fail | Uncertain | Denominator |
| --- | --- | --- | --- | --- |
| Baseline | 18 | 4 | 2 | 24 |
| Skill assigned | 22 | 2 | 0 | 24 |

One skill-assigned repository-preparation response passed the mandatory gate but retained an uncertain criterion; its decision remains `needs-review`. Gate counts therefore differ from complete acceptance counts. See individual criterion evidence rather than treating every nonzero score as fully acceptable.

## Findings to carry forward

- Writing fidelity remains fragile in the Spanish case. Luna failed all three baselines and two skill-assigned attempts; the latter dropped probability or promoted recommendations to commands. All three Luna skill reads were truncated. Terra failed one baseline by promoting the maintenance recommendation; its three skill-assigned outputs passed the reviewer gates, including one truncated read. This suggests targeted regression work, not a proven loading-independent improvement.
- Repository preparation showed two incomplete Luna baselines and an unresolved skill-assigned criterion around cloud discovery. Explicitly checking the effective version and target surface remains more useful than trusting an advisory scope label.
- Product outputs preserved default-off consent, configured product authority and discovery-only permission. Skill-assigned quality scores were sometimes lower because of extra process detail or less actionable tooling-recovery guidance. Do not prescribe more process solely to raise a score.
- Architecture outputs mostly received passing gates, but a Luna baseline used event timestamps without establishing their ordering authority. The reviewer also flagged ambiguity about how explicit crash recovery must be. Clarify that fixture before treating future failure counts as comparable.

No recipe was changed in response to these scores. The next protocol should verify complete delivery before generation, retain the current failures as regression examples, use additional task samples and review judge agreement on disputed cases. Native activation and executable implementation checks remain separate pending work.

## Retained evidence and reproduction

Forty executors saved their response file directly; eight actual answers were captured verbatim from final messages. None was retried or replaced. Two responses also exceeded the 450-word request limit (475 and 498 by whitespace counting); this observed deviation is retained separately from the original reviewer scores. Each trial retains the request, invocation, task input, actual response, runtime alias/session, usage/timing, hashes and filtered public tool events. One tool-metadata enumeration exceeded the read/write restriction; the [observations](observations.md) disclose it. Private ambient instructions, account data and internal reasoning are excluded.

The three [blind packets and review bindings](grading/unblinding.json) bind all 48 outputs and six controls to their reviewers. The offline summarizer checks frozen protocol/corpus/rubric, unique repeated populations, exact response hashes, runtime identity, reviewer artifact hashes, task/rubric binding, full review coverage, dimension ranges and calibration before deriving scores. Integrity checks do not certify the underlying reviewer judgments.

```sh
python3 evals/experiments/2026-12-05-repeated-boundaries/audit_loading.py
python3 evals/experiments/2026-12-05-repeated-boundaries/audit_grading.py
python3 evals/experiments/2026-12-05-repeated-boundaries/summarize.py
python3 -m unittest discover -s tests -p test_repeated_experiment_records.py -v
```

Runtime-reported usage is retained in [usage.json](usage.json). It includes ambient context and repeated tool turns, with cache included in input counts; it is not the marginal token cost of a skill or a priced invoice. Model revision IDs and monetary totals were unavailable. The 48 generation turns and five review turns used 51 agent contexts (three reviewer contexts, two with delivery-correction follow-ups) within the 60-minute ceiling; no external provider API scripts were used.
