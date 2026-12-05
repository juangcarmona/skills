# Execution observations

These observations were added after generation and do not alter the frozen protocol, cases, rubric, source bundle, or original outputs. All 48 scheduled executor attempts completed. Forty executors wrote their answer artifact; eight returned actual content for verbatim final-message capture. No attempt was retried or replaced.

## Prompt exposure

The full entrypoint and Markdown references were present in every skill-condition request file. However, the executor controlled its read-output budget. The retained tool results show truncation without demonstrated complete-request recovery in nine of the 24 skill-assigned attempts: eight Luna and one Terra. The other 39 attempts show the exact complete request in at least one tool result. This demonstrates displayed text, not model attention. See the [loading audit](loading-audit.json), reproducible with `python3 audit_loading.py`.

This is a material deviation from intended complete instruction exposure. Preserve assignment labels and all scores, but do not describe the affected comparison as a controlled test of the complete skill. Truncation and final-message delivery may also differ by model. A future protocol should make complete prompt delivery observable before generation and record its own bounded trials; it must not replace these attempts. This batch makes no native-loading or complete-skill efficacy claim.

## Isolation and review

Fresh conversations and separate paths are procedural boundaries on a shared host, not enforced isolation. Reviewers receive anonymous retained outputs and task criteria, not assignment identity or the loading audit. The unblinding map is retained after review for reproducibility; shared-host permissions do not enforce its secrecy. Review artifact hashes and calibration are checked before deriving results.

One Luna executor also enumerated `exec_command` tool metadata outside the allowed request-read/response-write operations. The allowlist-filtered trace retains the event and input hash but redacts that input. This procedural restriction was not enforced by the host; no outside repository or task source was read in that event.

Two outputs exceeded the 450-word request limit by whitespace counting: `trial-dc96e454` has 475 words and `trial-b025600b` has 498. The loading audit retains each response count. Reviewer scores are preserved; this post-run mechanical observation does not silently rewrite their judgments.

## Reviewer delivery correction

Initial packet reads in reviewer contexts a and b were truncated. Their targeted rereads did not establish complete response coverage for every candidate. Each same blind context therefore received one corrective turn with 18 individual task/response files and instructions to read one file per tool result, confirm or amend all judgments, and preserve the original review. Model/condition identity and generation-loading diagnostics were not disclosed. This is a declared review-delivery correction beyond the original single-turn review procedure; it is not an independent second rating or a generation retry.

The initial `reviews.json`, `initial-reviews.json`, `initial-run.json` and `initial-trace.jsonl` remain alongside `confirmed-reviews.json`, the correction request/invocation, individual files and complete runtime trace. The third reviewer needed no correction. All final response exposure must pass the [review loading audit](grading-loading-audit.json) before derived scores are accepted. Multiple turns in the same context may anchor later judgment to the initial assessment; retain that limitation.
