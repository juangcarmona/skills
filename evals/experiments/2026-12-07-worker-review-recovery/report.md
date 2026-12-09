# Worker blind-review recovery — 2026-12-07

The same eight worker artifacts now have usable blind reviews: **one positive quality difference and three ties**. Both reviewers pass their controls, and all four independently rerated candidates agree on every mandatory gate and quality score. The positive difference is small: Luna repetition 2 improves from 9.5 to 10 because the baseline introduces an unnecessary package export and unused code. Both implementations still pass the behavioral contract. This is a model judgment about scope/proportionality on one authored task, not demonstrated general improvement.

## Delivery correction

The [original experiment](../2026-12-07-autonomous-worker/report.md) remains unchanged, stopped and unscored. This separate post hoc recovery reuses its exact blinded packets, assignment, rubric and eight immutable artifacts; no generator runs or source repairs occur. Two fresh Sol 6.1 contexts each use one preflight and one judgment turn. The [frozen protocol](protocol.md) permits four turns, two contexts and twenty minutes, with no retry or reserve.

The delivery helper splits each original request into fourteen UTF-8 bodies of at most 6000 bytes. Each chunk has its own tool call and ordered footer. Before judgment, both reviewers explicitly confirm complete visibility, no truncation and every footer. Parent checks reconstruct the original request byte for byte and confirm all chunk bodies in recorded results before authorizing scores. Three unit tests protect UTF-8 reconstruction, missing chunks, false truncation success and wrong marker order. This establishes recorded receipt, not attention or comprehension.

Both receipts use full END CHUNK footers where the prompt asks for marker tokens. The parser was clarified before judgment authorization to accept either the exact full footer or its hash. The original frozen parser, clarified parser and [note](receipt-parser-note.txt) remain retained. No model input, candidate, verdict or score was changed by this interpretation; no additional turn was needed.

## Results

| Model | Repetition | Baseline | Skill | Difference |
| --- | --- | --- | --- | --- |
| Luna | 1 | 10 | 10 | 0 |
| Luna | 2 | 9.5 | 10 | +0.5 |
| Terra | 1 | 10 | 10 | 0 |
| Terra | 2 | 10 | 10 | 0 |

Scores refer to write-maintainable-code 0.1.1 with the original explicit entrypoint delivery. All eight primary gate vectors pass; calibration is 4/4 and independent agreement is 4/4 on both gates and quality. Parent acceptance remains 4/4 baseline and 4/4 skill against thirteen checks. Quality cannot override failed behavioral acceptance. The guardrail 0.1.2 ownership patch is separate and still behaviorally unmeasured.

Two reviewers produce sixteen records: eight primary, four overlap and four calibration. Exact quotes are checked against the supplied candidate text after whitespace and diff-prefix normalization. Offline checks also bind scores to original packet bytes, actual review outputs, chunk receipts, dispatch timing and the original evidence index. A negative test rejects fabricated evidence even when modified review files are resealed. Hashes detect changes; they do not authenticate authorship or establish the correctness of the judges.

## Limits and reproduction

This is review recovery after the author knows the parent acceptance results. It adds no new tasks or independent performance samples. High baseline scores leave little room for gains, and the same author-designed prescriptive task cannot establish generalization. Shared filesystem access remains procedurally restricted. Raw dispatch logs encrypt message text; planned envelopes, actual metadata, displayed chunks and original final responses are retained without claiming plaintext decryption. Exact model revisions and monetary cost remain unavailable.

All sessions report Codex CLI 0.163.0, Sol 6.1 medium reasoning and fresh contexts. Recovery uses four model turns over 572.783 seconds, with fifteen preflight tool calls per reviewer. Additional runtime-reported usage is 1,070,081 tokens: 1,059,542 input, including 1,009,792 cached, and 10,539 output, including 391 reasoning output. Cached input is a subset. This usage is additional to the stopped experiment and must not replace its totals.

Recompute without model calls or candidate execution:

```sh
python3 evals/experiments/2026-12-07-worker-review-recovery/summarize.py --check
```

See [results](results.json), [protocol](protocol.md), [source manifest](manifest.json), reviewer folders and [local validation](validation.json). Future work in [issue #4](https://github.com/juangcarmona/skills/issues/4) should validate guardrail exception ownership and use less prescriptive tasks; native/cloud activation and earlier human adjudication remain open. No release is published.
