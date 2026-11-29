"""Exercise the output path of the archived-input verifier without costly controls."""
from pathlib import Path
import runpy
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'computations' / 'maintenance'))
from verify_workspace import MOMENTUM_STDOUT, stage_momentum_replay


class MomentumReplayIsolation(unittest.TestCase):
    def test_replay_writes_below_stage_and_preserves_reference(self):
        source = ROOT / 'computations' / 'verification' / 'momentum_phase_cue.py'
        original_receipt = ROOT / MOMENTUM_STDOUT
        original_bytes = original_receipt.read_bytes()
        with tempfile.TemporaryDirectory() as tmp:
            staged, output = stage_momentum_replay(source, Path(tmp) / 'receipt')
            self.assertEqual(staged.read_bytes(), source.read_bytes())
            # Use the genuine saved script's path construction,
            # but skip its expensive bucket loops and retain the full entry
            # point for the actual integration replay outside this unit test.
            namespace = runpy.run_path(str(staged))
            self.assertEqual(namespace['ROOT'] / MOMENTUM_STDOUT, output)
            self.assertFalse(output.exists())
        self.assertEqual(original_receipt.read_bytes(), original_bytes)

    def test_refuses_to_reuse_a_staging_tree(self):
        source = ROOT / 'computations' / 'verification' / 'momentum_phase_cue.py'
        with tempfile.TemporaryDirectory() as tmp:
            case = Path(tmp) / 'receipt'
            stage_momentum_replay(source, case)
            with self.assertRaises(FileExistsError):
                stage_momentum_replay(source, case)
