# write-for-llms 0.1.1 review

Inspected on 2026-12-02. Baseline: public `main`, commit `1a5696e710fbd85f4713b79c6d95687dc4817b15`, matching the clean local checkout and the `v0.1.0` release. The GitHub connector retrieved the current skill; direct Git inspection confirmed the remote commit. No retired toolkit content was consulted.

## Findings verified before editing

| Finding | Baseline evidence | Focused correction |
| --- | --- | --- |
| WFL-001 | SKILL.md's language section covers consistent terms and technical fidelity but gives no common-word policy or vocabulary examples. | Explicit ordinary/technical vocabulary policy and an illustrative substitution table. |
| WFL-002 | SKILL.md has qualitative length advice; check_text.py defaults to 30 words and has no paragraph target. | 20/25/6/3 defaults, descriptive/procedural selection, structural metrics, and manual noun-cluster review. |
| WFL-003 | Known actors and steps are discussed, but imperative instructions and factual descriptions are not explicitly separated. | Procedural/descriptive rules that preserve modality, capability, shared scope, and concurrency. |
| WFL-004 | evaluate.py checks substrings and numbers, then reports word counts. The rubric mentions clarity, but unchanged complex sources have no separate writing assessment. | Separate writing checks, improvement/retain/review objectives, and evidence-backed verdicts without blending fidelity and readability. |
| WFL-005 | Core SKILL.md has no before/after examples; preservation.md has four examples behind a reference. | Four compact signature examples in the core, with full proposal review in references/examples.md. |
| WFL-006 | Fidelity outranks brevity in the opening, but no complete priority order exists. | Seven explicit priorities and a hard fidelity gate. |
| WFL-007 | README's usage example illustrates preservation of a recommendation and a failure condition; ASD-STE100 is mentioned only in the closing disclaimer. | State the method, constraint, and intended benefit up front; demonstrate a simpler faithful instruction and link the signature examples. |
| WFL-008 | Draft/revise/review exist, and revision is implicitly faithful, but strict scope and candidate comparison are not explicit. | Four modes with strict revision as the default behavior, rather than a fifth mode. |
| WFL-009 | All 18 corpus tasks/sources are English. One Unicode tool test contains Spanish words but does not evaluate Spanish rewriting. | Spanish revision and retention cases with canonical English terms; language-selected vocabulary cues. |

The original official validator, packaging, licenses, and CI already work. They need no redesign. Historical 0.1.0 result files remain unchanged.

## Public Skills.sh inspection

The web reader could not retrieve [the listing](https://skills.sh/juangcarmona/skills/write-for-llms). A direct HTTPS request succeeded with HTTP 200 and redirected to `https://www.skills.sh/juangcarmona/skills/write-for-llms`.

The retrieved HTML visibly renders the title, installation command, skill opening, and “Establish the task” section through the trust-boundary paragraph, followed by “Show more.” That visible content matches the corresponding v0.1.0 source. The page labels Gen Agent Trust Hub, Socket, and Snyk as Pass; this inspection did not retrieve their underlying audit evidence or bind it to a commit.

No discrepancy or staleness was observed in the visible preview. The full core instructions, frontmatter version, supporting references, and scripts were not available as complete rendered listing content in this retrieval, so full listing equivalence cannot be claimed. A prepared 0.1.1 branch is not expected to appear on the public default-branch listing before merge. Recheck that listing after any authorized publication rather than asserting it has refreshed.

## Scope and evidence

The refinement keeps the skill name, layout, open format, MIT license, provider independence, and offline tools. It adds no runtime, mandatory dictionary, provider integration, or orchestration system. The four proposed examples were reviewed for changed qualification, quantity, responsibility, and evidence status before being refined. Examples demonstrate the method; fixture success is not a measured improvement in model behavior. See [the 0.1.1 results](../evals/results/v0.1.1.md).
