# design-interfaces 0.1.0: validation scope

Collection 0.2.0 remains prepared and unpublished by this change. The new skill is based on PR #11's head, `aaaae9392aa93cb24653ad15d85384c83533e9b8`. This addition does not change any existing skill version or historical experiment record.

## Development material

Eight author-developed cases bring the collection task corpus from 72 to 80 cases across seventeen evaluated skills; write-for-llms retains its separate corpus. Existing case records are unchanged. New cases cover visual/interaction design, original content, existing-system preservation, accessible and recoverable forms, native adaptation, mixed input, evidence boundaries, and platform target-size rules. All include author-labeled negative controls. Criteria and invalid answers are excluded from task exports.

The recipe has one entrypoint, conditional web, iOS/iPadOS, Android, and verification references, and a license identical to the root MIT license. The [research](../../docs/interface-design-research.md) records dated primary sources and scope decisions. No third-party executable, framework, dependency, context-file format, or agent manifest is added to the skill.

## Verification record

Completed commands, outcomes, bundle hashes, runtime versions, and temporary installation/archive checks are retained in the [machine-readable record](design-interfaces-v0.1.0-checks.json). On Python 3.14.4 and Node.js 22.22.1, the official validator, skill-creator validator, 68 regression tests, both corpus self-tests, and Markdownlint passed. The writing corpus reports 42 cases; the collection corpus reports 80. The six-resource skill bundle is copied byte-for-byte when installed alone in temporary Codex and Claude Code projects. Installing all eighteen skills into a temporary Codex project copies all 70 resources exactly; the generated archive also matches those 70 source resources. Telemetry was disabled and temporary installations were removed.

The first format check ran before its linked JSON record existed and reported that missing link; final validation includes the generated record. The existing development virtual environment was reused without modifying dependencies. Validation is local to the recorded environment. Remote CI and publication are separate facts.

## Interpretation

Format, regression, corpus, copying, and archive checks validate development and distribution mechanisms. They are not observed model behavior. Export delivers all references explicitly, so it cannot establish that an agent discovers the skill automatically or selects references progressively. The self-test does not recognize the semantic failure of an invalid response or judge visual quality.

No baseline/skill model trial, browser-rendered candidate, native simulator/device run, accessibility certification, or usability session was performed for this version. All behavioral and cross-runtime outcomes remain unmeasured. Future trials need matched inputs and execution conditions, retained rendered states and interactions, independent review, and declared consumption limits. Prior skills' results remain bound to their original versions and bundles.
