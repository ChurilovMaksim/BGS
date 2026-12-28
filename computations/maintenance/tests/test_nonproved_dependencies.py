"""Structural controls for explicit review of nonproved prerequisites."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SOURCE = Path(__file__).resolve().parents[2] / "verification/scientific_registry_audit.py"
SPEC = importlib.util.spec_from_file_location("bgs_nonproved_dependencies", SOURCE)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class NonprovedDependencyReviews(unittest.TestCase):
    def test_require_exact_reviewed_edge_and_current_state(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "record").mkdir()
            (root / "record/review.md").write_text("The first claim uses only the target's definition.\n")
            data = {"schema": "bgs-reviewed-nonproved-dependency-v1",
                    "scope": "definition/context only",
                    "edges": [{"claim": "A", "dependency": "B", "dependency_state": "open",
                               "classification": "definition_only", "scope": "No use of truth.",
                               "review": "record/review.md"}]}
            path = root / "record/reviewed_nonproved_dependencies.json"
            claims = {"A": {"id": "A", "state": "proved", "dependencies": ["B"]},
                      "B": {"id": "B", "state": "open", "dependencies": []},
                      "C": {"id": "C", "state": "conditional", "dependencies": []}}
            def save():
                path.write_text(json.dumps(data))
            with patch.object(MODULE, "ROOT", root):
                save()
                MODULE.audit_nonproved_dependency_edges(claims)
                claims["A"]["dependencies"].append("C")
                with self.assertRaisesRegex(SystemExit, "missing=.*C"):
                    MODULE.audit_nonproved_dependency_edges(claims)
                claims["A"]["dependencies"].pop()
                claims["B"]["state"] = "proved"
                with self.assertRaisesRegex(SystemExit, "stale=.*B"):
                    MODULE.audit_nonproved_dependency_edges(claims)
                claims["B"]["state"] = "conditional"
                with self.assertRaisesRegex(SystemExit, "changed=.*B"):
                    MODULE.audit_nonproved_dependency_edges(claims)
                claims["B"]["state"] = "open"
                data["edges"].append(data["edges"][0].copy())
                save()
                with self.assertRaisesRegex(SystemExit, "duplicate"):
                    MODULE.audit_nonproved_dependency_edges(claims)
                data["edges"].pop()
                data["edges"][0]["review"] = "../outside.md"
                save()
                with self.assertRaisesRegex(SystemExit, "unsafe"):
                    MODULE.audit_nonproved_dependency_edges(claims)

if __name__ == "__main__":
    unittest.main()
