"""Durable replay artifacts are routed into the CI-uploaded log directory."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import verify_workspace as runner


class ReplayArtifactRouting(unittest.TestCase):
    def test_known_replays_get_fresh_distinct_paths_under_logs(self):
        expected = {
            'verify_groth_20270101_bead_uniform_h_and_broad_tail_finite_controls': '--output',
            'verify_groth_20270101_finite_bead_signed_abel_drop_identities': '--output',
            'verify_groth_20270101_general_weight_bead_finite_controls': '--output',
            'verify_groth_20270101_single_phase_bead_finite_controls': '--output',
            'intermediate_old_layers_certificates': '--replay-output-dir',
            'charge_strengthening_replay': '--output-dir',
            'balanced_pair_schur': '--output-dir',
            'research_checkpoint_replay': '--output-dir',
            'wave2_portable_replay': '--output-dir',
            'wave3_checked_replay': '--output-dir',
            'fractional_hamming_replay': '--output-dir',
            'fractional_hamming_full_end_2_1': '--output-dir',
            'fractional_hamming_full_end_2_2': '--output-dir',
            'fractional_hamming_full_end_2_3': '--output-dir',
            'fractional_hamming_full_end_3_2': '--output-dir',
            'fractional_hamming_top_gram': '--output-dir',
            'fractional_hamming_torus': '--output-dir',
            'fractional_hamming_network': '--output-dir',
            'fractional_hamming_offcharge_bound': '--output-dir',
        }
        self.assertEqual(runner.REPLAY_ARTIFACT_OPTIONS, expected)
        with tempfile.TemporaryDirectory() as tmp:
            logs = Path(tmp)
            run_one = Path(tempfile.mkdtemp(prefix='certificates-', dir=logs))
            run_two = Path(tempfile.mkdtemp(prefix='certificates-', dir=logs))
            outputs = []
            for directory in (run_one, run_two):
                for name, option in expected.items():
                    args = runner.replay_artifact_args(name, directory)
                    self.assertEqual(args[0], option)
                    path = Path(args[1])
                    self.assertTrue(path.is_relative_to(logs))
                    self.assertEqual(path.parent, directory)
                    self.assertEqual(path.name, name)
                    self.assertFalse(path.exists())
                    outputs.append(path)
            self.assertEqual(len(set(outputs)), 2 * len(expected))

    def test_other_checks_keep_existing_command_contract(self):
        for name in ('ordinary_check', 'resonance_nondegeneracy_certificate', '', '../escape'):
            self.assertEqual(runner.replay_artifact_args(name, Path('/tmp/logs')), [])


if __name__ == '__main__':
    unittest.main()
