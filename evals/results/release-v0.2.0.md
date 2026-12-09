# Collection 0.2.0: release verification

Release date: 2026-12-09. This snapshot integrates guardrail exception ownership and recovered worker reviews from PR #10, implementation/review refinements from PR #11, editorial clarity from merged PR #12, and design-interfaces from PR #13. VERSION remains 0.2.0; the README installation commands and changelog now identify that release.

## Scope and evidence

The collection contains eighteen independently installable skills and 70 distributed resources. Each skill retains its own version and a synchronized MIT license. design-interfaces starts at 0.1.0; write-like-human, propose-code-security-guardrails, write-maintainable-code, and review-pr are 0.1.2. Other skill versions remain unchanged.

The integrated task corpus contains 90 cases across seventeen skills, combining the eight interface-design cases, six contract-first cases, eight editorial-clarity cases, and two exception-ownership cases with the common earlier corpus. All integrated branches' complete case records are retained unchanged, with duplicate identifiers required to have identical content. write-for-llms retains its separate 42-case corpus.

The conflict resolution preserves all experiment registries, their immutable records, and byte-preserving Git attributes. Raw worker patches and review chunks retain their original whitespace. Historical source-bundle hashes and distribution checks continue to describe their original commits; the final release package has its own checksum in the attached SHA256SUMS asset.

## Release checks

The release procedure runs official format/version/license/link validation, 80 regression tests, both corpus self-tests, Markdownlint, and reproducible packaging on the integrated tree. Local checks use Python 3.14.4 and Node.js 22.22.1; CI also checks Python 3.11. Temporary project installation checks compare every installed resource with source and verify the new skill independently, with telemetry disabled. The release assets are skills-v0.2.0.tar.gz and SHA256SUMS.

Tag publication, remote asset retrieval/checksums, and Skills CLI installation from the immutable tag are verified at publication. The GitHub Release contains the final target and publication receipt. They are separate from the local checks recorded here; this note does not claim remote publication before it occurs.

## Limits

The distribution checks establish complete packaging and copying, not native activation or efficacy. The interface-design skill remains behaviorally unmeasured, with no generated rendered interface or native simulator/device trial. Existing model experiments retain their stated failures, uncertainty, sample sizes, and loading limits. No score is inherited by a changed bundle or generalized to the whole collection.

Skills.sh indexing and third-party audit results are not established by release publication or telemetry-disabled installation. No runtime, model provider, watcher, or live infrastructure is started by this release.
