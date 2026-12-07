# Review recovery amendment

After the initial three review contexts completed, reviewer 3 produced invalid JSON: one evidence string contained a Python-style .replace expression. No code in that response is evaluated. The entire original raw response, parse failure, usage and packet remain retained and unscored. This is an infrastructure/schema failure, not a semantic verdict or a favorable-score exclusion.

Before a replacement review is dispatched, authorize one additional fresh Sol 6.1 medium context, input-only preflight plus scoring turn, on the exact same candidate packet. The only request change is its end marker. Do not provide original verdicts, repair suggestions or condition labels. Preserve original slot assignment and use slot 4 solely in place of unusable slot 3 for scoring. If recovery fails schema or calibration, stop and publish incomplete scores; do not retry again or choose reviewers by score. Total limits become 24 generators, four reviewer contexts, 56 turns, at most three active children, with the original 45-minute overall limit unchanged.

This post-generation amendment violates the initial three-reviewer/no-retry bound and must accompany every interpretation of the results. It does not alter any task, skill, generated answer, original review or prior experiment. Human adjudication remains unavailable.
