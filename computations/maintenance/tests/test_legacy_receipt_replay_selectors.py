"""Mixed explicit selectors must never silently omit a requested finite replay."""
import importlib.util
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[3]
SPEC = importlib.util.spec_from_file_location('legacy_receipt_replay', ROOT/'computations/verification/legacy_receipt_replay.py')
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)

class LegacySelectors(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for batch, rows in [(1,[{'id':'valid','finite_replay':'replay.py'},{'id':'open'}]),(2,[{'id':'status-only'}])]:
            p = self.root/'record/audits'/f'legacy_batch{batch}'/'review_receipt.json'; p.parent.mkdir(parents=True); p.write_text(json.dumps({'claims':rows}))
        (self.root/'replay.py').write_text('print("finite")\n')
    def test_valid_selection(self):
        for b,c,a in [(set(),{'valid'},False),({1},set(),False),({1},{'valid'},False),(set(),set(),True)]:
            self.assertEqual(set(MOD.select_replays(self.root,b,c,a)),{'replay.py'})
    def test_fail_mixed_unknown_or_status_only(self):
        for b,c,a in [(set(),{'valid','missing'},False),({1,99},set(),False),({1},{'open'},False),({1,2},set(),False),(set(),{'missing'},True)]:
            with self.subTest(batches=b,claims=c,all=a):
                with self.assertRaisesRegex(ValueError,'Explicit selectors without finite replay'):
                    MOD.select_replays(self.root,b,c,a)
if __name__=='__main__': unittest.main()
