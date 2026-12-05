# Code security skills: research and decisions

Reviewed on 2026-12-05 against primary documentation and the repository's collection conventions. This is a design and capability study, not a scanner comparison or model benchmark. The two skills and examples are original project material under MIT. Linked standards, tools, and rules keep their own licenses; no third-party rule pack or normative standard text is bundled. No retired agent-toolkit material was used.

## Independent capabilities

`review-code-security` performs a focused source review and returns evidence-backed findings, unresolved leads, and coverage limits. Quick means bounded scope; it does not lower the evidence threshold. `propose-code-security-guardrails` inspects existing controls and proposes concrete mechanisms with failure behavior and verification. It can start without another skill or a prior review report.

The proposal boundary matters: files can configure a check, a run can demonstrate execution, and a required integration or deployment decision can establish enforcement. These facts require distinct evidence. The skills do not install a runtime or make an analyzer infallible.

## Conditional context

Each skill keeps its essential workflow and routing in SKILL.md. Initial stack profiles cover .NET and JavaScript/TypeScript. The review skill adds findings guidance; the proposal skill adds a control contract and a conditional CI mechanism guide. Entry links say when to load each resource. Stack profiles link authoritative sources for targeted lookup instead of embedding manuals. Mixed-stack tasks load only relevant profiles; other stacks retain the core method with explicit missing-profile and tool-coverage limits.

Resources stay inside each independently installable folder. Similar stack names contain different decision guidance for review and control design. No sibling skill or shared repository file is a runtime dependency. Evaluation assets remain outside the distributable skills. A future profile should add useful stack-specific decisions and cases, not placeholder directories or an exhaustive taxonomy.

## Sources and their implications

| Primary source | Decision informed |
| --- | --- |
| [OWASP ASVS](https://asvs.owasp.org/) | Use applicable security requirements when available, rather than treating a short weakness list as complete assurance. |
| [Microsoft security diagnostics](https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/quality-rules/security-warnings) and [CA3001](https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/quality-rules/ca3001) | Inspect installed rules and defaults; CA3001's documented cross-assembly limitation needs explicit coverage consideration. |
| [NuGet auditing](https://learn.microsoft.com/en-us/nuget/concepts/auditing-packages) | Account for audit mode, SDK differences, source availability, and incomplete-audit diagnostics separately from vulnerable dependencies. |
| [npm audit](https://docs.npmjs.com/cli/v11/commands/npm-audit/) | Distinguish report contents from failure thresholds and dependency analysis from source analysis. |
| [Semgrep analysis scope](https://docs.semgrep.dev/semgrep-code/semgrep-pro-engine-intro) | Avoid equating CE's within-function flow scope with commercial interfile analysis. |
| [CodeQL](https://docs.github.com/en/code-security/concepts/code-scanning/codeql/codeql-code-scanning) | Verify supported languages and framework models, including custom dependencies, before promising source-flow coverage. |
| [GitHub merge protection](https://docs.github.com/en/code-security/concepts/code-scanning/merge-protection) | Separate ordinary required checks from code-scanning rules, verify actual settings, and consider documented merge-queue, bot-PR, and diff-location limits. |

These are capability observations from documentation, not results measured on this project. Recheck the target's installed versions and provider behavior before producing executable changes. Tool editions, licensing, data handling, and cost are selection criteria; the skills do not require a paid provider or an external code upload.

## Evaluation boundary

Twelve authored tasks exercise the two capabilities with distinct contract gates and deliberately invalid calibration answers. The shared invoice fixture makes a concrete authorization failure reproducible: a validated identity can still read another owner's or tenant's invoice. Its curated fix and tests demonstrate a regression signal. They do not establish that a model finds the defect, designs the test, follows conditional loading, or produces an enforced delivery gate.

The existing paired exporter now includes nested Markdown resources and binds their content to instruction hashes. This bundled-prompt condition intentionally loads all references; native progressive loading needs a separate trial. Existing historical experiments retain their frozen bundles and scores. See [security validation](../evals/results/code-security-v0.1.0.md) for observed checks and remaining limits.
