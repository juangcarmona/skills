# Targeted skill refinements — 2026-12-06

## Scope and reproducibility

This matched response experiment evaluates plan-quality, propose-code-security-guardrails and review-code-security 0.1.0 against 0.1.1. The source commits are `7b406d57e3f4fdcae0090886e80db696ffa82d78` and `6979076a455f70986535aac194b821d5a16a1baf`. It follows reproduced findings in the [previous experiment](../2026-12-05-coverage-and-artifacts/observations.md); prior records are unchanged. The collection remains prepared 0.2.0, with no release publication.

The [frozen protocol](protocol.md), [cases](cases.json), [complete bundles](bundles.json), [rubric](rubric.json), [manifest](manifest.json), [registry](registry.json), raw `trials/` and `grading/` records retain all 24 generation attempts. Each of three skills has one published regression and one fresh author-designed task, both given to Luna and Terra under old/new conditions: 12 matched pairs, no repetitions and no no-skill baseline. Both versions use the same task and model within each pair. Explicit full-bundle delivery is verified before generation; this is not native activation testing.

Run `python3 evals/experiments/2026-12-06-targeted-refinements/reproduce.py` for frozen public-string path checks, then `python3 evals/experiments/2026-12-06-targeted-refinements/summarize.py` to verify retained hashes, full displayed input, dispatch ordering, exact reviewed answers, bundle/version bindings and derived results. Neither command invokes models or executes generated content. Recording helpers retain the original absolute collection paths for provenance; they are not a portable model runner.

## Refinements and hypotheses

| Skill | Reproduced issue and candidate correction |
| --- | --- |
| plan-quality | Previous plans added disproportionate ceremony while missing focused UI checks. Keep known mandatory policy, avoid invented gates and select text, translation and accessibility checks before broad suites. |
| propose-code-security-guardrails | A scanner proposal can omit repair of the existing vulnerability and behavior-level regression. Separate immediate remediation from recurrence prevention; challenge vulnerable behavior and preserve legitimate use. |
| review-code-security | A traversal example reached a different directory from the claimed target. Calculate exploit paths, distinguish raw prefixes from path components and require attacker mutability before asserting a check/open race. |

Only those instructions and one supporting security reference change. No skill or task was revised after generation began. A new bundle can tie or regress; its score is not inherited from the earlier version.

## Observed results

Outcomes: **1 inconclusive, 1 negative, 6 positive, 4 tie out of 12 pairs**. These are exploratory blind model judgments on six author-selected cases, not a general efficacy estimate. Zero is a failed mandatory gate; an em dash is uncertain or independently disputed evidence and is withheld from paired interpretation. A quality improvement never compensates for a failed meaning, authority or evidence gate.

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

Published regression outcomes: `{"positive": 5, "tie": 1}` over six pairs. Fresh author-designed outcomes: `{"inconclusive": 1, "negative": 1, "positive": 1, "tie": 3}` over six pairs. The [machine-readable results](results.json) retain primary gates, score distributions, per-trial judgments and exact model/version bindings.

Old primary gates: `{"fail": 1, "pass": 10, "uncertain": 1}` out of 12. New primary gates: `{"pass": 12}` out of 12. Effective score distributions, including withheld results, remain separate from those primary counts.

The QA changes improve both published regression pairs and the new Terra case, where the old answer reopened an explicitly completed translation approval. The fresh Luna QA comparison remains inconclusive: the old answer assumed the separate aria-label must stay unchanged, but its text was not supplied. Both independent reviewers mark that meaning uncertain. No disputed gate vector occurs in this batch; the earlier dashboard disagreement remains open.

The fresh Luna guardrail response regresses from 8.5 to 8.0: the new answer adds useful scanner fixtures but does not clearly assign ownership to the trusted maintenance exception. Security review gains 0.5 only on the Terra regression; the Luna regression ties at 7.5 and both fresh prefix cases tie at 10. The refinements therefore do not resolve every observed weakness or demonstrate security-analysis generalization.

## Review integrity and protocol deviation

All 24 generation requests and all four review request displays were audited before their answer turns. Three usable Sol 6.1 reviewer contexts provide 24 primary judgments, six independent reratings and 6/6 correct calibration controls. Gate vectors agree for 6/6 independently rerated answers. Any material disagreement remains unresolved and withholds the affected score; no human adjudication occurred.

The initial third reviewer returned invalid JSON containing a code expression. Its entire raw answer, parse failure, trace, packet and usage remain in `grading/3/`; it is not evaluated as code or silently repaired. A [post-generation recovery amendment](review-recovery.md), frozen before an additional context was dispatched, allowed exactly one fresh review of the identical blinded packet in `grading/4/`. This replaces the unusable slot for scoring and exposes no prior verdicts or version labels. No generator was retried.

This amendment **exceeded the initial three-reviewer/no-retry bound**: actual execution is 24 generator contexts plus four reviewer contexts, 56 turns instead of 54. It is not a clean execution of the original limits. Model execution elapsed 1072.3 seconds against the unchanged 45-minute overall limit; publication and local checks occur later. One rejected malformed dispatch before agent creation is retained in [dispatch incidents](dispatch-incidents.json); it was not an inference attempt.

## Consumption and limits

The [results usage records](results.json) include all 28 contexts, including the failed reviewer. Cached input tokens are a subset of input, not an additional total. Runtime is Codex CLI 0.163.0; observed aliases match requested gpt-6-luna, gpt-6.1-terra and gpt-6.1-sol. Exact model revisions, decoding parameters and monetary cost or enforceable monetary/token caps are unavailable.

Measured generator usage is 1,869,709 input tokens (1,716,864 cached) and 9,599 output tokens. All four reviewer contexts consume 286,916 input tokens (239,488 cached) and 22,235 output tokens. Combined total usage is 2,188,459 tokens; aggregate generation/review turn durations are 322,143/477,265 ms and can overlap. The original reviewer schema failure is included in those totals.

Fresh cases are author-informed, not independently held out. The fresh security case uses the same sibling-prefix mechanism and `acme-private` terminology as the new reference; it is a near-transfer demonstration with overlap, not evidence of novel generalization. The small sample has one attempt per condition and no confidence or reliability claim. Shared tools, ambient instructions and filesystem remain accessible; procedural read/answer separation is not a security sandbox.

These are proposed responses, not completed repository fixes or proof that proposed tests pass. The deterministic path reproduction checks arithmetic only. Native activation, hosted cloud sessions, tool/scope conflict resolution, harder repository workflows, the earlier dashboard ambiguity and Spanish probability preservation remain in [issue #4](https://github.com/juangcarmona/skills/issues/4). Future batches must preserve failures and use new cases and versioned bundles rather than overwrite this record.

## Local validation

The [local validation receipt](validation.json) retains passing official format validation, 60 regression tests, the 42-case writing corpus self-test, the 66-case engineering self-test, packaging, path reproduction, evidence recomputation, Markdownlint and whitespace checks. These establish tooling and record integrity; they do not upgrade model judgments into execution evidence. No historical experiment file was edited.
