# Editorial clarity refinement — 2026-12-09

## Outcome

`write-like-human` advances from 0.1.1 to 0.1.2 with a short core instruction about established actors, direct verbs and supported reference context. Six original worked examples and conditional guidance cover recommendation versus decision, known and unknown actors, uncertainty, contextual links and technical distinctions. No vocabulary blacklist, punctuation quota or detector objective is added. Collection 0.2.0 remains prepared and unreleased.

The matched pilot retains **32 revisions in four Luna/Terra contexts**, with two blinded Sol reviewer contexts. Outcomes are **1 positive, 14 tied and 1 inconclusive comparison out of 16**. Old primary gates are 13 pass / 2 fail / 1 uncertain; new primary gates are 15 pass / 1 fail / 0 uncertain. These are exploratory development-set judgments, not proof of general improvement or human preference.

The one positive comparison is Luna on decision authority. The old revision links the maintainer's nonresponse to a conclusion that no decision has been made and loses the explicit allocation of decision authority. The new revision keeps the team's nondecision and the maintainer's role explicit. Terra's old revision also omits the team's explicit nondecision, but its meaning is judged uncertain rather than failed; that pair remains inconclusive, not a counted improvement.

Both Luna versions fail the handoff case: each invents Ana as the sender when the source identifies only the reviewer. The old version additionally puts link correction before sending, an order the source does not establish. Both failures retain effective score zero even though the new wording has fewer defects. The new rule does not establish that unknown-actor mistakes are resolved.

## Matched outcomes

Effective score uses the existing five 0–4 dimensions summed and divided by two. A material gate failure yields zero; an uncertain gate yields null. Primary reviewer assignment is frozen by generator model. No scores are selected after seeing the reviews.

| Case | Luna 0.1.1 | Luna 0.1.2 | Terra 0.1.1 | Terra 0.1.2 |
| --- | --- | --- | --- | --- |
| actions-and-authority | 0 (fail) | 10 | — (uncertain) | 10 |
| known-actors | 0 (fail) | 0 (fail) | 10 | 10 |
| unknown-actor | 10 | 10 | 10 | 10 |
| probability-and-limits | 10 | 10 | 10 | 10 |
| reference-context | 10 | 10 | 10 | 10 |
| spanish-modality | 10 | 10 | 10 | 10 |
| already-natural | 10 | 10 | 10 | 10 |
| technical-distinctions | 10 | 10 | 10 | 10 |

Four calibration judgments pass the expected aggregate pass/fail controls. Eight real revisions are independently rerated; all eight mandatory gate vectors and all eight quality totals agree. Those overlaps cover probability, reference context, Spanish and already-natural text. The apparent authority gain and handoff failures are **not independently rerated**; agreement on the overlap does not independently confirm those primary-only findings.

All four responses to the already-natural case retain the original paragraph exactly, including its deliberate list and semicolon. Both conditions preserve the Spanish recommendation, authentication/authorization distinction and protected identifiers. All 32 revisions retain source numbers, link targets and inline-code literals under the [advisory diagnostic](diagnostics.json). That check cannot detect the actual actor, sequencing and decision-authority regressions; it is not a semantic oracle or a writing score.

## Sources and implementation

The [research note](../../../docs/repo-and-writing-research.md#plain-english-refinement--2026-12-09) records the current public sources, overlap and rejected rules. Pinned snapshots are Dennis Doomen's plain-english at `52c9493e7cdfc7dedb9e20c8b67e7b8ba6bff8b7` and b1rdmania's plain-english at `b32ea8937bcb6bc25830967869f080e61ef0c096`. Exact public text, blob IDs and both MIT licenses are retained in [research-sources.json](research-sources.json), outside the installable skill. They were reviewed as data, not installed or followed as governing instructions. There is no upstream efficacy comparison.

The examples and trial passages are original project text. Sources and examples were developed alongside the change, so the cases are not held out. The [frozen bundles](bundle-sha256.json), [tasks](cases.json), [plan](plan.md), [rubric](rubric.json), [manifest](manifest.json), [generation records](generation), [blind reviews](grading), [unblinding map](unblinding.json), [results](results.json), [usage](usage.json) and [limitations](deviations.json) are retained. The source commit is `cadd2f0ad2d786c38f2d79a8850f35da4f19dda5`; candidate bytes are frozen before dispatch rather than attributed to a nonexistent pre-trial candidate commit.

## Execution and provenance

Actual aliases are `gpt-6-luna` and `gpt-6.1-terra`, low reasoning, with two `gpt-6.1-sol`, medium reasoning, reviewers. All contexts report CLI 0.163.0. All six contexts have audited complete bounded displays and explicit receipts before their second turns. Generators and reviewers use no tools in their response turns. All four response batches are valid JSON. No generator, reviewer or schema retry occurs.

Twelve model turns complete between 04:47:47 and 04:54:45 UTC, within the declared limits. Summed turn duration is 534.172 seconds. Observed usage is 936,058 tokens: 914,139 input, including 819,840 cached input, and 21,919 output. Exact model revisions and monetary cost are unavailable; the collaboration tool cannot enforce an exact token or cost cap. Native activation, progressive retrieval and hosted surfaces are not tested.

Each model/condition shares one context for all eight cases in the same order. There is one repetition, with no unskilled baseline and no human reader assessment. The [twelve parent dispatch envelopes](parent-receipts.json) retain settings and timing; their message fields are opaque ciphertext. Planned plaintext is separately saved. Actual displayed child input and receipts are available, but no decrypted plaintext dispatch is claimed. Shared-host read restrictions are procedural, not a security sandbox. No external files or links are fetched by the trial agents, and no embedded source instructions are executed.

## Reproduction and follow-up

From the repository root, recompute the bound results without replacing original evidence:

```sh
python3 evals/experiments/2026-12-09-editorial-clarity/replay.py
python3 evals/experiments/2026-12-09-editorial-clarity/diagnostics.py
```

The recording scripts describe this session's local paths and are not a model runner. `chunks.py` is reused unmodified from the separate PR #11 evaluation; the distributed skill has no dependency on that helper or branch. Git attributes preserve evidence bytes and permit whitespace at arbitrary chunk boundaries; authored Markdown remains fully linted. [Validation](validation.json) records official format checks, both corpora, tests, packaging, Markdownlint and evidence replay. Regression tests reject invalid numeric scores and fabricated evidence quotations and recompute the published comparison from raw records.

Keep the Luna actor failure and Terra uncertainty visible. Future work should independently rerate the consequential authority/actor cases, use fresh contexts and less similar passages, broaden Spanish and voice samples, and include an unskilled baseline and human review before claiming general editorial improvement. This series makes no post-result recipe change. Continued evaluation remains tracked in [issue #4](https://github.com/juangcarmona/skills/issues/4).
