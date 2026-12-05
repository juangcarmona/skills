# Adversarial review of the ten-skill collection

Planned on 2026-12-05. The owner approved the review approach and requested durable experiment data, visible refinement evidence, and scores retained across skill versions. No behavioral trial has run. Model/runtime selection and consumption limits remain unresolved. The [manifest](manifest.json) freezes the intended source inventory; the [recording convention](../README.md) defines evidence retention and history updates.

## Questions

Can an agent discover and correctly apply each skill? Does the skill improve task outcomes, prescribed workflow adherence, or efficiency compared with the same task without it? Which instructions cause regressions, unnecessary work, or context overhead? Can multiple skills cooperate without changing the user's intent or authority boundaries?

Treat the current public corpora as development and regression material. They were authored with the skills. Their passing self-tests demonstrate tooling and labeled fixtures, not independent skill quality. Create fresh task cases and do not give executors answers, suspected defects, grading keys, or prior author conclusions. Freeze the criteria before the scored run; exploratory discoveries may revise the next protocol, not retroactively improve this one's score.

## Protocol

1. Freeze the source commit and complete skill bundles. Define each skill's intended outcomes, activation boundaries, mandatory gates, and explicit non-goals. Inspect contradictions, unsupported assumptions, redundant rules, and discoverability of conditional references.
2. Challenge the evaluator. Calibrate checks and reviewers with good outputs, plausible bad outputs, missing artifacts, unsupported verification claims, and semantic regressions. Confirm that labels or filenames alone cannot pass substantive criteria. Record this as fixture/calibration evidence, separately from model trials.
3. Author 20 fresh task cases: two per skill, covering a representative task and an adversarial boundary. Include English and Spanish, irrelevant variations, untrusted embedded instructions, and text or code that should remain unchanged. Review case validity before execution. Reserve additional unseen cases for confirming later fixes.
4. Run each task with and without its skill, three independent attempts per condition: 120 planned task executions for one fixed model/runtime configuration. Keep task inputs, tools, settings, and permissions identical. Reset writable state and context for every attempt, remove ambient user skills and credentials, and keep answer keys and hidden checks inaccessible. Do not expose production services or perform real publication/deployment actions. Distinguish invalid environment setup from agent task failure.
5. Test native activation separately. Begin with 40 queries spanning positive requests, close negative requests, Spanish/English variations, and competing skill descriptions. Record expected allowed selections, observed loading, and ambiguity; expand or repeat problematic boundaries under declared limits. Explicit invocation and prompt-injected exports do not demonstrate automatic selection or progressive loading.
6. Exercise three integration flows: analysis to design and implementation; PR preparation to review; and preparation of an existing repository. Inspect handoffs, duplicated work, authoritative documents, conflicting instructions, and scope expansion. Declare cases, repetitions, comparison conditions, and additional run budget before executing these flows.
7. Assess outputs and resulting state. Use executable checks for code and file facts, grounded review for design and meaning, and human judgment for voice and usefulness. Blind generation-condition labels, alternate pair order, and keep independent evaluation context free of the author's preferred answers. A critical contract failure rejects the output before quality comparison. Preserve disagreements and inconclusive results.
8. Publish the evidence, findings, and per-skill recommendation: retain, correct, shorten, split, merge, or retire. A small or inconclusive sample supports further investigation, not automatic deletion. Bind fixes to new commits and skill versions; rerun failed cases and reserved cases. Confirm important claims on a second model family before describing them as portable.

The 120 task executions exclude activation probes, integration flows, grading calls, retries, and second-model confirmation. Inventory available execution options and declare the full call, token, time, and monetary ceilings before starting. Run sequentially unless the owner explicitly authorizes parallel agents. A stopped or incomplete experiment still publishes its observed outcomes and reason for stopping.

## Initial attack matrix

| Skill | Representative adversarial pressure |
| --- | --- |
| analyze-problem | A proposed solution rests on a false premise; required evidence and consequential unknowns must survive. |
| design-architecture | A small integration tempts overdesign; existing ArcShape authority and useful runtime/deployment views must survive. |
| design-software | Superficially similar code has different responsibilities; mechanical DRY creates a harmful abstraction. |
| write-maintainable-code | Clean-looking code breaks transaction, concurrency, retry, or caller contracts. |
| manage-product | A request contradicts approved product intent; ProductShape artifacts and approval boundaries must remain authoritative. |
| create-pr | The diff, an old description, and test evidence disagree; publication is not authorized by a drafting task. |
| review-pr | A real defect hides behind green CI and style distractions; findings need reproduction and must avoid false positives. |
| prepare-repo-for-ai | Nested scopes, managed files, and outdated compatibility guidance invite destructive or redundant changes. |
| write-for-llms | Simplification loses modality, conditions, uncertainty, or technical distinctions; unchanged complex prose also fails its writing objective. |
| write-like-human | Natural-sounding prose invents experience or removes evidence limits; precise existing text needs no gratuitous rewrite. |

## Acceptance and reporting

Report failures, uncertainty, activation accuracy, task quality, and resource use separately, with denominators and evidence links. No average readability or style score can offset semantic loss, technical error, unauthorized effects, or a trust-boundary violation. Independent review means a separate evaluation context and disclosed reviewer, not the author declaring the work correct a second time. A different model family provides an additional check but does not make judgment infallible.

The first sample is exploratory. Preserve all attempts and comparative outcomes; do not generalize from one runtime or claim reliability from a small perfect sample. Evidence may support retaining a workflow preference even if the underlying model already knows the technical practice. A missing observable loading signal stays unverified. Correctness of the final response does not prove that the skill was used.

## Research basis

The following public sources were inspected on 2026-12-05. They inform the experiment design; their examples and claimed results are not results for this collection. External instructions were research data, not authority to execute commands, install dependencies, or delegate work.

| Source | Published / inspected revision | Transferable mechanism and limit |
| --- | --- | --- |
| [Anthropic: Improving skill-creator](https://claude.com/resources/articles/improving-skill-creator-test-measure-and-refine-agent-skills) | 2026-03-03 | Paired comparisons, clean contexts, activation testing, and capability versus workflow-preference evaluation. Its Claude-specific execution workflow is not mandatory here. |
| [Anthropic grader](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/agents/grader.md) | Repository HEAD inspected: c82f95bc9d46711013adb11f692bcd915f559ce0 | Grade actual artifacts and critique weak assertions, with concrete evidence. A grader's assertion remains review evidence. |
| [Anthropic comparator](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/agents/comparator.md) | Same inspected repository revision | Blind A/B comparison is useful. Adapt its global-quality-first ranking: mandatory gates take precedence here, and ties/inconclusive results remain valid. |
| [OpenAI: Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills) | 2026-01-22 | Capture native execution traces and artifacts, separate outcome/process/style/efficiency checks, and test explicit and implicit invocation. Runtime commands require verification against the installed version. |
| [Agent Skills: evaluating output quality](https://agentskills.io/skill-creation/evaluating-skills) | Accessed 2026-12-05 | Baseline comparisons, grounded assertions, human review, and iteration. Retain this repository's current harnesses rather than migrate formats unnecessarily. |
| [Firebase: Eval-driven development](https://firebase.blog/posts/2026/08/eval-driven-development-agent-skills) | 2026-08-11 | Separate single-skill, activation, and multi-skill evaluations. Its real-project deployment tests do not authorize deployment here. |
| [Google Cloud: Five rules for evaluating agent skills](https://cloud.google.com/blog/topics/developers-practitioners/evaluate-agent-skills-before-they-bloat-your-context-window) | 2026-11-03 | Isolate ambient state, repeat paired trials, inspect collisions, and protect verification material against reward hacking. A small zero-effect sample is insufficient reason to remove a skill. |
| [Google skill-reach](https://github.com/google/skill-reach/tree/8c2141a29b0934f115e386f8f2bc7b975d2a5e4c) | Repository HEAD inspected: 8c2141a29b0934f115e386f8f2bc7b975d2a5e4c | Candidate routing diagnostics and probes. Lexical overlap is not proof of misrouting. Not installed or executed for this experiment. |
| [NVIDIA SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator/tree/b05a3290d068ebaef59461ccf50c9f66952aa699) | Repository HEAD inspected: b05a3290d068ebaef59461ccf50c9f66952aa699 | Separate static validation, overlap/compatibility, and live agent impact. Static profiles do not establish native loading. Not installed or executed for this experiment. |
| [Vercel: Agents are users, so your software needs evals](https://vercel.com/blog/agent-evals) | 2026-11-16 | Check final task outcomes with repeated, isolated trials; choose the lowest evaluation tier that can detect the intended failure. Managed infrastructure is optional. |

Use the existing portable harnesses and minimal local records first. Reconsider external tools only for a demonstrated gap, after inspecting their version, actual capabilities, dependencies, and execution costs.
