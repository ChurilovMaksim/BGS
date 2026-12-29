"""Exact live and predecessor byte binding; guard migration mutation controls."""
import hashlib
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT/'computations/maintenance'))
import hilbert_guard_migration as migration


class EarlyGuardBindings(unittest.TestCase):
    def test_strict_roundtrip_and_negative_controls(self):
        rows = migration._records()
        self.assertEqual(len(rows), 42)
        for key, row in rows.items():
            current = (ROOT/key).read_bytes()
            published = migration.published_bytes(ROOT, ROOT/key)
            with self.subTest(path=key):
                self.assertEqual(hashlib.sha256(published).hexdigest(), row['published_sha256'])
                self.assertNotEqual(published, current)
                for bad in (current+b' ', published):
                    with self.assertRaisesRegex(ValueError, 'current early-guard'):
                        migration.reconstruct_published(bad,row)
                with self.assertRaisesRegex(ValueError, 'immutable source'):
                    migration.reconstruct_published(current,dict(row,published_guard='# mutated'))
                with self.assertRaisesRegex(ValueError, 'exact offset'):
                    migration.reconstruct_published(current,dict(row,early_offset=row['early_offset'] + 1))
