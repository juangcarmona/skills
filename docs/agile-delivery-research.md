# Agile delivery skills: research and decisions

Reviewed on 2026-12-05 against the primary public sources below and the existing collection. The five skills and examples are original project material under MIT. Linked publications retain their own licenses. The project paraphrases relevant ideas; it does not bundle third-party guides, reproduce a manifesto, or claim Scrum certification. No private corporate or retired agent-toolkit material was used.

## Sources informing the design

| Source | Finding and implementation consequence |
| --- | --- |
| [Agile Manifesto](https://agilemanifesto.org/) and [principles](https://agilemanifesto.org/principles.html) | Keep collaboration, useful working outcomes, adaptation, technical excellence, simplicity, sustainable work, and reflection central. Agents support human intent and responsibility. These values do not prescribe a particular ceremony or tracker. |
| [Scrum Guide](https://scrumguides.org/scrum-guide.html) | Preserve the distinction between shared Done criteria, an item's requirements, an inspectable increment, and product decisions. Use existing project governance; this collection does not implement the Scrum framework. |
| [Scrum.org: keeping readiness simple](https://www.scrum.org/resources/blog/trying-keep-things-simple-ready) | A Definition of Ready is complementary rather than core Scrum. Use it to support understanding, not a universal stage gate or arbitrary criterion count. Assess readiness for the next activity, including investigation. |
| [Kanban Guide, May 2025](https://kanbanguides.org/the-kanban-guide/) | Consider observable flow and work in progress when deciding useful batch size. A later planning capability should account for review and verification capacity, not just worker availability. |
| [DORA 2025](https://dora.dev/research/2025/dora-report/) | DORA describes AI as amplifying existing organizational strengths and weaknesses. Improve the work system and its feedback, rather than infer delivery performance from tool adoption. This observation is not a causal result for this skill collection. |
| [DORA delivery metrics](https://dora.dev/guides/dora-metrics/) | Interpret throughput and instability in application/service context. Preserve the boundaries of measurements; local verification time is not automatically commit-to-production lead time. |
| [SPACE](https://www.microsoft.com/en-us/research/publication/the-space-of-developer-productivity-theres-more-to-it-than-you-think/) | Productivity is multidimensional. Code volume, task count, test coverage, or agent count cannot stand alone for outcomes, quality, and human experience. |
| [METR productivity-study update, February 2026](https://metr.org/blog/2026-02-24-uplift-update/) | Selection effects and concurrent agent work complicate productivity measurement. Do not generalize the earlier slowdown result to current tools or treat perceived speed as measured end-to-end benefit. |
| [Anthropic: agent evaluations, January 2026](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) | Separate an agent's claims from the actual outcome and inspectable artifacts. Use repeated trials and suitable graders for later model studies; deterministic fixture checks alone do not measure skill efficacy. |

These are dated design inputs, not evidence that teams everywhere have shrunk, that a person with agents replaces a specific number of developers, or that unattended work is ready for general use. Current model and runtime capabilities remain experimental variables.

## Capability boundaries

The existing twelve skills cover product intent, analysis, architecture, design, implementation, repository preparation, PR work, security, and writing. Add only five initial gaps: backlog refinement, activity-specific readiness, quality planning, concrete verification, and post-work improvement. Existing product and architecture authorities remain canonical. No skill needs another recipe installed.

`plan-quality` covers assurance throughout development and shared Done criteria. `verify-change` assesses an actual candidate; it does not redesign the quality baseline to accommodate that candidate. `improve-process` can recommend a control but does not silently apply global or remote changes. Scope follows existing authorization, including permission already granted.

The family primarily supports supervised local work. Unattended scenarios expose consequential missing decisions and permit independent work only within the supplied scope. Separate directories and prompts are not claims of enforced containment. Future delegation would require its own recipe and runtime evidence; no agent scheduler, policy language, or execution service is added.

## Progressive disclosure and evidence

Each entrypoint contains its essential decisions and one conditional link to worked examples. Each skill bundles LICENSE and its reference. Policies and project facts belong in the target project's existing documents. Installation scope metadata recommends project use for a shared process but supports user installation too.

The twenty new cases cover false duplicate merges, delivery slices, unsupported targets, Spanish requirements, proportionate readiness, discovery, unavailable environments, unattended conflicts, shared Done criteria, misleading controls, independent test oracles, stale candidate evidence, actual retry behavior, authorized contract changes, untrusted logs, no-action retrospectives, prompt truncation, review capacity, and proposal-only improvements.

Cases and examples were developed together. They are public development material, not held-out tasks. Author-labeled negative controls calibrate review; the existing self-test checks their structure rather than detecting meaning. The retry fixture's original/curated behavior is already calibrated by the repository. New model experiments, native-runtime activation tests, judge agreement, and evidence of outcome improvement remain future work under [issue #4](https://github.com/juangcarmona/skills/issues/4). Preserve original failures, complete-delivery observations, versioned bundles, and all prior scores.

## Deferred capabilities

Later work may add `plan-delivery`, `measure-delivery`, and `delegate-work` after practical evidence justifies their boundaries. Do not create placeholder skill folders. The [usage guide](supervised-agentic-delivery.md) describes the initial family and how it composes with existing skills without imposing a pipeline.
