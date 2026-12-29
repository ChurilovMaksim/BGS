"""A timed-out TeX run must leave a fail-closed, digest-bound receipt."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_unified_manuscript as build


class ManuscriptBuildTimeout(unittest.TestCase):
    def test_timed_out_pass_records_failure_and_log(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            ms = root / 'manuscript'
            ms.mkdir()
            (ms / 'BGS_unified.tex').write_text(
                r'\date{Research manuscript --- 29 December 2026}')
            out = root / 'output'

            def timeout(command, **kwargs):
                self.assertEqual(kwargs['timeout'], 240)
                kwargs['stdout'].write('partial test log\n')
                kwargs['stdout'].flush()
                raise subprocess.TimeoutExpired(command, kwargs['timeout'])

            with patch.object(build, 'MANUSCRIPT', ms), \
                 patch.object(build, 'inputs', return_value={}), \
                 patch.object(build, 'select_engine', return_value=('pdflatex', '/fake/pdflatex')), \
                 patch.object(build.subprocess, 'check_output', return_value='Test TeX 1.0\n'), \
                 patch.object(build.subprocess, 'run', side_effect=timeout), \
                 patch.object(sys, 'argv', ['build_unified_manuscript.py',
                                            '--output-dir', str(out)]):
                with self.assertRaisesRegex(SystemExit, 'pass 1 timed out after 240s'):
                    build.main()

            receipt = json.loads((out / 'build_manifest.json').read_text())
            self.assertEqual(receipt['status'], 'FAIL')
            self.assertEqual(len(receipt['passes']), 1)
            row = receipt['passes'][0]
            self.assertIsNone(row['returncode'])
            self.assertEqual(row['timeout_seconds'], 240)
            self.assertEqual(row['sha256'], build.digest(out / row['log']))
            self.assertFalse((out / 'BGS_unified.pdf').exists())


if __name__ == '__main__':
    unittest.main()
