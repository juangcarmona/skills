"""Test bounded UTF-8 delivery and reject misleading raw-payload success."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('review_chunks', Path(__file__).resolve().parents[1] / 'evals/review_chunks.py')
CHUNKS = importlib.util.module_from_spec(spec)
spec.loader.exec_module(CHUNKS)


class ReviewChunkTests(unittest.TestCase):
    def test_roundtrip_multilingual_text_with_byte_bound(self):
        source = 'Español: precisión. 中文. 🐴\n' * 1000
        pieces = CHUNKS.split_text(source, 41)
        self.assertEqual(source, ''.join(pieces))
        self.assertTrue(all(0 < len(s.encode()) <= 41 for s in pieces))

    def test_missing_chunk_or_model_reported_truncation_blocks_review(self):
        with tempfile.TemporaryDirectory() as name:
            folder = Path(name)
            index = CHUNKS.prepare(folder, 'contract\n' * 2000)
            trace = [{'type': 'tool_result', 'output': (folder / c['path']).read_text()} for c in index['chunks']]
            ack = dict(ack='recovery1', complete=True, truncation_observed=False, end_markers=[c['marker'] for c in index['chunks']])
            CHUNKS.verify_delivery(folder, index, trace, ack, '1')
            full = dict(ack, end_markers=[f'END CHUNK {i}/{len(index["chunks"])} {c["marker"]}' for i, c in enumerate(index['chunks'], 1)])
            CHUNKS.verify_delivery(folder, index, trace, full, '1')
            with self.assertRaisesRegex(AssertionError, 'chunk not displayed'):
                CHUNKS.verify_delivery(folder, index, trace[:-1], ack, '1')
            ack['truncation_observed'] = True
            with self.assertRaises(AssertionError):
                CHUNKS.verify_delivery(folder, index, trace, ack, '1')

    def test_acknowledgement_cannot_substitute_for_body_or_order(self):
        with tempfile.TemporaryDirectory() as name:
            folder = Path(name)
            index = CHUNKS.prepare(folder, 'data\n' * 2000)
            trace = [{'type': 'tool_result', 'output': (folder / c['path']).read_text()} for c in index['chunks']]
            ack = dict(ack='recovery1', complete=True, truncation_observed=False, end_markers=[c['marker'] for c in reversed(index['chunks'])])
            with self.assertRaises(AssertionError):
                CHUNKS.verify_delivery(folder, index, trace, ack, '1')


if __name__ == '__main__':
    unittest.main()
