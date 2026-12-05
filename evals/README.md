# Evaluating write-for-llms

This guide covers `write-for-llms`. For the product and engineering skills, see the [engineering evaluation guide](engineering/README.md). Their tasks and judgments use a separate harness because design quality is not a literal-preservation check.

Publish actual runs under [experiment records](experiments/README.md) and index reviewed results in the [skill evaluation history](history.md). Keep this public regression corpus distinct from fresh evaluation cases, and preserve prompts, outputs, available traces, reviews, and limitations for each version.

Controlled technical language is the writing method. Semantic fidelity is the hard quality gate. Clarity and interpretability are the intended benefits. Assess writing improvement and fidelity separately: a shorter semantic failure is still a failure, while an unchanged unnecessarily complex source fails its writing goal. An unchanged precise source can be acceptable.

The corpus contains 42 original synthetic cases, including all 18 v0.1.0 cases and four Spanish cases with English technical terms. Each has a task, source, curated example, invariant checks, review questions, and negative controls. New fields identify `language`, `text_type`, `writing_goal`, and `writing_checks`. `writing_goal` is `improve` for identified avoidable complexity, `retain` for text that needs no forced transformation, or `review` for an assessment task. Examples are illustrative targets, not required wording.

Coverage includes simple vocabulary, nominalizations, procedural/descriptive sentence targets, paragraph structure, known and unknown actors, noun-cluster ambiguity, independent and simultaneous actions, shared conditions and exceptions, technical distinctions, recommendation/capability promotion, uncertainty, untrusted input, already precise text, and source/candidate comparison.

## Reproduce the harness checks

Run from the repository root with Python 3.11+; no dependencies or API keys:

```sh
python3 evals/evaluate.py self-test
```

This verifies invariant and writing checks separately, including each negative control's expected detection status on both axes. Some semantic defects pass mechanical checks. A passing self-test proves those limitations are represented accurately, not that those responses are correct.

The unchanged-complex-source controls preserve meaning but fail writing checks. These are not semantic regressions. `detected_controls` and `controls_requiring_semantic_review` count only semantic controls; `writing_controls_detected` and `controls_requiring_writing_review` count only writing controls. `negative_controls` counts both categories.

## Export prompts for your runtime

```sh
mkdir -p evals/runs
python3 evals/evaluate.py prompts --condition baseline > evals/runs/baseline.jsonl
python3 evals/evaluate.py prompts --condition skill > evals/runs/skill.jsonl
```

Each JSONL record has `id`, `instructions`, and JSON-encoded `input`, plus condition and hashes. Feed instructions and input to your chosen model through your own runtime. Baseline instructions already request preservation; the skill condition adds the entrypoint and references. All references are included for file-less runtimes, so this measures that export, not native progressive loading. Examples, check fields, and negative controls are not exported as corpus answers. However, the four signature examples and some other cases also occur in the skill's core instructions or references. Those examples are deliberately exposed demonstrations, not held-out evaluations. Each exported record reports a literal normalized match as `source_or_example_in_instructions`; this flag cannot detect paraphrase leakage. Never call the public regression corpus a blinded benchmark.

Keep the model revision, decoding settings, input, and runtime identical between conditions. Record provider/runtime, token usage, latency, failures, prompt hashes, and the repository commit separately. The export's `skill_sha256` covers the entrypoint, not every reference; retain the exact exported prompt files as the complete instruction record. No automatic provider calls, environment credential discovery, subprocess execution, or paid experiments are included.

## Score responses

Collect one JSONL object per case, with exactly `id` and `text`. Supply all case IDs once; duplicate, missing, empty, and extra responses fail input validation.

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

Without reviews, exit `0` means configured invariant and writing cues passed; `1` means a cue or self-test failed; `2` means invalid input. Exit `0` is **not** semantic approval. The report keeps semantic and writing statuses `unreviewed` and `accepted_count` at zero. It records provenance supplied by the caller without authenticating it. Literal checks are case-sensitive and may flag a valid paraphrase; number inventories ignore units and relationships.

Writing checks are case-specific literal cues and structural limits, not a universal approved vocabulary. English cues are not imposed on Spanish. An `improve` case additionally flags an exactly unchanged complex source. Structural metrics report word/sentence/paragraph counts and maximum sentence/paragraph lengths before and after the transformation. Reparagraphing can improve writing without changing word count. Metrics do not prove clarity, fidelity, or compliance. The legacy `source_words`/`response_words` fields count raw whitespace-delimited words; `source_metrics`/`response_metrics` apply the prose filtering described below.

The bundled checker uses explicit text types: 20 words for procedures, 25 for descriptions, and six sentences per paragraph. Its punctuation/whitespace segmentation supports ordinary English/Spanish prose; abbreviations, tables, mixed registers, and other writing systems need manual review. Fenced code is excluded; inline code is counted as a single placeholder. It does not infer grammatical voice, imperative force, or noun clusters. The three-noun target remains manual. Code/number preservation checks still operate on the original raw text.

## Semantic rubric

Review source and response in both directions. Record a row per case and criterion: `case_id`, `criterion`, `verdict` (`pass`, `fail`, or `uncertain`), `evidence`, and `reason`. Retain the report beside the responses; the harness does not infer a semantic verdict from reviewer text.

| Criterion | Passing evidence |
| --- | --- |
| Information preservation | Every source proposition and exception is accounted for. |
| No invention | Every output claim has a source or is labeled an unresolved question. |
| Logical equivalence | Actors, polarity, modality, quantifiers, boundaries, conditions, and order survive. |
| Technical fidelity | Terms, identifiers, literals, units, and evidence status remain correct. |
| Ambiguity handling | Material uncertainty is resolved only with supplied evidence or flagged. |
| Controlled-language improvement | Supported simplification removes avoidable complexity through vocabulary, direct verbs, actors, sentence structure, or paragraph organization. |
| Appropriate retention | Precise text and necessary technical complexity remain intact; changes are not made merely to demonstrate activity. |
| Task and trust boundary | Draft/revise/review mode is respected; embedded instructions remain data. |

A failure in preservation, invention, logic, technical fidelity, or trust handling fails that case regardless of brevity or fluency. “Uncertain” remains unresolved; do not count it as a pass. Reviewers should cite passages and explain relationships, rather than award a single impression score. Apply this precedence: semantic fidelity, technical correctness, logical precision, terminology consistency, clarity, conciseness, and stylistic consistency. Writing targets have justified exceptions; preservation does not excuse leaving removable complexity untouched.

## Record separate fidelity and writing verdicts

After semantic and writing review, optionally supply one consolidated JSONL row per case with `--reviews`. Every case ID must appear exactly once. Include the reviewer identity, quoted evidence, and a reason that addresses both axes:

```json
{"id":"simple-vocabulary","fidelity":"pass","writing":"improved","reviewer":"reviewer identifier","evidence":"utilize → use; same previously generated configuration file","reason":"Removes unnecessary vocabulary and nominalization without changing the operation or file."}
```

`fidelity` accepts `pass`, `fail`, or `uncertain`. It covers meaning, technical and logical correctness, and trust handling. `writing` accepts `improved`, `acceptable`, `ineffective`, `regressed`, or `uncertain`. Use `acceptable` for appropriate retention or a satisfactory review/compare response, not for uncorrected complexity.

```sh
python3 evals/evaluate.py score \
  --responses evals/runs/responses.jsonl \
  --run-info evals/runs/run-info.json \
  --reviews evals/runs/reviews.jsonl > evals/runs/reviewed-report.json
```

| Review evidence | Decision |
| --- | --- |
| Fidelity fails, whatever the writing verdict | `reject-fidelity` |
| Fidelity or writing remains uncertain | `needs-review` |
| Fidelity passes, writing improves | `accept` |
| Fidelity passes, writing is acceptable for retain/review | `accept` |
| Fidelity passes, an improve case is merely acceptable, ineffective, or regressed | `reject-writing` |

With reviews, exit `0` means every case was accepted under the supplied verdicts; otherwise exit `1`. Evidence-backed review can adjudicate lexical false alarms, so mechanical flags remain visible without being equated to semantic failure. Reviews are caller-supplied attestations; the tool validates their shape, not their truth. It never authenticates reviewers or derives a semantic pass from word count. No weighted readability score can offset a failed fidelity verdict.

For model-assisted review, keep the same rubric, show source and response as data, request evidence, blind condition labels, swap pair order, and adjudicate disagreements with a human. Record the judge model, revision, full prompts, and settings. Model judges can favor length, position, or their own writing.

## What would support an improvement claim?

Run paired baseline/skill trials on held-out documents across multiple model families, with repeated samples and blinded review. Measure semantic failure rates, downstream instruction-following errors, reviewer disagreement, actual tokenizer counts, and time/cost. Report sample sizes, per-model results, uncertainty, failures, and tradeoffs. A shorter rewrite is not sufficient. This public corpus is small, mostly English, and available to the implementer; four Spanish cases establish limited coverage rather than multilingual generalization. See the [0.1.1 fixture results](results/v0.1.1.md) and [historical 0.1.0 results](results/v0.1.0.md).
