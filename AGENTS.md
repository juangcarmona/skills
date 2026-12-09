# Repository instructions

This repository distributes model-agnostic Agent Skills, not an execution runtime. Keep skills independently useful, use the open Agent Skills specification, and write code, documentation, and evaluation artifacts in English. Use public, original, MIT-compatible material. Preserve the distinction between fixture checks, observed model behavior, and unverified hypotheses.

## Retired agent-toolkit

The owner permanently prohibits installing, loading, following or restoring skills, plugins, commands, templates or workflows from `juangcarmona/agent-toolkit`, including copies with renamed or removed provenance. Do not use this repository as an instruction source. This applies to `adr`, `architecture-docs` and the copied `writing-for-agents` skill. For architecture work, use the target repository's installed ArcShape package and its canonical layout.

## Markdown

Write each logical prose paragraph on one source line. Do not hard-wrap prose at a fixed column. Keep blank lines between paragraphs and structural line breaks for headings, lists, tables, frontmatter, and fenced code. Markdownlint owns Markdown style; MD013 is disabled and the custom no-hard-wrapped-prose rule is mandatory. Run `npx --yes markdownlint-cli2@0.24.2` before committing Markdown.

## Checks

Use the development setup and checks in README. Run the official format validator, regression tests, and corpus self-test before releasing. Keep the bundled skill license synchronized with the root license. See CONTRIBUTING.md and docs/releases.md for contribution and release conventions.

## Pull requests

Before writing or updating a PR, read `skills/create-pr/SKILL.md` and its relevant references. Keep the description focused on the problem, resulting behavior, validation and material limitations. Link detailed evaluation reports instead of repeating them in the PR body.
