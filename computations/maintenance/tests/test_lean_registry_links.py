"""Structural Lean link tests, not theorem equivalence or compiler checks."""
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SOURCE = Path(__file__).resolve().parents[2] / "verification/scientific_registry_audit.py"
SPEC = importlib.util.spec_from_file_location("bgs_lean_registry_links", SOURCE)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class LeanRegistryLinkTests(unittest.TestCase):
    def test_structural_link_and_comment_guards(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            base = root / "formalization"
            (base / "Bgs").mkdir(parents=True)
            (base / "drafts").mkdir()
            (base / "Bgs.lean").write_text(
                "/- /- nested comment -/\nimport Bgs.Draft\n-/\n"
                "-- import Bgs.Draft\nimport Bgs.Valid -- import Bgs.Draft\n")
            (base / "Bgs/Valid.lean").write_text(
                'import Mathlib\n def str := "import Bgs.Draft"\n')
            (base / "Bgs/Draft.lean").write_text("import Mathlib\n")
            (base / "drafts/Prototype.lean").write_text("import Mathlib\n")
            (base / "README.md").write_text("not Lean")
            (root / "External.lean").write_text("import Mathlib\n")
            (base / "Bgs/Fake.lean").mkdir()
            (base / "Transitive.lean").symlink_to(root / "External.lean")
            with patch.object(MODULE, "ROOT", root):
                active = MODULE.active_lean_paths(root)
                self.assertEqual(active, {base / "Bgs.lean", base / "Bgs/Valid.lean"})
                MODULE.require_lean_path("formalization/Bgs/Valid.lean", active, "TEST")
                for rel in ("formalization/README.md", "formalization/Bgs",
                            "formalization/Bgs/Fake.lean", "formalization/Bgs/Draft.lean",
                            "formalization/drafts/Prototype.lean", "formalization/Transitive.lean",
                            "formalization/../External.lean", "formalization/Bgs/../Bgs/Valid.lean",
                            str(base / "Bgs/Valid.lean"), None):
                    with self.subTest(rel=rel):
                        with self.assertRaises(SystemExit):
                            MODULE.require_lean_path(rel, active, "TEST")
                (base / "Bgs.lean").write_text("import Bgs.Missing\n")
                with self.assertRaisesRegex(SystemExit, "missing or out-of-tree"):
                    MODULE.active_lean_paths(root)

    def test_indirect_import_is_reachable(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            base = root / "formalization"
            (base / "Bgs").mkdir(parents=True)
            (base / "Bgs.lean").write_text("import Bgs.First\n")
            (base / "Bgs/First.lean").write_text("import Bgs.Second\n")
            (base / "Bgs/Second.lean").write_text("import Mathlib\n")
            self.assertIn(base / "Bgs/Second.lean", MODULE.active_lean_paths(root))


if __name__ == "__main__":
    unittest.main()
