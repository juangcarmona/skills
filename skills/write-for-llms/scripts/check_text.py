#!/usr/bin/env python3
"""Advisory text checks. No network, rewriting, or semantic-equivalence claim."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re


NUMBER = re.compile(r"(?<!\w)[+-]?\d+(?:[.,]\d+)*(?:%|\b)")
LITERAL = re.compile(r"(`+)([^`]+?)\1", re.DOTALL)
VAGUE = re.compile(r"\b(?:soon|quickly|as appropriate|as needed|etc\.?|adequate|reasonable)\b", re.I)


def inventory(text):
    return {
        "numbers": Counter(NUMBER.findall(text)),
        "code_literals": Counter(m.group(2).strip() for m in LITERAL.finditer(text)),
    }


def check(source, candidate=None, max_words=30):
    """Return review cues, including multiset changes to protected tokens."""
    target = source if candidate is None else candidate
    findings = []
    for match in VAGUE.finditer(target):
        findings.append({"rule": "vague-language", "line": target.count("\n", 0, match.start()) + 1,
                         "text": match.group()})
    # shortcut: punctuation-based English segmentation; use a language-aware parser
    # if accurate sentence metrics become an evaluation requirement.
    for match in re.finditer(r"[^.!?\n]+(?:[.!?]|$)", target):
        words = len(match.group().split())
        if words > max_words:
            findings.append({"rule": "long-sentence", "line": target.count("\n", 0, match.start()) + 1,
                             "words": words, "limit": max_words})
    if candidate is not None:
        before, after = inventory(source), inventory(candidate)
        for kind in before:
            removed = list((before[kind] - after[kind]).elements())
            added = list((after[kind] - before[kind]).elements())
            if removed or added:
                findings.append({"rule": "changed-" + kind.replace("_", "-"),
                                 "removed": removed, "added": added})
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--candidate", type=Path)
    parser.add_argument("--max-words", type=int, default=30, help="Review cue; default 30, not a compliance limit")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--fail-on-findings", action="store_true")
    args = parser.parse_args()
    if args.max_words < 1:
        parser.error("--max-words must be positive")
    try:
        findings = check(args.source.read_text(encoding="utf-8"),
                         args.candidate.read_text(encoding="utf-8") if args.candidate else None,
                         args.max_words)
    except (OSError, UnicodeError) as error:
        parser.exit(2, f"Input error: {error}\n")
    if args.json:
        print(json.dumps({"advisory_only": True, "findings": findings}, ensure_ascii=False, indent=2))
    else:
        print("Advisory findings (not an equivalence or compliance verdict):")
        for finding in findings:
            print(json.dumps(finding, ensure_ascii=False))
        if not findings:
            print("No configured cues found. Semantic review is still required.")
    return 1 if findings and args.fail_on_findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
