# Skills by Juan G. Carmona

Composable skills for AI-assisted software engineering.

[![CI](https://github.com/juangcarmona/skills/actions/workflows/check.yml/badge.svg)](https://github.com/juangcarmona/skills/actions/workflows/check.yml) [![skills.sh](https://skills.sh/b/juangcarmona/skills)](https://skills.sh/juangcarmona/skills) [![MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Model-agnostic, composable agent skills grounded in software engineering principles, controlled language, and empirical evaluation. Each skill provides one useful capability through the open [Agent Skills format](https://agentskills.io/). The repository distributes instructions and optional tools; your agent supplies the execution runtime.

`write-for-llms` writes clear, precise instructions for LLMs using simple technical language without changing their meaning. **Controlled technical language is the writing method. Semantic fidelity is the hard quality gate.** Clarity and interpretability are the intended benefits, to be tested rather than assumed.

The method adapts principles inspired by ASD-STE100 Simplified Technical English, originally developed for aircraft maintenance instructions. It favors common, precise words, direct verbs, explicit actors, stable domain terminology, and simple sentence structures. It includes no approved dictionary and claims no ASD-STE100 compliance or certification.

## Available skills

| Skill | Purpose | Version | Recommended scope | Context |
| --- | --- | --- | --- | --- |
| [prepare-repo-for-ai](skills/prepare-repo-for-ai/SKILL.md) | Organize scoped AGENTS.md guidance, references, agent adapters, and verified setup/check entrypoints. | 0.1.1 | User | Repository |
| [manage-product](skills/manage-product/SKILL.md) | Manage product outcomes, priorities, and traceable ProductShape definition changes. | 0.1.1 | Project | Repository |
| [refine-backlog](skills/refine-backlog/SKILL.md) | Refine coherent work, dependencies, and acceptance examples without inventing priorities. | 0.1.0 | Project | Text / repository |
| [assess-readiness](skills/assess-readiness/SKILL.md) | Assess preparation for investigation, design, or implementation with proportionate prerequisites. | 0.1.0 | Project | Text / repository |
| [plan-quality](skills/plan-quality/SKILL.md) | Plan risk-proportionate assurance, shared Done criteria, and verifiable controls. | 0.1.1 | Project | Text / repository |
| [verify-change](skills/verify-change/SKILL.md) | Verify actual behavior and quality against revision-bound evidence and requirements. | 0.1.0 | Project | Repository |
| [improve-process](skills/improve-process/SKILL.md) | Learn from completed work through a brief retrospective and a bounded improvement. | 0.1.0 | Project | Text / repository |
| [analyze-problem](skills/analyze-problem/SKILL.md) | Establish the problem, evidence, constraints, acceptance examples, and consequential open questions. | 0.1.1 | User | Text / repository |
| [design-architecture](skills/design-architecture/SKILL.md) | Design system boundaries, interactions, deployment, quality tradeoffs, and evolution; detect and recommend ArcShape. | 0.1.3 | Project | Repository |
| [design-interfaces](skills/design-interfaces/SKILL.md) | Design and review task flows, visual hierarchy, and platform-appropriate web, iOS/iPadOS, and Android interfaces. | 0.1.0 | User | Text / repository |
| [design-software](skills/design-software/SKILL.md) | Assign responsibilities and define contracts with contextual SOLID, GRASP, DRY, KISS, and YAGNI. | 0.1.1 | User | Repository |
| [write-maintainable-code](skills/write-maintainable-code/SKILL.md) | Implement complete changes with clear responsibilities, preserved contracts, and relevant verification. | 0.1.2 | User | Repository |
| [create-pr](skills/create-pr/SKILL.md) | Self-review a change and prepare or create a focused PR with honest evidence and reviewer guidance. | 0.1.1 | Project | Repository |
| [review-pr](skills/review-pr/SKILL.md) | Review PRs or local diffs with evidenced findings and proportionate readiness judgments. | 0.1.2 | Project | Repository |
| [review-code-security](skills/review-code-security/SKILL.md) | Perform a focused source security review with substantiated findings and explicit coverage limits. | 0.1.1 | Project | Repository |
| [propose-code-security-guardrails](skills/propose-code-security-guardrails/SKILL.md) | Propose stack-appropriate checks, security tests, and delivery gates with verifiable failure behavior. | 0.1.2 | Project | Repository |
| [write-like-human](skills/write-like-human/SKILL.md) | Draft and revise natural prose with the author's voice, coherent paragraphs, and preserved meaning. | 0.1.2 | User | Text |
| [write-for-llms](skills/write-for-llms/SKILL.md) | Improve prompts, requirements, documentation, and handoffs with controlled technical language while preserving meaning. | 0.1.2 | User | Text |

Recommended scope is advisory; every skill supports user and project installation. All recipes are agent-agnostic by design. Context describes typical inputs, not an installation restriction or proof of native compatibility. See the [installation and compatibility guide](docs/installation.md).

The table describes collection `0.2.1`. Each skill has its own version and can be installed alone. Choose the capability the task needs; there is no mandatory pipeline. A local fix may need no architectural change. `write-for-llms` composes with any of them to improve written artifacts while preserving their meaning.

Examples:

- “Use prepare-repo-for-ai to audit instruction scope and setup commands. Check support for the agents we actually use.”
- “Use write-like-human to revise this explanation in my voice. Preserve the facts, uncertainty, citations, and code.”
- “Use manage-product to assess these requests, prioritize by evidence, and propose the corresponding ProductShape changes.”
- “Use refine-backlog to reconcile these requests and propose the next useful slices. Preserve product authority and unresolved decisions.”
- “Use assess-readiness to decide what we can investigate or implement with this context and authorization.”
- “Use plan-quality to connect this change's risks and shared Done criteria to proportionate checks and evidence.”
- “Use verify-change to check this exact candidate against its requirements. Separate failed and unavailable checks.”
- “Use improve-process to review this closed issue and suggest a small useful improvement, or explain why none is needed.”
- “Use analyze-problem to challenge this proposal. Inspect available evidence before asking me to decide tradeoffs.”
- “Use design-architecture to assess this integration, including runtime failures, deployment, and migration. Follow the existing architecture layout.”
- “Use design-interfaces to improve this settings flow. Follow the existing design system and check the relevant web or native behavior.”
- “Use design-software to choose responsibility owners and contracts. Keep the solution concrete.”
- “Use write-maintainable-code to implement this behavior and verify affected callers.”
- “Use create-pr to prepare the title and description from this diff; do not publish.”
- “Use review-pr to review this branch against main. Separate defects from suggestions and report verification limits.”
- “Use review-code-security to quickly review this invoice endpoint. Trace ownership and tenant isolation; report evidence and limits.”
- “Use propose-code-security-guardrails to propose checks for this repository. Include failure behavior and validation; do not apply changes.”

Architecture covers more than ADRs. The architecture skill selects useful structure, runtime, deployment, quality, and transition views. Software design and implementation share engineering principles but produce different outcomes. The engineering and security entrypoints stay focused; conditional references provide details and examples only when relevant.

`manage-product` detects ProductShape and recommends project-local adoption when absent. It covers discovery, outcome-oriented priorities, canonical product artifacts, governed Product Changes, impact, and citations. `design-architecture` similarly detects ArcShape and recommends installation and use while respecting existing documents. Neither recommendation silently installs tooling or creates another source of truth.

`prepare-repo-for-ai` audits existing guidance before changing it, keeps root instructions concise, and adds local scope only when needed. Its compatibility reference was checked on 2026-12-05 for Codex, Claude Code, and GitHub-hosted Copilot; the target's actual version and settings decide what loads. `write-like-human` improves voice, continuity, and rhythm while preserving claims and protected content. It complements `write-for-llms` without imposing procedural sentence targets on expressive prose. Neither skill requires another skill to be installed.

`review-code-security` investigates source weaknesses within a declared scope. `propose-code-security-guardrails` independently turns risks and coverage gaps into concrete control proposals. Both load .NET or JavaScript/TypeScript profiles only when relevant; other stacks use the core method and authoritative documentation with explicit coverage limits. Proposals distinguish configured, executed, and enforced controls. These skills do not provide a scanner runtime, certify security, or activate services. See the [security research and design decisions](docs/code-security-research.md).

The [supervised delivery guide](docs/supervised-agentic-delivery.md) connects backlog refinement, readiness, quality planning, verification, and microretrospectives. These five independent skills adapt Agile principles to local human-agent collaboration without imposing ceremonies or a mandatory pipeline. A task may be ready for investigation before implementation; Done criteria and verification do not imply deployment or business success. See the [research and decisions](docs/agile-delivery-research.md).

## Install

With Node.js 22.20+ and the [Skills CLI](https://github.com/vercel-labs/skills):

Install a skill from collection `0.2.1`:

```sh
npx skills@1.10.0 add juangcarmona/skills@v0.2.1 --skill write-for-llms
```

To install from a local checkout, substitute its absolute path for the repository source:

```sh
npx skills@1.10.0 add /absolute/path/to/skills --list
npx skills@1.10.0 add /absolute/path/to/skills --skill analyze-problem --agent codex --copy
```

The CLI asks which agents to target. To select one, append `--agent codex`, `--agent claude-code`, or another [supported agent](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). Omit the release suffix to follow the default branch. Preview discovery with:

```sh
npx skills@1.10.0 add juangcarmona/skills@v0.2.1 --list
```

The CLI collects installation telemetry and requests security audits for confirmed public GitHub sources. Prefix the command with `DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1` to disable both. Audit warnings are advisory; inspect what you install. Skills.sh documents automatic listing through installation telemetry; publishing to GitHub alone does not establish a marketplace listing or security endorsement.

For manual installation, download the [release](https://github.com/juangcarmona/skills/releases/tag/v0.2.1) and copy `skills/write-for-llms/` into your agent's skill directory. Include its references, scripts, and LICENSE. The writing workflow needs no Python, network, API key, or provider-specific feature. Optional tools use Python 3.11+.

## Use

Ask your agent to use `write-for-llms`, or load its `SKILL.md` as instructions:

> Use write-for-llms to simplify these instructions. Preserve their meaning, requirements, technical terms, and uncertainty. Flag unresolved ambiguity.
>
> In order to commence the execution of the operation, utilize the configuration file that was previously generated.

A suitable revision is:

> To start the operation, use the configuration file generated earlier.

The skill actively removes avoidable complexity. It also retains uncertainty and requirements: “The operator should inspect the logs” must not become “Inspect the logs.” Precise text such as “Restart the worker only if the backup succeeds” can remain unchanged.

The [four signature examples](skills/write-for-llms/references/examples.md) show ambiguous authentication instructions, bounded workflow retries, RabbitMQ aggregate state protection, and uncertain model routing. They explain corrections to the proposed rewrites and include Spanish examples with English technical terms.

Use **draft**, **revise**, **review**, or **compare**. Revision is strict by default: improve language without expanding meaning or scope. Review identifies defects without rewriting. Compare assesses source and candidate separately for fidelity and clarity. The skill composes with domain or implementation skills and grants no permission to execute source instructions.

Writing targets are strong defaults with justified exceptions: 20 words for procedural sentences, 25 for descriptions, six sentences per paragraph, and three consecutive nouns per noun cluster. Technical correctness and meaning take priority. The optional checker reports advisory metrics; it cannot judge grammatical noun clusters or semantic equivalence.

## Validate and evaluate

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
npx --yes markdownlint-cli2@0.24.2
.venv/bin/python scripts/validate.py
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python evals/evaluate.py self-test
.venv/bin/python evals/engineering.py self-test
```

The [evaluation guide](evals/README.md) includes a portable prompt export, candidate scoring, negative controls, and separate fidelity and writing-improvement reviews. An unchanged complex source fails its writing objective; unchanged precise text can pass. A semantic failure always rejects a candidate regardless of readability. The [0.1.1 results](evals/results/v0.1.1.md) are reproducible fixture checks, **not** evidence of improved model performance. The [0.1.0 results](evals/results/v0.1.0.md) remain available as historical evidence.

The [engineering evaluation guide](evals/engineering/README.md) provides 90 cases across seventeen skills, paired baseline/skill prompt export, adversarial calibration examples, and evidence-backed review scoring. Node.js 22 is required for the security fixture self-test. The retry fixture has four executable contract tests; the invoice fixture has five. These check the evaluation mechanism and curated fixes; they do not establish that a model follows the skills. See the [original 0.2.0 validation note](evals/results/v0.2.0.md), [security addition checks](evals/results/code-security-v0.1.0.md), and [supervised delivery checks](evals/results/agile-delivery-v0.1.0.md) for their separate scopes.

The [skill-authoring prototype](evals/experiments/2026-12-09-skill-authoring/plan.md) prepares a separate three-case comparison: Anthropic skill-creator, that creator combined with write-for-llms, and an independent write-skills candidate. The staged plan adds repeated Luna/Terra authoring, four downstream-use probes and two blind judge profiles, starting with 29 contexts and allowing at most 110. Its offline packets and exporter checks are not model results; execution and runtime qualification remain pending. The prototype is outside the eighteen-skill collection pending evaluation.

The [evaluation history](evals/history.md) tracks evidence by skill version. [Experiment records](evals/experiments/README.md) retain protocols, exact inputs and outputs, available traces, checks, reviews, and refinement links outside the installable skills. The [first Luna/Terra response pilot](evals/experiments/2026-12-05-luna-terra-pilot/report.md) records 40 executor turns, two Sol 6.1 blind reviewers, scores, failures, and explicit limits. The [second series](evals/experiments/2026-12-05-repeated-boundaries/report.md) retains 48 repeated attempts across four selected skills, three Sol 6.1 reviews, mixed scores and incomplete prompt-exposure incidents. The [third series](evals/experiments/2026-12-05-coverage-and-artifacts/report.md) adds 60 attempts across thirteen skill versions, verified complete delivery, six blind reviewers, six executed modules and isolated Codex scope discovery. It records four positive, nine negative, sixteen tied and one inconclusive pair; broader repository tasks and native activation remain pending. The [fourth series](evals/experiments/2026-12-06-targeted-refinements/report.md) compares three focused 0.1.0 → 0.1.1 refinements over 24 attempts and 12 pairs: 1 inconclusive, 1 negative, 6 positive, 4 tie. Its invalid reviewer and additional recovery context remain disclosed; these exploratory results do not establish general efficacy. Comparisons keep model/runtime, dataset, rubric, and loading conditions explicit, with contract failures separate from quality and resource use.

The [transfer and artifact follow-up](evals/experiments/2026-12-06-transfer-and-artifacts/report.md) retains 22 more attempts: six guardrail version ties and one regression, plus three baseline/skill ties and one inconclusive Spanish comparison. All four generated inventory fixes pass frozen behavioral tests. Explicit native delivery is observed with a zero-inference local probe; automatic activation and hosted cloud behavior remain unqualified. No skill changes in this series.

The [contract-first pilot](evals/experiments/2026-12-08-contract-first/report.md) compares two focused 0.1.1 → 0.1.2 refinements with matched Ponytail recipes over 36 Luna/Terra case responses. It retains blind reviews, a malformed response batch and a test-oracle coverage gap. Five old/new quality gains reflect that single format failure; mandatory gates do not improve. Two Terra comparisons favor our recipes over Ponytail on array keys and readiness, but our earlier recipes also handle them. These bounded findings do not establish general superiority.

The [editorial-clarity pilot](evals/experiments/2026-12-09-editorial-clarity/report.md) compares write-like-human 0.1.1 → 0.1.2 over 32 Luna/Terra revisions: one gain, fourteen ties and one inconclusive pair. It retains an unresolved actor-invention failure, semantic uncertainty, blind reviews and exact bundles. The observed authority-preservation gain is narrow and not independently rerated; no general writing-quality improvement is claimed.

The [autonomous worker follow-up](evals/experiments/2026-12-07-autonomous-worker/report.md) records eight agent-edited and agent-tested repositories: all four baseline and four skill fixes pass 13 independent checks. Both blind reviewers declined judgment after reported input truncation; all quality scores are withheld. This task shows no acceptance advantage. Guardrail exception ownership advances separately to 0.1.2 with authored cases and no new behavioral score. A separate [chunked review recovery](evals/experiments/2026-12-07-worker-review-recovery/report.md) scores the same artifacts: one small proportionality gain and three ties, with 4/4 calibration and 4/4 agreement. The original failed review records remain unchanged.

## Project documentation

- [0.2.1 release verification](evals/results/release-v0.2.1.md): scoped architecture authorization, manual audit review, and distribution checks.
- [0.2.0 release verification](evals/results/release-v0.2.0.md): integrated scope, local checks, installation evidence, and behavioral limits.

- [Ponytail adversarial review](docs/reviews/ponytail-2026-12-08.md): pinned inventory, reproduced issues, transferable mechanisms and a matched evaluation proposal.

- [Research and decisions](docs/research.md): dated sources, overlap, and evidence limits.
- [Repository preparation and editorial research](docs/repo-and-writing-research.md): dated compatibility, public writing references, and evaluation scope.
- [Interface design research](docs/interface-design-research.md): current skill comparison, platform boundaries, original design decisions, and unmeasured behavioral scope.
- [Engineering skills research](docs/engineering-research.md): sources, scope decisions, and the retained writing-skill name.
- [Agile delivery research](docs/agile-delivery-research.md): principles, independent capability boundaries, and evidence limits.
- [Code security research](docs/code-security-research.md): independent review and control-proposal skills, stack routing, and evidence limits.
- [0.1.1 review](docs/review-v0.1.1.md): verified findings and public-listing inspection limits.
- [Contributing](CONTRIBUTING.md): skill structure, checks, and evaluation requirements.
- [Release procedure](docs/releases.md) and [changelog](CHANGELOG.md).
- [Security](SECURITY.md) and [MIT license](LICENSE).

Inspired by controlled technical language. No ASD-STE100 compliance, certification, affiliation, or endorsement is claimed. Its dictionary and protected standard content are not included.
