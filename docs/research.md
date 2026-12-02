# Research and implementation decisions

Inspected on **2026-12-02**. Public sources only. External skill instructions were
examined as comparison data, without installation, adoption, or copying.
No material from `juangcarmona/agent-toolkit` was used.

## 0.1.1 refinement

The [focused review](review-v0.1.1.md) verifies the nine reported gaps against the
published implementation and records the public listing inspection. Controlled
technical language is now explicit as the primary writing method, semantic
fidelity as the mandatory constraint, and clarity/interpretability as intended
benefits. The 20/25-word sentence, six-sentence paragraph, and three-noun targets
are project review defaults inspired by controlled language, with justified
exceptions; they are not a reproduced standard or a compliance test.

Writing-improvement cues and evidence-backed review are separate from fidelity
checks. English vocabulary cues apply only to English; Spanish cases preserve
canonical English domain terms. Neither shorter output nor a changed vocabulary
establishes semantic equivalence or improved downstream instruction following.

## Packaging and distribution

The [Agent Skills overview](https://agentskills.io/),
[specification](https://agentskills.io/specification), and
[source repository](https://github.com/agentskills/agentskills/tree/83021e2be457a9b6679148719c1f6074f0ad975e)
define a directory with `SKILL.md`, required `name` and `description`, and optional
references, scripts, assets, license, compatibility, metadata, and experimental
tool declarations. Names must match the directory, use lowercase alphanumerics
and hyphens, and fit 64 characters without consecutive or edge hyphens.
Descriptions fit 1,024 characters. Metadata values are strings.
The context guidance is roughly 100 discovery tokens, under 5,000 instruction
tokens, and an entrypoint below 500 lines, with resources loaded on demand.
We use the standard layout and optional metadata, omit tool grants and runtime
bindings, and validate with the pinned `skills-ref` demonstration library plus
local release rules. Format validation is not behavioral qualification.

The [Skills CLI](https://github.com/vercel-labs/skills/tree/e097e34892e30a76539f93a228a84a321321c2f7),
[discovery guide](https://github.com/vercel-labs/skills/blob/e097e34892e30a76539f93a228a84a321321c2f7/docs/creating-skills.md),
and [command reference](https://github.com/vercel-labs/skills/blob/e097e34892e30a76539f93a228a84a321321c2f7/docs/commands.md)
support `skills/<name>/SKILL.md`, skill/agent selection, `--list`, local installs,
and `owner/repo@tag` pinning. npm reports CLI 1.10.0, requiring Node.js 22.20+.
The current README lists OpenCode, Claude Code, Codex, Cursor, and 75 more;
this is installer support, not evidence that this skill has been tested on all.
We need no marketplace manifest, npm publication, or agent framework.

[Skills.sh documentation](https://skills.sh/docs) documents the badge endpoint
`https://skills.sh/b/owner/repo` and routine security audits. Its
[FAQ](https://skills.sh/docs/faq) says listing occurs automatically through install
telemetry. The CLI's
[telemetry documentation](https://github.com/vercel-labs/skills/blob/e097e34892e30a76539f93a228a84a321321c2f7/docs/troubleshooting.md)
says confirmed-public GitHub repository and skill identifiers may be sent;
`DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1` disables telemetry **and** audit requests.
Audit findings do not establish safety and may be advisory in noninteractive
installs. This release must not claim indexing, audits, or adoption from a badge
or local installation test alone.

## Comparison with Matt Pocock's skills

Inspected [repository snapshot](https://github.com/mattpocock/skills/tree/fe3b143d813e0d9f0b22531e4e4c5f239745d643),
[requested documentation](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/docs/productivity/writing-for-agents.md),
and [actual implementation](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/productivity/writing-for-agents/SKILL.md).
The implementation exists at `skills/productivity/writing-for-agents/`; the docs
path is explanatory material. It was renamed from `writing-great-skills` in v1.1.
Its scope substantially overlaps ours: predictable agent-facing communication,
precise descriptions, useful instructions, pruning, and progressive disclosure.
It also protects behavior when trimming. We claim no novelty for those ideas.

The implementation emphasizes document hierarchy, activation pointers, concise
concepts, and removing instructions that do not change behavior. Its linked
`SKILL-MECHANICS.md` isolates packaging details. The documentation describes
manual behavioral checks and explicitly reports no automated evaluation.
Our emphasis is a proposition-preservation review, controlled-language practice,
normative force, unresolved ambiguity, and a published evaluation harness with
deliberate defects. These are differences of emphasis and delivered resources,
not evidence of superior results. Shared principles remain shared.

The [README](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/README.md)
documents composable skills, category folders, agent plugins, and Skills CLI
installation. [Release automation](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/.github/workflows/release.yml)
uses Changesets, version pull requests, and tags; current release metadata shows
v1.3.2 published 2026-10-29. A single-skill repository can use one version file,
a changelog, and GitHub source archives without that machinery.

## Controlled language and requirements

The [official ASD-STE100 homepage](https://www.asd-ste100.org/) and current
[about page](https://www.asd-ste100.org/about_STE.html) identify **Issue 9,
15 January 2025**. The older `about.html` still names Issue 8; the current site
navigation and downloads resolve that stale-page discrepancy. STE arose from
airline needs for understandable aircraft maintenance instructions, particularly
for readers with limited English; AECMA released the first guide in 1986.
Its goals include comprehension, correct maintenance, and reduced human error.
It constrains vocabulary and grammar while allowing subject-specific technical
nouns and verbs. We adopt stable local terminology, explicit actors, short
coherent sentences and paragraphs, clear procedural order, and careful noun
clusters as general techniques. Domain precision overrides simplification.
We do not reproduce the dictionary, rule inventory, or substantial standard text,
and make no compliance or certification claim. The official
[downloads and usage notice](https://www.asd-ste100.org/STE_downloads.html)
also distinguishes plausible AI output from verified STE compliance.
The site was readable through direct HTTPS retrieval when the web reader failed.

[RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) defines normative levels;
[RFC 8174](https://www.rfc-editor.org/rfc/rfc8174) clarifies uppercase keywords.
We preserve a document's modality and convention rather than promoting casual
“should” to “MUST.” [NASA's requirement-writing guidance](https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/)
supports clear, verifiable requirements and avoiding ambiguity. This informs
actor/action/condition checks without inventing missing acceptance thresholds.
[Kuhn's controlled-language survey](https://arxiv.org/abs/1507.01701) distinguishes
languages designed for human comprehension from formally interpretable ones.
Our natural-language skill improves an interface; it does not supply formal
semantics or eliminate ambiguity by construction.

## Evaluation decisions

[IFEval](https://arxiv.org/abs/2311.07911) motivates reproducible checks for
verifiable instructions. We separately test protected literals and numbers,
while treating semantic constraints as review tasks. [BERTScore](https://arxiv.org/abs/1904.09675)
uses contextual similarity for text evaluation; similarity alone cannot prove
that negation, exceptions, or obligation survived. Our negative controls include
high-overlap rewrites that change the contract. Semantic equivalence requires
checking both omissions and unsupported additions, not just fluency or length.

[Automatic Prompt Optimization](https://arxiv.org/abs/2305.03495) demonstrates
feedback-based prompt search. We adopt regression-based iteration, without
optimizing against this small public corpus and calling the result generalization.
[MT-Bench / LLM-as-a-judge research](https://arxiv.org/abs/2306.05685) identifies
position, verbosity, and self-enhancement biases. Optional model judgments need
recorded prompts, order-swapped comparisons, evidence, and human adjudication.
The harness calls no judge. Curated fixtures establish harness behavior, not a
causal improvement in instruction following. Cross-model claims need repeated,
paired baseline/skill runs, held-out tasks, and reported failures and uncertainty.

## Karpathy attribution boundary

Located [the original post](https://x.com/karpathy/status/2105819303471976479),
dated **2026-10-02**. Direct X rendering was unavailable. X's own
[syndication response](https://cdn.syndication.twimg.com/tweet-result?id=2105819303471976479&token=0)
returned the matching ID, author `karpathy`, timestamp, and an original excerpt
recommending asking an LLM to explain something in ASD-STE100. This verifies that
limited recommendation. The response truncates the long post, so the frequently
repeated “80%” wording was not verified from the original full text and is not
attributed here. The verified recommendation concerns readability of model
outputs for humans. Extending controlled language to inputs and agent handoffs
is this project's hypothesis, to be evaluated; it is not Karpathy's demonstrated
finding or an experimental result.
