# Collection 0.2.1: release verification

Release date: 2026-12-09. This patch release includes [PR #14](https://github.com/juangcarmona/skills/pull/14), merged as `9e712556cf157527961038f8962f81e909df1c44`. It clarifies design-architecture adoption authorization and adds manual instruction/security review guidance. VERSION and current README installation commands identify 0.2.1; historical evidence retains its original versions.

## Scope

The collection retains eighteen independently installable skills and 70 distributed resources. Only design-architecture changes, from 0.1.2 to 0.1.3. Existing permission covers the project, installation steps, and managed capabilities authorized; CLI installation or initialization alone does not grant provider integration scope. Other skill versions, licenses, and resources are unchanged from 0.2.0.

The development corpora remain 90 engineering cases across seventeen skills and 42 separate writing cases. No new model experiment was run. Design-architecture 0.1.3 has no behavioral score and inherits none from 0.1.2. There is no claim of improved model efficacy or a changed external scanner verdict.

## Manual external-audit review

The public audit API was checked for all eighteen skills on 2026-12-09 at 06:29 UTC. All available provider statuses and timestamps match the [retained review and evidence index](../../docs/reviews/skills-sh-2026-12-09.md): 48 available results, with ten Snyk warnings and one Snyk failure, and six unavailable results. Two write-for-llms results remain dated December 2. Unavailable results are not passes.

The source-level review found the architecture E004 classification refers to authorization wording in the earlier bundle. Version 0.1.3 clarifies its scope, but no provider reanalysis confirms the new bundle. W011 and W013 capability warnings remain visible and assessed in the linked review. The release proceeds with this reviewed limitation; it does not advertise a clean external audit. Scanner integration remains outside CI.

## Distribution checks

Local checks passed: official format/version/license/link validation, 80 regression tests, both corpus self-tests, Markdownlint, reproducible packaging, and complete installation/copying. Verification used Python 3.14.4 and Node.js 22.22.1; CI also checks Python 3.11. All eighteen Codex-installed skill folders matched source byte for byte, and design-architecture installed independently for Claude Code with its resources. Telemetry-disabled checks did not request new public security audits.

The distributable assets are `skills-v0.2.1.tar.gz` and `SHA256SUMS`. The verified archive SHA-256 is `9957eb03f33a53b9df7945fe98965ab8f4901ad7343ceee9e3a2c959f6a71a7b`. The archive contains only skill resources and is compared with the checked source. GitHub publication, exact tag target, downloaded asset checksums, and installation from the immutable tag are verified at publication. This note does not claim publication before it occurs; the GitHub Release records the final target and publication state.

## Limits

Static, fixture, corpus, and installation checks establish distribution/tooling behavior. They do not prove native activation, successful resistance to prompt injection, or model efficacy. Skills.sh listing and cached provider reports remain separate from release publication and verified tag installation. No model provider, external scanner account, or live runtime is activated by this release.
