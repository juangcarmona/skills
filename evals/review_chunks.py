"""Bound review input displays and audit receipt before allowing judgment."""
import hashlib
import json
from pathlib import Path
import re


def digest(data):
    return hashlib.sha256(data).hexdigest()


def split_text(text, limit=6000):
    """Split UTF-8 without changing bytes or exceeding the body byte limit."""
    if limit < 4:
        raise ValueError('byte limit must accommodate any UTF-8 character')
    data = text.encode('utf-8')
    pieces = []
    offset = 0
    while offset < len(data):
        end = min(offset + limit, len(data))
        while True:
            try:
                piece = data[offset:end].decode('utf-8')
                break
            except UnicodeDecodeError:
                end -= 1
        pieces.append(piece)
        offset = end
    return pieces


def prepare(folder, text):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    pieces = split_text(text)
    entries = []
    for i, piece in enumerate(pieces, 1):
        marker = digest(f'{i}:{piece}'.encode())[:16]
        body = f'BEGIN CHUNK {i}/{len(pieces)}\n{piece}\nEND CHUNK {i}/{len(pieces)} {marker}\n'
        path = folder / f'{i:03}.txt'
        path.write_text(body, encoding='utf-8')
        entries.append(dict(path=path.name, sha256=digest(body.encode()), marker=marker, body_bytes=len(piece.encode())))
    return dict(request_sha256=digest(text.encode()), chunks=entries)


def strings(value):
    if isinstance(value, str):
        yield value
        try:
            decoded = json.loads(value)
        except (ValueError, TypeError):
            return
        if decoded != value:
            yield from strings(decoded)
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)


def verify_delivery(folder, index, trace, acknowledgement, reviewer):
    """Require both intact recorded tool results and explicit model receipt."""
    assert acknowledgement['ack'] == f'recovery{reviewer}'
    assert acknowledgement['complete'] is True
    assert acknowledgement['truncation_observed'] is False
    received = acknowledgement['end_markers']
    expected = index['chunks']
    assert len(received) == len(expected)
    for i, (value, chunk) in enumerate(zip(received, expected), 1):
        assert value in (chunk['marker'], f'END CHUNK {i}/{len(expected)} {chunk["marker"]}')
    displayed = [s for event in trace if event['type'] == 'tool_result' for s in strings(event['output'])]
    pieces = []
    for c in index['chunks']:
        body = (Path(folder) / c['path']).read_text(encoding='utf-8')
        assert digest(body.encode()) == c['sha256']
        assert any(body in s for s in displayed), f'chunk not displayed intact: {c["path"]}'
        match = re.fullmatch(r'BEGIN CHUNK \d+/\d+\n(.*)\nEND CHUNK \d+/\d+ [a-f0-9]+\n', body, re.S)
        assert match
        pieces.append(match.group(1))
    assert digest(''.join(pieces).encode()) == index['request_sha256']
