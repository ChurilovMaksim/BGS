"""Cross-consumer controls for the literal Lean header and lexical census."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "computations" / "maintenance"))
sys.path.insert(0, str(ROOT / "computations" / "verification"))
import lean_source_graph as source
import scientific_registry_audit as registry
import repository_audit as repository
import render_results


class LeanSourceGraphTests(unittest.TestCase):
    def make_tree(self, root):
        base = root / "formalization"
        (base / "Bgs").mkdir(parents=True)
        (base / "Bgs.lean").write_text(
            "module\n/- outer /- nested -/\nimport Bgs.Ghost\n-/\n"
            "public import Bgs.First -- actually reachable\n"
            'def txt := "import Bgs.Ghost"\n'
            '-- import Bgs.Ghost\n')
        (base / "Bgs/First.lean").write_text(
            "module\nmeta import Bgs.Second\n"
            "/- native_decide /- nested -/ native_decide -/\n"
            'def txt := "native_decide"\n'
            "theorem ok : True := by native_decide\n")
        (base / "Bgs/Second.lean").write_text("import Mathlib\n")
        return base

    def test_graph_and_census_agree(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            base = self.make_tree(root)
            expected = {base / "Bgs.lean", base / "Bgs/First.lean", base / "Bgs/Second.lean"}
            self.assertEqual(source.active_lean_paths(root), expected)
            self.assertEqual(registry.active_lean_paths(root), expected)
            with patch.object(repository, "ROOT", root):
                repository.check_lean_coverage()
            self.assertEqual(render_results.lean_stats(root),
                             {"modules": 2, "native": {"Bgs/First.lean": 1}})

    def test_root_aggregator_native_invocation_is_counted(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            base = self.make_tree(root)
            aggregator = base / "Bgs.lean"
            initial = aggregator.read_text()
            aggregator.write_text(initial + "\n-- native_decide\n"
                                  'def literal := "native_decide"\n'
                                  "theorem root_guard : True := by native_decide\n")
            self.assertEqual(render_results.lean_stats(root),
                             {"modules": 2, "native": {"Bgs.lean": 1, "Bgs/First.lean": 1}})

    def test_commented_import_does_not_cover_orphan(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            base = self.make_tree(root)
            (base / "Bgs/Ghost.lean").write_text("import Mathlib\n")
            with patch.object(repository, "ROOT", root):
                with self.assertRaisesRegex(RuntimeError, "does not reach"):
                    repository.check_lean_coverage()
            with self.assertRaisesRegex(source.LeanSourceError, "does not reach"):
                render_results.lean_stats(root)

    def test_missing_and_cyclic_imports_fail_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            base = self.make_tree(root)
            (base / "Bgs/Second.lean").write_text("import Bgs.First\n")
            with self.assertRaisesRegex(source.LeanSourceError, "cyclic"):
                source.active_lean_paths(root)
            (base / "Bgs/Second.lean").unlink()
            with self.assertRaisesRegex(SystemExit, "missing or out-of-tree"):
                registry.active_lean_paths(root)

    def test_symlinked_imports_fail_closed_for_all_consumers(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            base = self.make_tree(root)
            target = base / "Bgs/Second.lean"
            target.unlink()
            internal = base / "Bgs/Internal.lean"
            external = root / "Outside.lean"
            for other in (internal, external):
                other.write_text("import Mathlib\n")
                target.symlink_to(other)
                message = r"^missing or out-of-tree active Lean import: Bgs\.Second$"
                with self.assertRaisesRegex(source.LeanSourceError, message):
                    source.active_lean_paths(root)
                with self.assertRaisesRegex(SystemExit, r"^scientific-registry-audit: " + message[1:]):
                    registry.active_lean_paths(root)
                with patch.object(repository, "ROOT", root):
                    with self.assertRaisesRegex(RuntimeError, message):
                        repository.check_lean_coverage()
                with self.assertRaisesRegex(source.LeanSourceError, message):
                    render_results.lean_stats(root)
                target.unlink()

    def test_top_level_formalization_symlink_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            top = Path(tmp)
            root = top / "repo"
            root.mkdir()
            external = top / "outside"
            external.mkdir()
            (external / "Bgs.lean").write_text("import Mathlib\n")
            (root / "formalization").symlink_to(external, target_is_directory=True)
            message = r"^missing or symlinked formalization source directory$"
            with self.assertRaisesRegex(source.LeanSourceError, message):
                source.active_lean_paths(root)
            with self.assertRaisesRegex(SystemExit, r"^scientific-registry-audit: " + message[1:]):
                registry.active_lean_paths(root)
            with patch.object(repository, "ROOT", root):
                with self.assertRaisesRegex(RuntimeError, message):
                    repository.check_lean_coverage()
            with self.assertRaisesRegex(source.LeanSourceError, message):
                render_results.lean_stats(root)

    def test_explicit_admissions_and_comments(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            base = self.make_tree(root)
            active = source.active_lean_paths(root)
            target = base / "Bgs/Second.lean"
            target.write_text(
                'import Mathlib\n/- sorry /- admit -/ axiom -/\n'
                'def x := r#"a "sorry" and admit and axiom"#\n'
                "def c := '\"'\n"
                "theorem ok' : True := by trivial\n")
            source.reject_explicit_admissions(active)
            for snippet in ("theorem bad : False := by sorry",
                            "theorem bad : False := by admit",
                            "axiom bad : False",
                            "theorem bad : False := sorryAx False true"):
                with self.subTest(snippet=snippet):
                    target.write_text("import Mathlib\n" + snippet + "\n")
                    with patch.object(repository, "ROOT", root):
                        with self.assertRaisesRegex(RuntimeError, "explicit Lean admission"):
                            repository.check_lean_coverage()
    def test_restricted_header_grammar(self):
        self.assertEqual(source.local_imports(
            "module\npublic meta import Bgs.A\nimport all Bgs.B\n"
            "import Bgs.C /- comment -/\n"), {"Bgs.A", "Bgs.B", "Bgs.C"})
        for text in ("import\nBgs.A\n", "import Bgs.A Bgs.B\n",
                     "public import Bgs.A\n", "module\npublic import all Bgs.A\n",
                     "import Bgs.A..B\n", "/- never closed"):
            with self.subTest(text=text):
                with self.assertRaises(source.LeanSourceError):
                    source.local_imports(text)


if __name__ == "__main__":
    unittest.main()
