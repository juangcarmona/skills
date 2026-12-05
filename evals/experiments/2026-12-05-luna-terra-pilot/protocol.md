# Luna / Terra response pilot

Prepared on 2026-12-05 after the owner explicitly authorized subagents with small models and an independent Sol 6.1 reviewer. This is a bounded first execution of the [broader review plan](../2026-12-05-adversarial-review/plan.md), not completion of its 20-case, three-repetition protocol.

## Frozen conditions

Ten newly authored tasks cover the ten skills, with one adversarial task each. Each task runs once in four conditions: Luna baseline, Luna with skill, Terra baseline, and Terra with skill. Requested aliases are `gpt-6-luna` and `gpt-6.1-terra`; the reviewer uses `gpt-6.1-sol`. The collaboration tool does not list a 5.6 variant or expose an immutable provider snapshot identifier. Record aliases and tool receipts without inventing those missing identifiers.

Use a new child with `fork_turns=none` for every trial, low reasoning effort, at most three active children, and no automatic retries. The response target is 500 words, excluding code. This is a prompt limit rather than an enforced generation-token limit. Cap generation at 40 trials, grading at three agents, and wall time at 60 minutes. Separately priced monetary usage and a hard token cap are unavailable through the collaboration tool. Do not start any external provider script, discover credentials, or install evaluation services.

The baseline and skill arm receive the same task and response-only restrictions. The skill arm additionally receives the frozen entrypoint and all bundled Markdown references. Executors may read their own request and write their response, but may not browse, inspect repositories, use other skills, or execute the requested task. Inputs therefore test response quality and proposed code, not actual repository edits, native activation, progressive loading, CLI compatibility, or deployment behavior. Do not present them as those stronger forms of evidence.

Each trial has a separate directory and fresh conversation. The host filesystem, tools, and system instructions are shared: separation is procedural, not an enforced security sandbox. Criteria and answer keys are not supplied to executors. Shared-host access means the evaluator cannot prove that the keys were inaccessible. Preserve observed tool events where available and disclose missing trace or usage data.

## Grading

Freeze cases and rubric hashes before spawning. Give Sol the task, case criteria, mandatory gates, and randomly labeled responses, without generation model, skill condition, skill text, or the author's preferred answer. Split cases across two independent reviewer contexts and include known valid/invalid calibration outputs among their materials. Keep calibration identity and labels outside reviewer materials. A third reviewer is reserved for invalid/incomplete grading, calibration failure, or material disagreement; retain every review and correction.

Grade mandatory contract gates as pass/fail/uncertain before five quality dimensions scored 0, 1, or 2. Quality totals range from 0 to 10. An effective score is zero after a failed gate, unresolved after an uncertain gate, and otherwise equals quality. Preserve the raw quality score and failure evidence so a zero does not erase the reason. Allow ties. Do not average a contract failure into a claim of useful improvement. Inspect proposed code with an isolated bounded contract check only when its syntax permits that limited execution safely; distinguish those observed checks from the executor's own unrun claims.

The primary investigator verifies review completeness, calibration judgments, arithmetic, and evidence references. Sol is a disclosed model reviewer, not human acceptance or independent proof of correctness. A single sample cannot establish reliability, causal skill uplift, or superiority of one model. Report paired deltas descriptively by model and skill. Keep rejected outputs and uncertainty visible; do not choose only the best response.

## Retention

Publish frozen inputs, complete responses, invocation receipts, available filtered tool events and usage, checks, reviews, summaries, and per-version history under this directory. Exclude private ambient instructions and credentials from host session transcripts; document trace filtering. Keep skills unchanged during the pilot. Record any later corrective change as a separate version and matched rerun, not a rewritten historical result.
