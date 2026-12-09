# Skill-authoring preparation review

This report covers the prepared prototype and offline tools, not a model comparison. No generator or reviewer was invoked. There is no behavioral score, winner, measured cost advantage, or basis to replace the existing creator yet. The [protocol](plan.md), [frozen inputs](manifest.json), and [pinned upstream provenance](upstream.json) define the pending comparison.

## Candidate and source review

The original write-skills 0.1.0 [candidate](candidate.md) has 51 source lines and 748 whitespace-separated words, including metadata. It describes create, refine, review, and evaluate modes with distinct outputs. Its procedure covers activation, required results, dependency-driven steps, precise terms, exact literals, conditional references, existing authority, and proportionate verification. These are source observations, not proof that a model follows them.

The three author-designed cases challenge a new skill's incomplete runtime inputs and permission boundaries, refinement without command or failure-contract loss, and review without unnecessary edits. The candidate contains relevant instructions for each, but only actual outputs can establish whether those instructions work. The evaluate mode remains outside this first behavioral comparison.

## Executed preparation checks

- Official Agent Skills validation and the installed skill-creator quick validator pass for the materialized candidate; its MIT license matches the root license.
- All 85 repository regression tests pass. Five new tests cover paired export, hidden review material, frozen-source failures, resource collisions, path confinement, no overwrite of retained packets, format/license validity, and unreviewed output remaining unreviewed.
- Both existing corpus self-tests pass. They retain their separate populations: 90 engineering cases and 42 writing cases. This experiment's three cases do not change either public corpus.
- Preparation with the eighteen exact upstream files produces nine packets. Corresponding task objects and task hashes are identical across conditions; instruction hashes differ. Criteria and calibration responses are excluded from generation packets.
- Normal Skills CLI discovery still lists eighteen skills and excludes write-skills. The skill-only archive remains byte-identical to published v0.2.1: SHA-256 `9957eb03f33a53b9df7945fe98965ab8f4901ad7343ceee9e3a2c959f6a71a7b`.

| Condition | Packets | Injected instruction bytes, UTF-8 |
| --- | --- | --- |
| Anthropic creator | 3 | 45,343 |
| Anthropic creator + write-for-llms | 3 | 72,698 |
| Standalone prototype | 3 | 5,422 |

These sizes include the common instruction prefix, entrypoint, and all Markdown references supplied by the existing exporter. They exclude task inputs and on-demand non-reference resources. Bytes are not model tokens or evidence of better behavior. All three conditions still need execution under the same runtime and review criteria.

## Preparation incident and remaining limits

The first Markdownlint run included staged upstream copies under ignored `evals/runs/`; that tool does not automatically inherit Git's exclusions. Upstream Markdown failed this repository's style rules. The packets were moved unchanged to `dist/`, which both Markdownlint and repository link validation exclude. The documented preparation command now uses that location; upstream source hashes and instruction bytes remain unchanged. No third-party instructions were rewritten to make the check pass.

The final repository Markdown check and official format/link check pass. No provider credential or external execution service was configured. The initial twelve-context proposal was superseded before execution by the protocol amendment below; no budget was consumed or authorized by either preparation change. The collection stays at v0.2.1, with no change to installed skills.

## Protocol amendment before execution

The [amended plan](plan.md) replaces the initial single-attempt, authoring-only proposal with repeated authoring and actual use of generated skills. It keeps all three original authoring cases, candidate bytes and comparator instructions unchanged. Four public [consumer probes](downstream-cases.json), including a positive review calibration response, specify expected outcomes; these are authored labels, not observed successes.

The full proposed population is 36 authoring trials, 48 consumer trials, 24 independent blind panels and two calibration contexts, starting with a 29-context feasibility phase. Exact model profiles, phase counts, aggregate limits and API reference prices are recorded in the manifest. The preferred Codex CLI 0.172.0 runtime has not been qualified for delivery, isolation or pre-call enforcement. Account access, actual billing/subscription allowance, inspector stub, reviewer delivery template and realized schedule remain preflight work. There is no model execution or behavioral result in this amendment.

The amendment passes the official format/link check, all 85 regression tests and both existing corpus self-tests. An offline consistency check verifies all 17 frozen local hashes, the four consumer-probe bindings, phase/full-population token and request arithmetic, and API reference-cost calculations. Re-preparation produces the same nine generator packet payloads with no consumer inputs or expected answers exposed. No model was invoked by those checks.
