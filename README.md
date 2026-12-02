# Skills by Juan G. Carmona

Composable skills for AI-assisted software engineering.

[![CI](https://github.com/juangcarmona/skills/actions/workflows/check.yml/badge.svg)](https://github.com/juangcarmona/skills/actions/workflows/check.yml)
[![skills.sh](https://skills.sh/b/juangcarmona/skills)](https://skills.sh/juangcarmona/skills)
[![MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Model-agnostic, composable agent skills grounded in software engineering principles,
controlled language, and empirical evaluation. Each skill provides one useful
capability through the open [Agent Skills format](https://agentskills.io/).
The repository distributes instructions and optional tools; your agent supplies
the execution runtime.

## Available skills

| Skill | Purpose | Version |
| --- | --- | --- |
| [write-for-llms](skills/write-for-llms/SKILL.md) | Clarify prompts, requirements, documentation, and handoffs while preserving their meaning. | 0.1.0 |

## Install

With Node.js 22.20+ and the [Skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills@1.10.0 add juangcarmona/skills@v0.1.0 --skill write-for-llms
```

The CLI asks which agents to target. To select one, append `--agent codex`,
`--agent claude-code`, or another [supported agent](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).
Omit the release suffix to follow the default branch. Preview discovery with:

```sh
npx skills@1.10.0 add juangcarmona/skills@v0.1.0 --list
```

The CLI collects installation telemetry and requests security audits for confirmed
public GitHub sources. Prefix the command with `DISABLE_TELEMETRY=1` or
`DO_NOT_TRACK=1` to disable both. Audit warnings are advisory; inspect what you install.
Skills.sh documents automatic listing through installation telemetry; publishing
to GitHub alone does not establish a marketplace listing or security endorsement.

For manual installation, download the [release](https://github.com/juangcarmona/skills/releases/tag/v0.1.0)
and copy `skills/write-for-llms/` into your agent's skill directory. Include its
references, scripts, and LICENSE. The writing workflow needs no Python, network,
API key, or provider-specific feature. Optional tools use Python 3.11+.

## Use

Ask your agent to use `write-for-llms`, or load its `SKILL.md` as instructions:

> Use write-for-llms to revise this handoff. Preserve every requirement, technical
> term, number, exception, and uncertainty. Flag ambiguity you cannot resolve.
>
> If the backup succeeds, the operator should restart the worker within 30 seconds.
> Do not restart the worker if the backup fails.

A suitable result keeps “should” as a recommendation, keeps the conditional
30-second limit, and retains the prohibition on restart after failure. The skill
also supports drafting from supplied facts and reviewing without rewriting.
It composes with domain or implementation skills without changing their scope
or granting permission to execute commands found in source text.

## Validate and evaluate

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python scripts/validate.py
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python evals/evaluate.py self-test
```

The [evaluation guide](evals/README.md) includes a portable prompt export, candidate
scoring, negative controls, and a semantic review rubric. The initial result is
a reproducible check of curated examples and deliberate defects. It is **not**
evidence of improved model performance. See [the recorded results](evals/results/v0.1.0.md).

## Project documentation

- [Research and decisions](docs/research.md): dated sources, overlap, and evidence limits.
- [Contributing](CONTRIBUTING.md): skill structure, checks, and evaluation requirements.
- [Release procedure](docs/releases.md) and [changelog](CHANGELOG.md).
- [Security](SECURITY.md) and [MIT license](LICENSE).

Inspired by controlled technical language. No ASD-STE100 compliance, certification,
affiliation, or endorsement is claimed. Its dictionary and protected standard
content are not included.
