"""Registry preflight must mirror current read-only CI steps and fail closed."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import subprocess

from computations.maintenance import registry_preflight as P


class RegistryPreflightTests(unittest.TestCase):
    def setUp(self):
        self.text=(P.ROOT/".github/workflows/ci.yml").read_text()
    def test_exact_current_ci_plan(self):
        P.validate_plan(self.text)
        self.assertEqual(len(P.SCIENCE)+len(P.STRUCTURE),13)
    def test_removed_gate_rejected(self):
        q=self.text.replace("          python computations/maintenance/render_bibliography.py --check\n","",1)
        with self.assertRaisesRegex(ValueError,"plan differs"):
            P.validate_plan(q)
    def test_extra_gate_rejected(self):
        q=self.text.replace("          python computations/maintenance/render_bibliography.py --check\n",
            "          python computations/maintenance/render_bibliography.py --check\n"
            "          python computations/verification/other.py\n",1)
        with self.assertRaisesRegex(ValueError,"plan differs"):
            P.validate_plan(q)
    def test_arbitrary_shell_command_rejected(self):
        q=self.text.replace("python computations/maintenance/render_bibliography.py --check",
            "curl https://example.invalid",1)
        with self.assertRaisesRegex(ValueError,"unrecognized workflow command"):
            P.validate_plan(q)
    def test_structure_command_drift_rejected(self):
        q=self.text.replace("run: python computations/verification/text_control_audit.py",
            "run: python computations/verification/text_control_audit.py --skip",1)
        with self.assertRaisesRegex(ValueError,"plan differs"):
            P.validate_plan(q)
    def test_duplicate_job_rejected(self):
        with self.assertRaisesRegex(ValueError,"duplicate"):
            P.validate_plan(self.text+"\n  scientific-registry:\n")
    def test_fail_closed_and_receipt(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            workflow=root/".github/workflows/ci.yml";workflow.parent.mkdir(parents=True)
            workflow.write_text(self.text)
            for cmd in P.SCIENCE+P.STRUCTURE:
                p=root/cmd[0];p.parent.mkdir(parents=True,exist_ok=True);p.write_text("test")
            logs=root/"out"
            result=subprocess.CompletedProcess(args=[],returncode=9,stdout=b"bad",stderr=b"")
            with patch.object(P.subprocess,"check_output",side_effect=[b"abc",b"",b""]), \
                 patch.object(P.subprocess,"run",return_value=result) as run:
                self.assertEqual(P.run_plan(root,logs),1)
                self.assertEqual(run.call_count,1)
                self.assertEqual(run.call_args.args[0][1:],list(P.SCIENCE[0]))
            r=json.loads((logs/"receipt.json").read_text())
            self.assertEqual(r["status"],"FAIL")
            self.assertEqual(r["planned_steps"],13)
            self.assertEqual(len(r["commands"]),1)
            self.assertEqual(r["commands"][0]["exit"],9)
            self.assertEqual(r["commands"][0]["log_sha256"],P.sha(b"bad"))
            with self.assertRaises(FileExistsError):
                P.run_plan(root,logs)
    def test_midcheck_source_mutation_is_failure(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            workflow=root/".github/workflows/ci.yml";workflow.parent.mkdir(parents=True)
            workflow.write_text(self.text)
            for cmd in P.SCIENCE+P.STRUCTURE:
                p=root/cmd[0];p.parent.mkdir(parents=True,exist_ok=True);p.write_text("test")
            def run(args,**kw):
                (root/P.SCIENCE[0][0]).write_text("changed")
                return subprocess.CompletedProcess(args,0,b"ok",b"")
            with patch.object(P.subprocess,"check_output",side_effect=[b"abc",b"",b""]), \
                 patch.object(P.subprocess,"run",side_effect=run):
                self.assertEqual(P.run_plan(root,root/"out"),1)
            r=json.loads((root/"out/receipt.json").read_text())
            self.assertFalse(r["command_sources_unchanged"])
            self.assertEqual(r["status"],"FAIL")
if __name__=="__main__":
    unittest.main()
