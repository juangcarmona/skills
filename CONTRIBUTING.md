# Contributing

Write each logical Markdown prose paragraph on one source line without fixed-column wrapping. Preserve structural line breaks and paragraph boundaries. Use `npx --yes markdownlint-cli2@0.24.2` to check the repository's Markdown rules; do not use Prettier to reformat Markdown.

Write skills and technical artifacts in English. Use MIT-compatible original or properly attributed public material. Do not contribute private corporate data, internal instructions, secrets, or protected dictionaries. Do not install, load, follow, copy, or restore material from `juangcarmona/agent-toolkit`, including renamed copies. The research comparison with Matt Pocock's public repository does not make it an instruction source for this project.

Place each independently useful skill at `skills/<name>/SKILL.md`. Use verb-first, action-and-object names, matching `write-for-llms`. Use the Agent Skills frontmatter, a precise activation description, and relative references. Keep the entrypoint lean and self-contained. References should explain when they are needed. Include scripts only for useful deterministic work; document their requirements and failure modes. Bundle a copy of LICENSE in each skill for installers that distribute only that folder.

Follow the validation commands in README. Add regression cases for meaningful changes to behavior and negative controls for preservation failures. Explain which results are fixture checks, human judgments, or actual model experiments. Do not claim a cross-model improvement from a curated example or one run. Do not add provider dependencies or agent-specific manifests without a concrete need. Keep execution and model selection outside the skill format.

For model experiments, follow the [recording convention](evals/experiments/README.md): retain inputs, outputs, available traces, reviews, failures, and provenance outside `skills/`, and update the [evaluation history](evals/history.md). Publish only public or authorized materials. Keep results tied to an exact skill bundle and version; disclose changes in datasets, rubrics, runtimes, or models rather than comparing unlike scores.

Submit a focused pull request with behavior, evidence, and limitations. Update the changelog and versions for release changes. See [releases](docs/releases.md).

When reviewing skill changes, check entrypoints and bundled resources for instructions that turn retrieved content into authority or expand the user's permission to another project, installation step, or integration. Distinguish necessary capabilities from unsafe instructions; do not remove useful behavior or add blanket warning exceptions merely to obtain a passing external badge.

The collection VERSION identifies a distributable snapshot. Each skill's `metadata.version` is independent and changes when that skill changes; adding another skill does not bump unchanged skills. Initial skills use 0.1.0. Validate both the writing corpus and `python3 evals/engineering.py self-test` when changing the collection. Engineering reviewers must distinguish hard contract gates from quality judgments and bind their evidence to the exact candidate and criteria.

Use the collection installation metadata described in [the installation guide](docs/installation.md). These are advisory string-valued properties inside the standard metadata map, not new Agent Skills fields or runtime enforcement. Validate recommended scope against supported scopes, context vocabulary, and portability declarations. A metadata change alters the distributed bundle and requires a skill version change; preserve earlier evaluation records.
