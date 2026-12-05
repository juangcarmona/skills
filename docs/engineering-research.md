# Engineering skills: sources and decisions

Inspected on 2026-12-05. External instructions were read as source material, not executed or installed. The six recipes and worked examples are original project text. Private corporate repositories and material from `juangcarmona/agent-toolkit`, including copies, were excluded from implementation sources.

## Interview and authoring references

At Matt Pocock's [snapshot 72188b2](https://github.com/mattpocock/skills/tree/72188b29f453b07d5759c56e303e1542cb1cea92), [grill-me](https://github.com/mattpocock/skills/blob/72188b29f453b07d5759c56e303e1542cb1cea92/skills/productivity/grill-me/SKILL.md) is a small entrypoint delegating to [grilling](https://github.com/mattpocock/skills/blob/72188b29f453b07d5759c56e303e1542cb1cea92/skills/productivity/grilling/SKILL.md). The latter organizes questions by prerequisite decisions, investigates retrievable facts, and waits for user choices. Our analysis recipe adopts dependency-aware questions and evidence gathering, but uses bounded, neutral rounds. It does not require subagents, ask every conceivable question, phrase every recommendation for a “yes,” or impose a confirmation ceremony on independent authorized work.

[Grill-with-docs](https://github.com/mattpocock/skills/blob/72188b29f453b07d5759c56e303e1542cb1cea92/skills/engineering/grill-with-docs/SKILL.md) delegates to grilling and domain modeling. [Research](https://github.com/mattpocock/skills/blob/72188b29f453b07d5759c56e303e1542cb1cea92/skills/engineering/research/SKILL.md) emphasizes primary sources and delegated investigation. We retain evidence traceability without runtime-specific invocation or required delegation. These sources use the repository's [MIT license](https://github.com/mattpocock/skills/blob/72188b29f453b07d5759c56e303e1542cb1cea92/LICENSE). No source text is bundled.

Earlier comparisons of writing-for-agents, codebase-design, and code-review informed the collection's boundaries: focused activation, conditional references, and separate functional and maintainability judgments. Those observations do not establish comparative effectiveness. See the [earlier research](research.md) for the original writing-source inspection. We use `write-for-llms` to author clear recipes with explicit actors, conditions, and evidence status.

## Engineering foundations

| Source | Implementation decision |
| --- | --- |
| [Agent Skills specification](https://agentskills.io/specification) | Standard frontmatter, matching folder/name, portable resources, and no required provider or runtime. Verb-first naming is our convention, not a grammatical requirement of the standard. |
| [Craig Larman: responsibility assignment](https://www.informit.com/articles/article.aspx?p=360440&seqNum=2) | Put responsibility ownership at the center of software design; apply GRASP according to cohesion, coupling, and contracts. |
| [Robert C. Martin: SOLID relevance](https://blog.cleancoder.com/uncle-bob/2020/10/18/Solid-Relevance.html) | Use SOLID to assess behavioral and dependency choices without requiring object-oriented machinery in every language. |
| [Martin Fowler: refactoring](https://martinfowler.com/bliki/RefactoringMalapropism.html) | Preserve observable behavior during refactoring; distinguish it from an intentional behavior change. |
| [C4 views](https://c4model.com/diagrams) | Select structural views that communicate a concern; include runtime and deployment when needed rather than requiring every diagram level. |
| [Juan G. Carmona: PR creation and review](https://jgcarmona.com/es/crear-pull-requests-revisiones-codigo/), 2025-06-24 | Self-review, coherent review scope, useful descriptions, actual checks, focused feedback, and proportionate review disposition. |

The guides are original decision examples, not reproduced book chapters, standards, or dictionaries. Classical acronyms need no tutorial in the core instructions. The owner's requested expansion of KISS is “Keep It Super Simple.” We use DRY, YAGNI, and the other heuristics contextually, preserving technical correctness and domain distinctions over stylistic uniformity.

## Boundaries and naming

Analysis produces a problem definition; architecture addresses consequential system organization and evolution; software design assigns local responsibilities and contracts; implementation changes and verifies code. PR preparation and review address different sides of the collaboration. A small task does not need all six recipes. No skill requires another skill to be installed.

Architecture is broader than ADRs. It includes relevant system context, responsibility/data ownership, runtime, deployment, quality, and migration concerns. On a target with installed ArcShape, use its package guidance and canonical artifacts; this collection neither copies that package nor invents another layout.

Keep `write-for-llms`. It already uses a base verb plus object, describes its audience accurately, and has established installation paths and evaluation history. `writing-for-llms` would change the naming style without adding a capability. No alias skill or duplicate installation is needed. A future scope change can justify an explicit migration.

Collection version 0.2.0 identifies the seven-skill snapshot. New engineering skills start at 0.1.0; the writing skill remains at 0.1.1. The validator checks independent semantic version strings and that local skill links remain inside their distributable folders.

## Evidence limits

The new corpus provides tasks, criteria, and labeled negative controls. Exporting paired prompts does not run models. Review scoring audits supplied evidence and exact candidate/criteria hashes; it cannot authenticate reviewer identities or determine semantic truth. The executable retry example calibrates a behavior-preserving fix. No independent model trial, provider comparison, or downstream improvement is claimed.
