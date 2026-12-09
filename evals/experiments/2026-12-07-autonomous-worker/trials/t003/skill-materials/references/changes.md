# Implement and refactor without losing contracts

Use this guide when modifying shared behavior, moving code, or resolving a conflict between a design and its implementation.

## Preserve a defect's context

Before changing a retry helper, inspect callers and determine what counts as an attempt, which failures permit repetition, and whether a previous call may already have succeeded. Preserve existing count semantics and the final error. Do not broaden retries to permanent errors merely to reduce branches.

A regression test should exercise the public behavior: the operation fails transiently, then succeeds; or it exhausts the allowed retries and returns the established failure. Assert externally visible attempts and outcomes when these are part of the contract. Do not copy the retry algorithm into the expected value.

## Make an extraction earn its place

Before:

```python
def total(order):
    return sum(line.price * line.quantity for line in order.lines)
```

A request to add a second caller does not by itself require a calculator interface, factory, and strategy registry. Reuse the existing function if its contract fits. If different rounding or discount rules emerge, establish whether they are different policies before forcing them into one configurable function.

When extracting shared knowledge, update all affected callers and preserve validation, error mapping, and resource cleanup. Similar-looking code may differ in domain meaning. If so, retain separate owners and explain the relevant distinction.

## Verify what changed

Choose checks for the consequence of failure. A pure calculation needs representative contract tests. A transaction or external integration may need an integration test. Follow repository conventions; neither a universal test quota nor a prohibition on integration tests is useful.

When refactoring, retain public behavior and test it through stable observations. When intentionally changing behavior, make the new expectation explicit and check affected consumers. Keep incomplete verification visible in the final report. A passing test does not justify removing validation or weakening an unrelated assertion.
