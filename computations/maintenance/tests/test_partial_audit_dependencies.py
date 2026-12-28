"""Fail-closed review of dependencies on partially reproduced claims."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SOURCE = Path(__file__).resolve().parents[2] / 'verification/scientific_registry_audit.py'
SPEC = importlib.util.spec_from_file_location('bgs_partial_audit_dependencies', SOURCE)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class PartialDependencyReviews(unittest.TestCase):
    def test_require_exact_census_and_edges_even_when_registry_proved(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'record').mkdir()
            (root / 'record/review.md').write_text('Archived scope only.\n')
            path = root / 'record/reviewed_partial_audit_dependencies.json'
            partial = {'B': {'verdict': 'PARTIAL_PROOF_AUDIT', 'receipt': 'legacy/receipt.json'}}
            claims = {'A': {'id': 'A', 'state': 'proved', 'dependencies': ['B']},
                      'B': {'id': 'B', 'state': 'proved', 'dependencies': []},
                      'C': {'id': 'C', 'state': 'open', 'dependencies': []}}
            row = {'claim': 'A', 'dependency': 'B', 'consumer_state': 'proved',
                   'dependency_state': 'proved', 'classification': 'archived_finite_evidence_only',
                   'scope': 'Archived data, no raw reconstruction.', 'reviews': ['record/review.md']}
            data = {'schema': 'bgs-reviewed-partial-audit-dependency-v1',
                    'scope': 'partial review only', 'partial_review_claims': partial, 'edges': [row]}
            def save():
                path.write_text(json.dumps(data))
            with patch.object(MODULE, 'ROOT', root):
                save(); MODULE.audit_partial_review_dependency_edges(claims, partial)
                claims['C']['dependencies'].append('B')
                with self.assertRaisesRegex(SystemExit, 'missing=.*C'):
                    MODULE.audit_partial_review_dependency_edges(claims, partial)
                claims['C']['dependencies'].clear()
                claims['A']['dependencies'].clear()
                with self.assertRaisesRegex(SystemExit, 'stale=.*A'):
                    MODULE.audit_partial_review_dependency_edges(claims, partial)
                claims['A']['dependencies'].append('B')
                claims['A']['state'] = 'conditional'
                with self.assertRaisesRegex(SystemExit, 'changed=.*A'):
                    MODULE.audit_partial_review_dependency_edges(claims, partial)
                claims['A']['state'] = 'proved'
                with self.assertRaisesRegex(SystemExit, 'census changed'):
                    MODULE.audit_partial_review_dependency_edges(claims, {})
                with self.assertRaisesRegex(SystemExit, 'census changed'):
                    MODULE.audit_partial_review_dependency_edges(claims, {'B': {'verdict': 'PARTIAL_OTHER', 'receipt': 'x'}})
                data['edges'].append(row.copy()); save()
                with self.assertRaisesRegex(SystemExit, 'duplicate'):
                    MODULE.audit_partial_review_dependency_edges(claims, partial)
                data['edges'].pop(); row['reviews'] = ['../outside.md']; save()
                with self.assertRaisesRegex(SystemExit, 'not a canonical'):
                    MODULE.audit_partial_review_dependency_edges(claims, partial)
                row['reviews'] = ['record/review.md']; row['classification'] = 'all_proved'; save()
                with self.assertRaisesRegex(SystemExit, 'classification'):
                    MODULE.audit_partial_review_dependency_edges(claims, partial)
                row['classification'] = 'archived_finite_evidence_only'; save()
                MODULE.audit_partial_review_dependency_edges(claims, partial)

if __name__ == '__main__':
    unittest.main()
