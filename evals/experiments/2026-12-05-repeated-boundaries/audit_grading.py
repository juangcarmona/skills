#!/usr/bin/env python3
"""Audit displayed candidate coverage, including corrective reviewer reads."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def strings(value):
    if isinstance(value, str):
        yield value
        try:
            nested = json.loads(value)
        except (ValueError, TypeError):
            return
        if nested != value:
            yield from strings(nested)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)


def build(root=ROOT):
    rows = []
    for grader in 'abc':
        folder = root / 'grading' / grader
        events = [json.loads(line) for line in (folder / 'trace.jsonl').read_text().splitlines()]
        texts = [text for event in events if event['type'] == 'tool_result' for text in strings(event['output'])]
        packet = json.loads((folder / 'packet.json').read_text())
        for case in packet['cases']:
            for candidate in case['candidates']:
                response = candidate['response']
                needles = [response.strip(), json.dumps(response, ensure_ascii=False), json.dumps(response)]
                displayed = any(needle in text for text in texts for needle in needles)
                rows.append({'grader': grader, 'case_id': case['case_id'], 'candidate_id': candidate['candidate_id'], 'complete_response_displayed': displayed})
    return {'method': 'Check complete plain or JSON-encoded response content in retained reviewer tool results. Includes correction reads. Demonstrates displayed response text, not model attention or judgment correctness.', 'candidates': rows, 'complete_count': sum(r['complete_response_displayed'] for r in rows), 'denominator': len(rows)}


if __name__ == '__main__':
    result = build()
    (ROOT / 'grading-loading-audit.json').write_text(json.dumps(result, indent=2) + '\n')
    print('Complete responses displayed:', result['complete_count'], '/', result['denominator'])
