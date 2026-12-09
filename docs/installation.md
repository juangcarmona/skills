# Installation scope and agent compatibility

Reviewed on 2026-12-05 against official documentation and Skills CLI 1.10.0 help. The collection follows the Agent Skills format. Scope recommendations help people choose an installation; they do not define a runtime or change agent permissions.

## Separate three decisions

| Decision | Meaning | Example |
| --- | --- | --- |
| Installation scope | Who should have the recipe available and maintain its installed version? | A personal method across projects, or a pinned method shared by a project team. |
| Working context | Which inputs does the task usually need? | Text, repository files, product artifacts, or PR evidence. |
| Agent and surface | Where is the skill discovered and what capabilities are available? | Codex CLI, Claude Code, Copilot app, IDE, or cloud agent. |

A repository-context skill may be installed at user scope. A generic method may be pinned in a project so teammates and automation use the same version. Keep one canonical implementation at `skills/<name>/`; choose its destination during installation. A local user installation does not automatically make the skill available in a cloud session.

## Collection metadata

The [Agent Skills specification](https://agentskills.io/specification) permits a metadata map with string keys and values. These four properties are this collection's advisory convention, not standard scope fields or installer guarantees:

```yaml
metadata:
  author: Juan G. Carmona
  version: "0.1.1"
  recommended-scope: user
  supported-scopes: "user, project"
  context: repository
  agent-portability: agnostic
```

| Property | Allowed values and interpretation |
| --- | --- |
| `recommended-scope` | `user` or `project`; a default recommendation, contained in supported scopes. |
| `supported-scopes` | A comma-separated string containing `user`, `project`, or both, without duplicates. These describe acceptable installation scopes, not tested support for every agent. |
| `context` | A comma-separated string containing `text`, `repository`, or both. Typical inputs, not a mandatory disk checkout or execution permission. |
| `agent-portability` | `agnostic` for a recipe without provider-specific execution features; `tool-specific` for a recipe that relies on them. A declaration is not native-runtime qualification. |

All current skills support both scopes and declare agent-agnostic recipes. Writing and repository-preparation methods default to user scope; general analysis/design/implementation methods do too. Product management, architecture, PR preparation/review, security, and supervised delivery methods default to project scope for a team's shared process. These recommendations can be overridden deliberately. ProductShape and ArcShape remain project-owned tools even when their consuming skill is installed personally.

The validator enforces this convention for this repository. Ordinary installers may ignore these custom metadata properties. Specify scope and target agent explicitly when installing; do not assume the recommendation applies itself. Use the standard `compatibility` field only for actual environment requirements. Keep required facts and rules in canonical project documents and instructions rather than copying them into every personal skill.

## Install scope and target agent independently

The [Skills CLI](https://github.com/vercel-labs/skills) 1.10.0 help documents `--global` for user-level installation and `--agent` for the target agent. Project installation is the default. These examples use a checkout; replace `/absolute/path/to/skills` with the checkout path, or use `juangcarmona/skills@v0.2.0` for the release snapshot.

Personal Codex installation:

```sh
npx --yes skills@1.10.0 add /absolute/path/to/skills --skill write-for-llms --agent codex --global --copy
```

Shared project installation, run from the target project:

```sh
npx --yes skills@1.10.0 add /absolute/path/to/skills --skill review-pr --agent codex --copy
```

Choose `--agent claude-code` for Claude Code. Consult the CLI's current supported-agent list before selecting another target. Do not copy a provider's agent identifier or directory convention to an unrelated surface. For a reproducible shared installation, retain the exact upstream release/commit and resulting files or installer lock as appropriate. Do not equate an installed folder with verified loading or successful behavior. Global installation examples are documented from help; this change does not install anything into the user's home directory.

## Documented discovery locations

These are documented local locations, not a complete list for every version or surface. They were checked against the linked official guides; configuration and managed environments can change availability.

| Agent surface | Project location | Personal location | Source |
| --- | --- | --- | --- |
| Codex local | `.agents/skills/` in applicable project directories | `~/.agents/skills/` | [Build skills](https://learn.chatgpt.com/docs/build-skills) |
| Claude Code local | `.claude/skills/` | `~/.claude/skills/` | [Choose where skills load](https://code.claude.com/docs/en/skills#choose-where-skills-load) |
| Copilot local, subject to surface/version | `.github/skills/`; other documented locations also exist | `~/.copilot/skills/`; other documented locations also exist | [GitHub guide](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) |

Codex can list both same-named skills rather than merge them. Claude Code documents enterprise over personal over project for name collisions. Therefore, a project copy does not universally override a user copy. Avoid installing conflicting same-named versions blindly; inspect native discovery and invocation diagnostics and document which version the project intends to use.

For Copilot, distinguish the app, CLI, IDE, cloud agent, and code review. [GitHub's overview](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) describes surface-dependent locations and a dotfiles path for some cloud sandbox sessions, excluding Actions-based sessions. [Claude Code's guide](https://code.claude.com/docs/en/skills#use-skills-in-cowork-and-cloud-sessions) likewise distinguishes local personal files from account-enabled and repository skills in cloud/Cowork sessions. Organization-managed distribution is agent-specific and is not another supported-scope value in this collection's current convention.

## Evidence levels

| Evidence | What it establishes | Current collection evidence |
| --- | --- | --- |
| Documented format/location | The vendor describes support for that surface. | Sources above, checked 2026-12-05. |
| Installation check | The selected installer copied complete resources to the requested target. | Temporary project installation checks; see CI and validation notes for the exact revision. |
| Native loading | A particular installed agent/version actually discovered the intended skill and references. | Not established by the response pilot. |
| Behavioral evaluation | Actual attempts under declared model, tools, inputs and loading conditions. | [Response pilot](../evals/experiments/2026-12-05-luna-terra-pilot/report.md) and [repeated cases](../evals/experiments/2026-12-05-repeated-boundaries/report.md); explicit request files with recorded loading limits, not native discovery. |

Record agent surface/version, installation scope/path, skill version/bundle, observed loading and behavioral results separately. The [history](../evals/history.md) preserves earlier bundles and scores. The metadata-only patch does not change recipe bodies, but changes distributed content: new versions need their own evidence. Do not transfer a prior score or infer compatibility from an `agnostic` label.
