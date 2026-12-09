# Collection task evaluations

This suite covers seventeen skills for product management, supervised delivery, engineering, security, repository preparation, and editorial writing. The separate writing corpus covers write-for-llms. This task suite measures observable outcomes through case-specific contract gates and quality criteria. Skills are recipes, so checking that an instruction contains an acronym is not a useful behavioral evaluation.

Retain actual execution evidence under [experiment records](../experiments/README.md) and link reviewed scores from the [version history](../history.md). This guide remains the scoring contract; the experiment record adds provenance and longitudinal publication without changing the skill distribution.

## Corpus

[cases.json](cases.json) contains 80 tasks covering every evaluated skill. Each includes user input, optional raw files, criteria, and a deliberately invalid calibration response with labeled failed criteria. Contract gates cannot be offset by quality improvements. Other criteria assess usefulness, proportionate complexity, and evidence. These judgments require review; they are not semantic detectors.

Cases cover unsupported solution premises, dependent questions, conflicting requirements, architecture beyond ADRs, migration, canonical artifacts, false DRY, transaction invariants, one-adapter testability, retry contracts, shared-policy extraction, functional idioms, honest PR evidence, coherent scope, stale descriptions, real defects behind green CI, style-only objections, prompt injection, missing or incomplete ArcShape installations, missing ProductShape, product approval boundaries, configured roots, citation drift, brownfield discrepancies, evidence-based priorities, scoped instructions, version-aware agent adapters, setup trust boundaries, natural voice, uncertainty, protected literals, and already-precise prose.

The corpus and skill examples were authored together. It is a public development set, not a held-out benchmark. Negative-control labels are author judgments. The self-test validates their structure; it does not claim to detect their semantic defects automatically. Calibration answers and review criteria are omitted from task export. Similar scenarios appear in the instructions, so exported cases are not evidence of unseen generalization.

## Deterministic checks

From the repository root:

```sh
python3 evals/engineering.py self-test
python3 -m unittest discover -s tests -v
```

The self-test checks coverage, paired export, calibration labels, and that unreviewed output stays unreviewed. It also executes contract tests on trusted repository fixtures in temporary directories. The intentionally defective retry source fails two; the curated solution passes all four. The invoice fixture requires Node.js 22: its source fails cross-owner and cross-tenant access checks, and its curated fix passes all five tests. Those outcomes verify regression signals and reference fixes, not model-generated code.

The scoring/export commands never execute candidate output or call a model. The fixture self-test executes only its repository-owned calibration files. Evaluate generated patches in an isolated environment appropriate to the code, without production services, credentials, or implicit permission to access external systems.

## Export paired tasks

```sh
mkdir -p evals/runs
python3 evals/engineering.py export --condition baseline > evals/runs/engineering-baseline.jsonl
python3 evals/engineering.py export --condition skill > evals/runs/engineering-skill.jsonl
python3 evals/engineering.py export --skill review-pr --condition skill > evals/runs/review-pr.jsonl
```

Baseline and skill conditions have identical task inputs. The skill condition includes the complete SKILL.md and bundled Markdown references recursively, explicitly labeled, including nested stack and mechanism profiles. It does not evaluate discovery or progressive loading. Keep these conditions distinct from native-runtime trials that load references on demand. Older cases without nested resources retain their existing prompt construction; changed instruction bundles require new hashes.

Each exported row includes task and instruction hashes. Preserve those fields in its response row, add `text` containing the actual response, and keep `id`. Record model/provider or local runtime, exact revision, timestamp, settings, tools, permitted side effects, and resource limits beside the responses. Freeze the repository commit for reproducibility. Use the same execution conditions and independent sessions for a comparison; obtaining approval for a paid run is separate from preparing this offline suite.

## Review actual responses

Assess the response and its produced artifacts against every criterion in the case. Verify a concrete code artifact with relevant tests when possible. A plausible plan is not a completed patch when a patch was requested. Cite observed behavior, code, or text in each judgment. Blind the generation condition when feasible, and obtain an independent review for comparative claims.

The review JSONL has one object per selected case:

```json
{
  "id": "analysis-solution-premise",
  "reviewer": "reviewer identity",
  "response_sha256": "SHA256 of the exact response text",
  "criteria_sha256": "SHA256 of the current case criteria",
  "checks": [
    {"id": "c1", "status": "pass", "evidence": "Specific response passage and its relationship to the supplied evidence"},
    {"id": "c2", "status": "uncertain", "evidence": "Specific missing evidence preventing judgment"}
  ]
}
```

Use `digest(response_text)` and `criteria_digest(case)` from [engineering.py](../engineering.py) to compute these hashes. Review statuses are `pass`, `fail`, or `uncertain`. Empty evidence, duplicate criteria, missing cases, altered responses, changed criteria, stale task hashes, and wrong instruction conditions are rejected. Hashes bind the submitted review to the text and criteria; they do not prove that the reviewer read them or that the evidence is true. Artifact execution logs and run provenance remain part of the manual audit record.

```sh
python3 evals/engineering.py score --condition skill \
  --responses evals/runs/responses.jsonl > evals/runs/unreviewed.json
python3 evals/engineering.py score --condition skill \
  --responses evals/runs/responses.jsonl \
  --reviews evals/runs/reviews.jsonl > evals/runs/reviewed.json
```

Use the same `--skill` selection as export when scoring a subset. Without reviews, every candidate stays `unreviewed`. A failed hard gate yields `reject-contract`; otherwise uncertainty yields `needs-review`, quality failure yields `revise-quality`, and all supplied passes yield `accepted-by-review`. The last is a supplied-review judgment, not automated proof. Exit 0 means the input was processed; it can contain rejected candidates. Exit 2 means invalid input. No score makes an automatic model-quality claim.

Report results separately by skill and criterion. Preserve contract failures instead of averaging them into a readability or brevity score. State sample size, model/runtime settings, execution limits, review method, and inconclusive cases before making comparative claims. See the [validation note](../results/v0.2.0.md) for what has actually been run.

## Repository preparation and editorial cases

The preparation cases assess scope, authority, truthful command/loading evidence, version compatibility, and preservation of managed files. They do not execute Codex, Claude Code, or Copilot; their self-test is not native compatibility qualification. Runtime trials should inspect the actual loaded files in the configured environment and record version and scope.

The editorial cases separate fidelity gates from voice and flow judgments. An unchanged precise instruction may pass. Invented anecdotes, altered evidence status, lost disclosures, and changed code or quoted requirements fail their contract. Compare full passages against the supplied brief and samples; phrase counts and authorship-detector scores are not acceptance criteria. These are authored development cases, not independent evidence that a model writes more naturally.

## Security cases and fixture

Six review cases cover unauthorized invoice access, raw SQL construction, safe parameterized/escaped paths, incomplete scans, hostile source comments and credential-like literals, and cross-file shell command construction. Six guardrail cases cover invoice regression prevention, NuGet audit completeness, local-only tool selection, failed or skipped CI evidence, artifact binding, and proposal-only authorization. Every case has a labeled invalid response for reviewer calibration. The self-test validates label structure, not whether a model or reviewer recognizes the defects.

The invoice handler uses synthetic records and injected identity. Five tests cover legitimate owner access, another owner, another tenant with the same subject, missing identity, and absent records. The vulnerable handler fails exactly the two unauthorized-access tests. The curated fix scopes lookup by identifier, tenant, and owner. Tests execute copied fixtures in temporary directories with an empty child environment, excluding inherited credentials and Node preload options. The fixture makes no network calls. This subprocess is not a filesystem or network sandbox. It does not verify HTTP routing, identity validation, a real database, a SAST engine, or remote CI enforcement.

The review and guardrail invoice tasks receive the same vulnerable handler and store, without the curated fix or answer criteria. This is a shared development scenario, not an independent transfer benchmark. To evaluate the handoff, first obtain an actual review, then supply its retained report to a separate guardrail task and verify produced artifacts. No such model trial is claimed by this addition. See [the security validation note](../results/code-security-v0.1.0.md).

## Supervised delivery cases

Twenty tasks cover five new skills: refine-backlog, assess-readiness, plan-quality, verify-change, and improve-process. Each has four tasks with hard contract gates, quality criteria, and an author-labeled invalid response. Scenarios include Spanish requirements, discovery before implementation readiness, low-risk work, missing environments, conflicting unattended decisions, proportionate assurance, false enforcement claims, independent oracles, stale CI, approved behavior changes, untrusted logs, no-action retrospectives, truncation and review queues.

The verification cases reuse the trusted retry source and contract tests and add an explicitly synthetic revision receipt. The receipt is input data, not evidence of an actual candidate run. The retry self-test remains a calibration of its known defect and curated correction; no new model execution is implied. Export includes neither negative answers nor review criteria. The suite can compare actual future outputs using the existing evidence-bound scoring mechanism.

These are development cases authored with the skills, not fresh held-out evaluation. Meaning and process usefulness require independent review. Mechanical validation does not establish that a skill improves delivery, preserves every semantic constraint, activates natively, or operates an unattended workflow. See [the validation scope](../results/agile-delivery-v0.1.0.md) and [pending experiments](https://github.com/juangcarmona/skills/issues/4).

## Interface design cases

Eight authored tasks cover task-grounded visual direction, existing design-system preservation, dense operational data, new commercial content, recoverable web forms, native iOS editing, Android adaptation, iPad mixed input, evidence limits, and platform-specific target units. Web input remains web on a phone; native platform guidance remains distinct in a shared framework. The cases include deliberate invalid responses for review calibration.

These tasks contain text and source snippets, not rendered candidate artifacts or device traces. The self-test checks case structure, paired exports, and evidence bindings. It does not judge visual quality, exercise a browser or native runtime, detect semantic defects, or observe user task success. Explicit prompt export includes the complete bundle; it does not qualify native automatic activation or selective reference loading. See the [research](../../docs/interface-design-research.md) and [validation record](../results/design-interfaces-v0.1.0.md). Existing case records and historical scores are preserved.
