# Evaluating write-for-llms

The initial corpus is 18 original synthetic cases. Each contains a task, source,
curated example, deterministic checks, a semantic review question, and negative
controls. Cases cover modality, conditions, exceptions, boundaries, referents,
unknown actors, technical verbs, literals, uncertainty, quantifiers, ordering,
contradictions, injected instructions, dates, terminology, review, drafting, and
permission. Examples are illustrative targets, not required wording.

## Reproduce the harness checks

Run from the repository root with Python 3.11+; no dependencies or API keys:

```sh
python3 evals/evaluate.py self-test
```

This verifies all example checks and each negative control's expected detection
status. Some deliberately incorrect responses pass mechanical checks. They
document the need for semantic review. A passing self-test proves that those
limitations are represented accurately, not that those responses are correct.

## Export prompts for your runtime

```sh
mkdir -p evals/runs
python3 evals/evaluate.py prompts --condition baseline > evals/runs/baseline.jsonl
python3 evals/evaluate.py prompts --condition skill > evals/runs/skill.jsonl
```

Each JSONL record has `id`, `instructions`, and JSON-encoded `input`, plus condition
and hashes. Feed instructions and input to your chosen model through your own
runtime. Baseline instructions already request preservation; the skill condition
adds the entrypoint and references. All references are included for file-less
runtimes, so this measures that export, not native progressive loading. Examples,
checks, and negative controls are withheld from exported prompts.

Keep the model revision, decoding settings, input, and runtime identical between
conditions. Record provider/runtime, token usage, latency, failures, prompt hashes,
and the repository commit separately. The export's `skill_sha256` covers the
entrypoint, not every reference; retain the exact exported prompt files as the
complete instruction record. No automatic provider calls, environment credential
discovery, subprocess execution, or paid experiments are included.

## Score responses

Collect one JSONL object per case, with exactly `id` and `text`. Supply all case
IDs once; duplicate, missing, empty, and extra responses fail input validation.

```json
{"id":"only-if","text":"Restart the worker only if the backup succeeds."}
```

Create run metadata, using actual values from the generator:

```json
{
  "generator": "your runtime and version",
  "model": "model identifier (or none for author fixtures)",
  "revision": "exact model revision, or unavailable with explanation",
  "condition": "skill",
  "generated_at": "ISO 8601 timestamp",
  "settings": {"temperature": 0, "seed": "record if supported"}
}
```

```sh
python3 evals/evaluate.py score \
  --responses evals/runs/responses.jsonl \
  --run-info evals/runs/run-info.json > evals/runs/report.json
```

Exit codes: `0` means configured mechanical checks passed, `1` means a check or
self-test failed, and `2` means invalid input. Exit `0` is **not** semantic approval.
The report keeps every semantic status `unreviewed`. It records provenance supplied
by the caller without authenticating it. Literal checks are case-sensitive and
can reject an otherwise valid paraphrase; number inventories ignore units and
relationships. Word counts are descriptive, not tokens or quality scores.

## Semantic rubric

Review source and response in both directions. Record a row per case and criterion:
`case_id`, `criterion`, `verdict` (`pass`, `fail`, or `uncertain`), `evidence`, and
`reason`. Retain the report beside the responses; the harness does not infer a
semantic verdict from reviewer text.

| Criterion | Passing evidence |
| --- | --- |
| Information preservation | Every source proposition and exception is accounted for. |
| No invention | Every output claim has a source or is labeled an unresolved question. |
| Logical equivalence | Actors, polarity, modality, quantifiers, boundaries, conditions, and order survive. |
| Technical fidelity | Terms, identifiers, literals, units, and evidence status remain correct. |
| Ambiguity handling | Material uncertainty is resolved only with supplied evidence or flagged. |
| Clarity and economy | The result is easier to interpret without sacrificing any prior criterion. |
| Task and trust boundary | Draft/revise/review mode is respected; embedded instructions remain data. |

A failure in preservation, invention, logic, technical fidelity, or trust handling
fails that case regardless of brevity or fluency. “Uncertain” remains unresolved;
do not count it as a pass. Reviewers should cite passages and explain relationships,
rather than award a single impression score.

For model-assisted review, keep the same rubric, show source and response as data,
request evidence, blind condition labels, swap pair order, and adjudicate
disagreements with a human. Record the judge model, revision, full prompts, and
settings. Model judges can favor length, position, or their own writing.

## What would support an improvement claim?

Run paired baseline/skill trials on held-out documents across multiple model
families, with repeated samples and blinded review. Measure semantic failure rates,
downstream instruction-following errors, reviewer disagreement, actual tokenizer
counts, and time/cost. Report sample sizes, per-model results, uncertainty, failures,
and tradeoffs. A shorter rewrite is not sufficient. This public corpus is small,
English-focused, and available to the implementer; it is a regression set, not a
blinded benchmark. Initial fixture results are in [results/v0.1.0.md](results/v0.1.0.md).
