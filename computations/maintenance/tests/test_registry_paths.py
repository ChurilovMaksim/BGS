"""Reproducibility guard for registered paths; no external machine aliases."""
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SOURCE = Path(__file__).resolve().parents[2] / "verification/scientific_registry_audit.py"
SPEC = importlib.util.spec_from_file_location("registry_paths", SOURCE)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class RegistryPathTests(unittest.TestCase):
    def test_duplicate_and_malformed_receipt_lists_fail_closed(self):
        for field in ("evidence", "verifiers", "formalization", "manuscript", "proof_dependencies"):
            self.assertEqual(MODULE.require_distinct_path_list(["a", "b"], field, "BGS-TEST-001"), ["a", "b"])
            self.assertEqual(MODULE.require_distinct_path_list([], field, "BGS-TEST-001"), [])
            with self.assertRaisesRegex(SystemExit, "duplicate path"):
                MODULE.require_distinct_path_list(["a", "a"], field, "BGS-TEST-001")
            for malformed in (None, "a", ["a", None], [["a"]]):
                with self.assertRaisesRegex(SystemExit, "list of repository paths"):
                    MODULE.require_distinct_path_list(malformed, field, "BGS-TEST-001")

    def test_relative_canonical_and_build_exemption(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            (root/"evidence").mkdir()
            (root/"evidence/source.json").write_text("{}")
            (root/"alias.json").symlink_to(root/"evidence/source.json")
            with patch.object(MODULE,"ROOT",root):
                MODULE.require_path("evidence/")
                MODULE.require_path("evidence/source.json")
                MODULE.require_path("build/generated.json",allow_build=True)
                for rel in (None,"","../outside","evidence/../evidence/source.json",
                            "evidence//source.json","./evidence/source.json",
                            "evidence\\source.json","alias.json",str(root/"evidence/source.json"),
                            "build/../../outside","/tmp"):
                    with self.subTest(rel=rel):
                        with self.assertRaises(SystemExit):
                            MODULE.require_path(rel,allow_build=True)
                with self.assertRaisesRegex(SystemExit,"does not exist"):
                    MODULE.require_path("evidence/absent.json")

if __name__=="__main__":
    unittest.main()
