"""Finite witness coverage and exact restoration of the assertion preambles."""
import hashlib
import json
from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'computations/maintenance'))
from assertion_policy import GUARD
from verify_workspace import is_root_python_check

class RegisteredWindingW6Dispatch(unittest.TestCase):
    def test_exact_sources_still_dispatched(self):
        manifest=json.loads((ROOT/'evidence/research/grothendieck_2135_2140_20261229/MANIFEST.json').read_text())
        rows={r['id']:r for r in json.loads((ROOT/'record/claims.json').read_text())['claims']}
        guards=total=0
        for key,assets in manifest['assets'].items():
            expected=[w['path'] for w in assets['verifiers']]
            self.assertEqual(rows['BGS-TRACE-'+key]['verifiers'],expected)
            for record in assets['verifiers']:
                path=ROOT/record['path'];data=path.read_bytes()
                self.assertEqual(hashlib.sha256(data).hexdigest(),record['sha256'])
                self.assertTrue(is_root_python_check(path))
                if 'original_source' in record:
                    raw=(ROOT/record['original_source']).read_bytes()
                    self.assertEqual(hashlib.sha256(raw).hexdigest(),record['source_sha256'])
                    self.assertEqual(data.replace(GUARD.encode(),b'',1),raw)
                    guards+=1
                total+=1
        self.assertEqual((total,guards),(9,3))

if __name__=='__main__': unittest.main()
