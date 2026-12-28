"""Fail-closed declared output provenance controls; no scientific computation."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import verify_workspace as runner
import workspace_sources as sources


class DeclaredOutputs(unittest.TestCase):
    def run_fixture(self, body, preexisting=None, timeout=None):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);v=root/'computations/verification';v.mkdir(parents=True)
            (v/'pell_pair_obstruction.py').write_text(
                'from pathlib import Path\nimport sys\n'
                'if __name__ == "__main__":\n'
                '    p=Path(sys.argv[sys.argv.index("--output")+1])\n' +
                '\n'.join('    '+line for line in body.splitlines())+'\n')
            (root/'requirements.txt').write_text('');(root/'CMakeLists.txt').write_text('')
            build=root/'build';build.mkdir();logs=build/'logs';logs.mkdir()
            output=logs/'pell_pair_obstruction.json'
            if preexisting is not None:
                preexisting(output)
            manifest=build/'manifest.json'
            manifest.write_text(json.dumps({'schema':sources.SCHEMA,'upstream_commit':None,'files':sources.inventory(root)}))
            argv=['runner','--build',str(build),'--logs',str(logs),'--output',str(build/'result.json'),
                  '--archive-manifest',str(manifest),'--only','pell_pair_obstruction']
            with patch.object(runner,'ROOT',root), \
                 patch.object(runner,'HILBERT_STANDALONE_CHECKS',frozenset()), \
                 patch.object(runner,'REVIEWED_ROOT_STANDALONE_CHECKS',frozenset()), \
                 patch.object(runner,'check_timeout_seconds',return_value=timeout or 360), \
                 patch.object(sys,'argv',argv),contextlib.redirect_stdout(io.StringIO()):
                try:runner.main();success=True
                except SystemExit as exc:
                    self.assertIn('Verification failed',str(exc));success=False
            r=json.loads((build/'result.json').read_text());self.assertTrue(r['source_tree_unchanged'])
            row=r['checks'][0]
            return success,row,(logs/'pell_pair_obstruction.log').read_text()

    def test_fresh_regular_output_accepts_and_hashes(self):
        ok,row,_=self.run_fixture('p.write_text("fresh report")')
        self.assertTrue(ok);self.assertEqual(row['exit_code'],0)
        self.assertEqual(row['declared_output_artifacts'][0]['bytes'],len('fresh report'))
        self.assertIsNone(row['output_artifact_error'])
        # A legitimate write of identical bytes must not be rejected as stale.
        ok,row,_=self.run_fixture('p.write_text("same report")',lambda p:p.write_text('same report'))
        self.assertTrue(ok)

    def test_missing_untouched_stale_empty_symlink_outputs_fail(self):
        cases=[('missing','print("fake success")',None),
               ('stale','print("fake success")',lambda p:p.write_text('old report')),
               ('empty','p.write_text("")',None),
               ('symlink_after','p.symlink_to(p.parent / "other")',None),
               ('symlink_before','raise SystemExit("must not execute")',lambda p:p.symlink_to(p.parent/'other'))]
        for name,body,before in cases:
            with self.subTest(name=name):
                ok,row,log=self.run_fixture(body,before)
                self.assertFalse(ok);self.assertEqual(row['exit_code'],125);self.assertTrue(row['output_artifact_error'])
                if name=='symlink_before':self.assertNotIn('must not execute',log)

    def test_nonzero_exit_and_timeout_are_not_masked(self):
        ok,row,_=self.run_fixture('raise SystemExit(7)')
        self.assertFalse(ok);self.assertEqual(row['exit_code'],7);self.assertIsNone(row['output_artifact_error'])
        ok,row,_=self.run_fixture('import time\ntime.sleep(2)',timeout=0.05)
        self.assertFalse(ok);self.assertEqual(row['exit_code'],124);self.assertIsNone(row['output_artifact_error'])

    def test_contracts_name_real_file_outputs_only(self):
        with tempfile.TemporaryDirectory() as directory:
            logs=Path(directory)
            self.assertEqual(runner.required_output_files('stdout_only',['python','foo.py']),[])
            self.assertEqual(runner.required_output_files('actual_factor_check',['python','x','--output',str(logs/'actual_commutant')]),[logs/'actual_commutant/actual_factor_results.json'])
            self.assertEqual(runner.required_output_files('wave2_portable_replay',['python','x','--output-dir',str(logs/'wave2')]),[logs/'wave2/replay_manifest.json'])
            external=logs/'external';external.mkdir();linked=logs/'linked';linked.symlink_to(external,target_is_directory=True)
            with self.assertRaisesRegex(ValueError,'symlink'):
                runner.artifact_fingerprint(linked/'report.json',logs)
            with self.assertRaisesRegex(ValueError,'No named output-artifact contract'):
                runner.required_output_files('unreviewed',['python','x','--output-dir',str(logs/'unknown')])

if __name__=='__main__': unittest.main()
