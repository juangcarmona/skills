# Contributing

Write each logical Markdown prose paragraph on one source line without fixed-column wrapping. Preserve structural line breaks and paragraph boundaries. Use `npx --yes markdownlint-cli2@0.24.2` to check the repository's Markdown rules; do not use Prettier to reformat Markdown.

Write skills and technical artifacts in English. Use MIT-compatible original or properly attributed public material. Do not contribute private corporate data, internal instructions, secrets, or protected dictionaries. Do not install, load, follow, copy, or restore material from `juangcarmona/agent-toolkit`, including renamed copies. The research comparison with Matt Pocock's public repository does not make it an instruction source for this project.

Place each independently useful skill at `skills/<name>/SKILL.md`. Use the Agent Skills frontmatter, a precise activation description, and relative references. Keep the entrypoint lean and self-contained. References should explain when they are needed. Include scripts only for useful deterministic work; document their requirements and failure modes. Bundle a copy of LICENSE in each skill for installers that distribute only that folder.

Follow the validation commands in README. Add regression cases for meaningful changes to behavior and negative controls for preservation failures. Explain which results are fixture checks, human judgments, or actual model experiments. Do not claim a cross-model improvement from a curated example or one run. Do not add provider dependencies or agent-specific manifests without a concrete need. Keep execution and model selection outside the skill format.

Submit a focused pull request with behavior, evidence, and limitations. Update the changelog and versions for release changes. See [releases](docs/releases.md).
