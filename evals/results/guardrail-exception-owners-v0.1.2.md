# Guardrail exception ownership — 0.1.2

The [0.1.1 transfer experiment](../experiments/2026-12-06-transfer-and-artifacts/report.md) repeats an omission: a proposal assigns a handler/control owner while leaving the deliberately retained trusted pipeline's exception without explicit responsibility. This patch distinguishes those responsibilities, preserves supplied roles and marks unknown ownership instead of inventing an organizational security function or approval policy.

The development corpus adds `security-guards-existing-exception-owner` and `security-guards-unknown-exception-owner`, each with an author-labeled negative control. These are authored regression fixtures, not observed model behavior. The engineering self-test validates their structure and labels; semantic effectiveness still needs independent behavioral review. The corpus now contains 68 cases across sixteen skills.

Validation uses the official format/link validator, the existing regression suite, both corpus self-tests, packaging and Markdownlint. The exact results are retained in the autonomous experiment's [local validation receipt](../experiments/2026-12-07-autonomous-worker/validation.json). That experiment evaluates a different skill and provides no behavioral score for this patch. Preserve all earlier experiment records and scores. No release publication or general efficacy claim follows.
