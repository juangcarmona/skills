# Repeated boundary cases

Prepared on 2026-12-05 after the owner approved advisory installation metadata and another evaluation batch. This series evaluates design-architecture 0.1.2, prepare-repo-for-ai 0.1.1, manage-product 0.1.1, and write-for-llms 0.1.2. Metadata and versions changed; recipe bodies did not. The frozen source commit and complete bundle hashes are in the manifest.

## Design

Four newly worded cases target boundaries exposed by the first pilot: inbound event durability and stale tooling evidence; personal/project/cloud scope and name collisions; product authority and uncertain priorities; and Spanish modality, simultaneous actions, exceptions and necessary conditions. Tasks contain operational facts rather than a list of desired answers. Case selection follows prior findings, so this is not an untouched held-out benchmark. The remaining six skills are outside this batch.

Run each case with Luna and Terra, with and without its skill, in three fresh-context attempts: 48 generation turns. Use requested aliases gpt-6-luna and gpt-6.1-terra, low reasoning effort, fork_turns=none, at most three active children, a 450-word response target, no automatic retries, and a 60-minute overall ceiling. The collaboration tool exposes no hard generation-token cap, separately priced cost or immutable provider snapshot ID. Do not configure another endpoint or discover credentials.

Baseline and skill conditions have identical task inputs and restrictions. The skill condition includes the complete entrypoint and bundled Markdown references. The only allowed executor tool operations are reading its request and writing its response. A final saved-path claim is allowed only after writing the actual artifact; if writing is unavailable, return actual task content for verbatim capture. Preserve missing-output incidents and every attempt. Separate directories and new conversations provide procedural isolation; host tools, filesystem and ambient instructions remain shared. This is not a security sandbox, native loading test, or implementation trial.

Freeze cases, rubric and protocol hashes before launch. Execute no candidate code in this batch. The three repetitions observe variation on one case; they are not three independent task samples or evidence of population reliability.

## Review

Three independent gpt-6.1-sol contexts receive 16 anonymous responses each plus two known calibration responses. Assignment balances model and condition within the case/repetition slices assigned to a reviewer. Reviewers receive task facts and criteria, without model, condition, repetition, skill instructions, prior scores, or calibration labels. Retain the assignment map and packet hashes. Different reviewers may have different severity thresholds; preserve that limitation rather than infer a skill effect from reviewer identity.

Mandatory gates use pass/fail/uncertain. Five quality dimensions use 0–4 anchored levels; their total divided by two produces a 0–10 quality score in half-point increments. A failed gate gives effective score zero, uncertainty gives no effective score. Keep raw quality, decisions and quoted evidence. A proposed check is not a claim of execution. Allow ties and report weak fixtures. Check calibration, completeness, arithmetic and evidence relationships before interpreting results; human acceptance is not performed.

The finer rubric and new cases start a separate comparison series. Do not subtract these scores from first-pilot scores or attribute changes to metadata. Publish all repetition scores, gate counts, paired deltas, and inconclusive outcomes by model and skill. A mean or median cannot hide a critical failure. Compare actual retained outputs, not word counts or acronym presence.

## Records

Preserve original prompts, responses, invocations, observed aliases, available runtime timing/usage, filtered public tool events, blind packets, complete reviews, calibration labels, derived scores and limitations. Exclude private ambient messages, account/rate-limit data and internal reasoning from host transcripts. Capture fallback responses verbatim and disclose the delivery path. Keep historical versions and the first pilot unchanged. Recommendations to refine skills require an observed reproducible problem; this batch does not authorize automatic publication, installation into user profiles, or unrelated runtime changes.
