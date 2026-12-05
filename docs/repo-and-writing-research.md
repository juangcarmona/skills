# Repository preparation and editorial research

Checked on 2026-12-05. These sources informed two original skills added to the prepared 0.2.0 collection. Their documentation was examined as reference data; no external skill assets were installed or copied into the distribution. No material from private corporate repositories or the retired agent-toolkit was used.

## Preparing a repository for agents

| Public source | Observation and implementation decision |
| --- | --- |
| [AGENTS.md](https://agents.md/) | Use discoverable project instructions and meaningful local scope, with exact filenames. Keep the guidance tied to the real repository. |
| [Codex instruction discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | Account for the effective chain, overrides, working directory, fallback names, and configured size budget before claiming that a file loads. |
| [Claude Code memory and AGENTS.md](https://code.claude.com/docs/en/memory#agentsmd) | Direct support is version/session-dependent and interacts with CLAUDE files and settings. Add an adapter only when the target needs one; preserve existing rules. |
| [GitHub-hosted Copilot instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) | Distinguish repository-wide, path-specific, and agent instructions. Do not extrapolate feature support to every IDE or review surface. |

The always-loaded entrypoint should carry useful orientation and routing. Conditional references contain substantial detail. Executable checks belong in the repository's existing scripts and controls. Product and architecture retain their canonical sources, including installed ProductShape or ArcShape assets. A link makes a resource findable but is not a universal import mechanism.

The compatibility reference has an explicit review date. Its purpose is to guide inspection of the target's version and settings, not to promise support for future releases or every configuration. Native loading diagnostics and observed behavior must be distinguished from file inventory. No native agent or paid model trial was run for this refinement.

## Natural writing and voice

The public MIT-licensed [Humanizer snapshot a32f244](https://github.com/blader/humanizer/tree/a32f24407364c74c812b43c15926d638bee1e072) provides useful examples of editorial cues and sample-based voice matching. Our recipe uses a compact task-oriented workflow and original examples, with no imported pattern catalogue or bundled upstream code. It does not treat an isolated phrase as an automatic defect or evidence of authorship.

Purdue OWL's public guides on [sentence variety](https://owl.purdue.edu/owl/general_writing/academic_writing/sentence_variety/index.html) and [concision](https://owl.purdue.edu/owl/general_writing/academic_writing/conciseness/index.html) support attention to passage rhythm and unnecessary wording. We link these guides for further reading; their protected prose and worked examples are not reproduced. The new examples concern retry behavior, query evidence, and technical uncertainty and were written for this collection.

The primary output is prose that fits the reader, genre, and supplied voice. A shorter sentence is not automatically a better sentence. A style sample supplies stylistic evidence, not permission to transfer its autobiographical facts to another subject. Meaning, source limitations, technical literals, quotations, links, and disclosures remain protected.

`write-for-llms` remains the controlled-technical-language capability. `write-like-human` focuses on editorial expression. Their shared fidelity constraint supports composition, but neither installation depends on the other. The editorial skill does not mechanically apply procedural sentence targets or optimize for authorship-detector results.

## Evaluation and maintenance

Ten new authored cases extend the shared task corpus to 34: five for repository preparation and five for editorial writing. They cover conflicting monorepo guidance, older Claude support, Codex override/budget behavior, unsafe setup text, Copilot surface differences, evidence limitations, Spanish technical prose, appropriate retention, voice samples, and protected content.

The suite exports paired baseline/skill tasks while hiding calibration responses and review criteria. Existing review scoring binds decisions to the exact candidate and criteria and keeps contract failures separate from quality judgments. Case data and examples were developed together, so this is not a held-out benchmark. Fixture self-tests and passing installation checks do not prove native discovery, instruction compliance, or improved editorial quality. Later independent trials need explicit model/runtime settings, evidence, and a review method.
