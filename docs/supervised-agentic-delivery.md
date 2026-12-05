# Supervised agentic delivery

Use small, independently useful recipes to shorten the path from product intent to a verified result and useful learning. This collection adapts Agile principles to a person or team working with agents. It does not prescribe a project-management framework or provide an orchestration runtime. The initial focus is supervised local work by developers, product owners, technical leads, and architects.

## Working philosophy

Human collaboration establishes intent, consequential tradeoffs, and decision authority. Agents help investigate, prepare options, implement, and check work within that authority. A person using several agents still has finite attention for decisions and review. Size work and limit concurrent activity against the capacity to finish and verify it, rather than the number of available workers.

Prefer short feedback cycles, simple solutions, and inspectable results. Requirements, design, tests, and operational feedback all contribute to quality. Keep uncertainty explicit and retain failed attempts when learning from them. These are design principles for this collection, not evidence that agents universally reduce team size or increase productivity. See the [research and decisions](agile-delivery-research.md).

## Initial capabilities

| Skill | Useful question | Result |
| --- | --- | --- |
| [refine-backlog](../skills/refine-backlog/SKILL.md) | What work is understandable and useful next? | Proposed items, coherent slices, links, dependencies, and decisions. |
| [assess-readiness](../skills/assess-readiness/SKILL.md) | Which activity can proceed with current information and authority? | Evidence-backed preparation assessment and the smallest missing prerequisite. |
| [plan-quality](../skills/plan-quality/SKILL.md) | How will the required quality be achieved and demonstrated? | Risk-proportionate practices, shared Done criteria, owners, and evidence. |
| [verify-change](../skills/verify-change/SKILL.md) | What does this exact change actually satisfy? | Behavior and check results, unmet criteria, and unresolved verification. |
| [improve-process](../skills/improve-process/SKILL.md) | What should we retain or improve after this work? | A brief retrospective and a bounded experiment, or a no-action conclusion. |

Each works alone. A typo correction may need only the requested edit and applicable checks. An uncertain product request may need investigation before design. There is no mandatory five-stage sequence or requirement to load all skills. Conditional references contain worked examples and stay inside their own installable folder.

## Keep existing responsibilities clear

`manage-product` maintains product intent, outcome-oriented priorities, and canonical ProductShape changes. `refine-backlog` turns supplied intent into useful work without inventing approval or business value. `analyze-problem` investigates the problem; `assess-readiness` determines which next activity has adequate information and conditions.

Architecture and software design keep their existing capabilities. `write-maintainable-code` implements; `verify-change` inspects the actual result against its contracts. `review-pr` provides critical review. Security reviews and security-control proposals remain specialized skills; a general quality plan does not certify security or replace their expertise. No skill requires a sibling installation.

## Readiness supports learning

A readiness agreement is useful when it improves shared understanding. It should distinguish preparation for investigation, design, and implementation. An investigation can be prepared before the cause, solution, or final feature criteria are known. A consequential product decision cannot be settled by an unattended agent inventing agreement.

For repository work, assess the actual target, accessible context, dependencies, verification environment, and authority. Supplied facts can support useful reasoning when direct inspection is unavailable, but claims of execution need their own evidence. Missing tools can limit verification without preventing independent analysis. Preserve explicit project requirements and propose changes to an unhelpful policy rather than silently bypassing it.

In supervised work, present the smallest consequential question to its owner and continue independent work. Without interaction, stop only the activity that depends on the unresolved decision. Broad tool access, silence, or a readiness label does not expand authorization.

## Quality, Done, and delivery state

Distinguish these related concepts:

| Concept | Meaning |
| --- | --- |
| Item acceptance | The behavior or learning result required for this work. |
| Shared Definition of Done | Applicable quality expectations across the product or team, respecting organizational minima. |
| Verification | Evidence that specific criteria hold for an identified state and environment. |
| Review and acceptance | Judgments by the people or mechanisms designated in the project. |
| Merge, release, deployment, and operation | Separate states requiring their own authorization and evidence. |

A quality plan connects risks to prevention, detection, or recovery. It may include acceptance examples, design review, regression and integration checks, accessibility, security, exploratory testing, or operational feedback where relevant. It should use the existing toolchain and retain mandatory policy. No universal coverage percentage or new scanning platform is implied.

Verification uses expected outcomes grounded in requirements or established contracts. Tests generated from the same wrong assumption as the implementation can pass while the product is incorrect. Inspect important oracles and calibrate regression checks against known defects when feasible. Evidence from a different revision or a skipped check must not become a candidate pass.

## A useful microretrospective

After a completed issue, change, or incident, inspect the intended result, actual evidence, friction, and practices worth retaining. Prefer a small improvement with a clear owner and observable effect. No process change is a valid conclusion when the evidence supports it. Closure alone does not establish a deployed result or satisfied users.

For example, truncated tool output in an agent experiment supports a delivery problem. Preserve the affected trial; propose observable complete delivery before another bounded run. Merely adding “read everything” does not change the read mechanism. A future result must retain its own identity rather than replace the failed attempt.

Soft guidance can improve decisions. Hooks and tests can detect mistakes. CI and remote integrations may enforce a rule, but only when their actual configuration and failure behavior establish it. Keep proposed, configured, executed, and enforced states distinct. Do not silently install hooks, edit global instructions, or change remote protections during a retrospective.

## Scope and future work

All five recipes recommend project installation because they often support a shared process, while supporting user installation too. Generic methods can live in a user's tools; the project's quality policies, canonical requirements, authorities, and decisions remain in its own sources. Installation metadata is advisory. Follow the [installation guide](installation.md) for target-agent and user/project distinctions.

`plan-delivery` and `measure-delivery` remain possible later capabilities. Their design should account for review queues, task variability, defects, active human attention, and total resource use. Metrics should support decisions and preserve failed or abandoned work, rather than reward code volume or worker count.

A future `delegate-work` recipe could describe a bounded handoff: goal, context, repository state, scope, permitted actions, budget, expected evidence, and stopping/escalation conditions. This document does not implement it or an unattended executor. Runtime controls would need separate verification. Autonomy should expand on observed evidence for specific task classes, preserving the project's actual authority boundaries.

The initial [evaluation cases](../evals/engineering/README.md#supervised-delivery-cases) are authored development fixtures. Model behavior, native discovery, and improved delivery outcomes require later experiments tracked in [issue #4](https://github.com/juangcarmona/skills/issues/4). See the [validation scope](../evals/results/agile-delivery-v0.1.0.md).
