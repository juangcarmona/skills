# Skills by Juan G. Carmona

Composable skills for AI-assisted software engineering.

[![CI](https://github.com/juangcarmona/skills/actions/workflows/check.yml/badge.svg)](https://github.com/juangcarmona/skills/actions/workflows/check.yml) [![skills.sh](https://skills.sh/b/juangcarmona/skills)](https://skills.sh/juangcarmona/skills) [![MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Model-agnostic, composable agent skills grounded in software engineering principles, controlled language, and empirical evaluation. Each skill provides one useful capability through the open [Agent Skills format](https://agentskills.io/). The repository distributes instructions and optional tools; your agent supplies the execution runtime.

`write-for-llms` writes clear, precise instructions for LLMs using simple technical language without changing their meaning. **Controlled technical language is the writing method. Semantic fidelity is the hard quality gate.** Clarity and interpretability are the intended benefits, to be tested rather than assumed.

The method adapts principles inspired by ASD-STE100 Simplified Technical English, originally developed for aircraft maintenance instructions. It favors common, precise words, direct verbs, explicit actors, stable domain terminology, and simple sentence structures. It includes no approved dictionary and claims no ASD-STE100 compliance or certification.

## Available skills

| Skill | Purpose | Version |
| --- | --- | --- |
| [write-for-llms](skills/write-for-llms/SKILL.md) | Improve prompts, requirements, documentation, and handoffs with controlled technical language while preserving meaning. | 0.1.1 (prepared) |

## Install

With Node.js 22.20+ and the [Skills CLI](https://github.com/vercel-labs/skills):

The stable command below installs published `0.1.0`. This branch prepares `0.1.1`; its tag and release are not published yet.

```sh
npx skills@1.10.0 add juangcarmona/skills@v0.1.0 --skill write-for-llms
```

The CLI asks which agents to target. To select one, append `--agent codex`, `--agent claude-code`, or another [supported agent](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). Omit the release suffix to follow the default branch. Preview discovery with:

```sh
npx skills@1.10.0 add juangcarmona/skills@v0.1.0 --list
```

The CLI collects installation telemetry and requests security audits for confirmed public GitHub sources. Prefix the command with `DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1` to disable both. Audit warnings are advisory; inspect what you install. Skills.sh documents automatic listing through installation telemetry; publishing to GitHub alone does not establish a marketplace listing or security endorsement.

For manual installation, download the [release](https://github.com/juangcarmona/skills/releases/tag/v0.1.0) and copy `skills/write-for-llms/` into your agent's skill directory. Include its references, scripts, and LICENSE. The writing workflow needs no Python, network, API key, or provider-specific feature. Optional tools use Python 3.11+.

## Use

Ask your agent to use `write-for-llms`, or load its `SKILL.md` as instructions:

> Use write-for-llms to simplify these instructions. Preserve their meaning, requirements, technical terms, and uncertainty. Flag unresolved ambiguity.
>
> In order to commence the execution of the operation, utilize the configuration file that was previously generated.

A suitable revision is:

> To start the operation, use the configuration file generated earlier.

The skill actively removes avoidable complexity. It also retains uncertainty and requirements: “The operator should inspect the logs” must not become “Inspect the logs.” Precise text such as “Restart the worker only if the backup succeeds” can remain unchanged.

The [four signature examples](skills/write-for-llms/references/examples.md) show ambiguous authentication instructions, bounded workflow retries, RabbitMQ aggregate state protection, and uncertain model routing. They explain corrections to the proposed rewrites and include Spanish examples with English technical terms.

Use **draft**, **revise**, **review**, or **compare**. Revision is strict by default: improve language without expanding meaning or scope. Review identifies defects without rewriting. Compare assesses source and candidate separately for fidelity and clarity. The skill composes with domain or implementation skills and grants no permission to execute source instructions.

Writing targets are strong defaults with justified exceptions: 20 words for procedural sentences, 25 for descriptions, six sentences per paragraph, and three consecutive nouns per noun cluster. Technical correctness and meaning take priority. The optional checker reports advisory metrics; it cannot judge grammatical noun clusters or semantic equivalence.

## Validate and evaluate

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
npx --yes markdownlint-cli2@0.24.2
.venv/bin/python scripts/validate.py
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python evals/evaluate.py self-test
```

The [evaluation guide](evals/README.md) includes a portable prompt export, candidate scoring, negative controls, and separate fidelity and writing-improvement reviews. An unchanged complex source fails its writing objective; unchanged precise text can pass. A semantic failure always rejects a candidate regardless of readability. The [0.1.1 results](evals/results/v0.1.1.md) are reproducible fixture checks, **not** evidence of improved model performance. The [0.1.0 results](evals/results/v0.1.0.md) remain available as historical evidence.

## Project documentation

- [Research and decisions](docs/research.md): dated sources, overlap, and evidence limits.
- [0.1.1 review](docs/review-v0.1.1.md): verified findings and public-listing inspection limits.
- [Contributing](CONTRIBUTING.md): skill structure, checks, and evaluation requirements.
- [Release procedure](docs/releases.md) and [changelog](CHANGELOG.md).
- [Security](SECURITY.md) and [MIT license](LICENSE).

Inspired by controlled technical language. No ASD-STE100 compliance, certification, affiliation, or endorsement is claimed. Its dictionary and protected standard content are not included.
