"""The serial FourCut prebuild cannot hide any failed target in a successful tee."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "build_lean_verified.sh"


class LeanSerialPrebuild(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.addCleanup(self.temp.cleanup)
        self.script = self.root / "computations/maintenance/build_lean_verified.sh"
        self.script.parent.mkdir(parents=True)
        shutil.copyfile(SCRIPT, self.script)
        self.modules = self.root / "formalization/Bgs"
        self.modules.mkdir(parents=True)
        self.certs = ["FourCutKernelPairCert5_0", "FourCutKernelPairCert8_0"]
        for name in self.certs:
            (self.modules / (name + ".lean")).write_text("")
        self.bin = self.root / "bin"
        self.bin.mkdir()
        lake = self.bin / "lake"
        lake.write_text('''#!/bin/bash
printf '%s\n' "$*" >> "$CALLS"
if [[ "$*" == "$FAIL_TARGET" ]]; then
  echo 'intentional target failure' >&2
  exit 17
fi
''')
        lake.chmod(0o755)
        self.calls_path = self.root / "calls"

    def run_build(self, failure=""):
        self.calls_path.unlink(missing_ok=True)
        env = os.environ.copy()
        env["PATH"] = str(self.bin) + os.pathsep + env["PATH"]
        env["CALLS"] = str(self.calls_path)
        env["FAIL_TARGET"] = failure
        run = subprocess.run(["bash", str(self.script), str(self.root / "lean.log")],
                             env=env, capture_output=True, text=True)
        calls = self.calls_path.read_text().splitlines() if self.calls_path.is_file() else []
        return run, calls

    def test_all_certificates_then_complete_default(self):
        run, calls = self.run_build()
        self.assertEqual(run.returncode, 0, run.stderr + run.stdout)
        self.assertEqual(calls, ["--wfail build +Bgs.FourCutKernelCore",
                                 *["--wfail build +Bgs." + x for x in self.certs],
                                 "build"])

    def test_certificate_failure_stops_before_default(self):
        target = "--wfail build +Bgs." + self.certs[0]
        run, calls = self.run_build(target)
        self.assertNotEqual(run.returncode, 0)
        self.assertEqual(calls, ["--wfail build +Bgs.FourCutKernelCore", target])

    def test_missing_certificates_fail_closed(self):
        for name in self.certs:
            (self.modules / (name + ".lean")).unlink()
        run, calls = self.run_build()
        self.assertNotEqual(run.returncode, 0)
        self.assertEqual(calls, ["--wfail build +Bgs.FourCutKernelCore"])

    def test_default_build_failure_survives_tee(self):
        run, calls = self.run_build("build")
        self.assertNotEqual(run.returncode, 0)
        self.assertEqual(calls[-1], "build")


if __name__ == "__main__":
    unittest.main()
