"""Selection-only guards: no numerical or dense replay is launched by these tests."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
RUNNER = ROOT / 'computations/verification/run_curated_legacy_light.py'
MANIFEST = RUNNER.with_name('curated_legacy_light.json')

class CuratedLegacyLight(unittest.TestCase):
    def run_list(self, manifest=MANIFEST, optimized=False):
        return subprocess.run([sys.executable, *(['-O'] if optimized else []), str(RUNNER), '--manifest', str(manifest), '--list'], cwd=ROOT, capture_output=True, text=True, timeout=30)

    def test_registered_selection(self):
        p = self.run_list()
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(json.loads(p.stdout)['replays'], json.loads(MANIFEST.read_text())['replays'])
        remaining = RUNNER.with_name('curated_legacy_remaining.json')
        q = self.run_list(remaining)
        self.assertEqual(q.returncode, 0, q.stderr)
        self.assertEqual(json.loads(q.stdout)['replays'], json.loads(remaining.read_text())['replays'])
        left = {x['file'] for x in json.loads(p.stdout)['replays']}
        right = {x['file'] for x in json.loads(q.stdout)['replays']}
        self.assertEqual((len(left), len(right), len(left & right)), (25, 23, 0))

    def test_fail_closed(self):
        edits = [('missing_replay', lambda x:x['replays'].pop()),
                 ('changed_runner', lambda x:x.update(runner_sha256='0'*64)),
                 ('changed_receipt', lambda x:x['receipt_sha256'].update({next(iter(x['receipt_sha256'])):'0'*64})),
                 ('oversize_timeout', lambda x:x.update(timeout_seconds=151)),
                 ('unknown_claim', lambda x:x['claims'].append('BGS-TRACE-NOT-A-REAL-ID'))]
        for name, edit in edits:
            with self.subTest(name=name), tempfile.TemporaryDirectory() as directory:
                m = json.loads(MANIFEST.read_text()); edit(m)
                path = Path(directory) / 'manifest.json'; path.write_text(json.dumps(m))
                self.assertNotEqual(self.run_list(path).returncode, 0)
        self.assertNotEqual(self.run_list(optimized=True).returncode, 0)

if __name__ == '__main__':
    unittest.main()
