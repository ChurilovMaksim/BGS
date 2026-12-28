"""Timeout cleanup and incremental receipt controls for the workspace runner."""
from pathlib import Path
import io
import json
import os
import subprocess
import sys
import tempfile
import threading
import time
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import verify_workspace as runner


class WorkspaceProgressTests(unittest.TestCase):
    def test_completion_receipts_are_immediate_and_final_order_is_stable(self):
        items = [("slow", None, None), ("fast", None, None)]
        fast_done = threading.Event()
        stream = io.StringIO()

        def check(item):
            name = item[0]
            if name == "slow":
                self.assertTrue(fast_done.wait(2))
                time.sleep(.10)
            else:
                fast_done.set()
            return {"name": name, "exit_code": 0}

        rows = runner.collect_checks(items, check, 2, stream)
        self.assertEqual([x["name"] for x in rows], ["slow", "fast"])
        events = [json.loads(line) for line in stream.getvalue().splitlines()]
        self.assertEqual([x["index"] for x in events], [1, 0])
        self.assertEqual([x["row"]["name"] for x in events], ["fast", "slow"])
        self.assertTrue(all(x["event"] == "check_completed" for x in events))

    def test_runner_exception_is_recorded_and_propagates(self):
        stream = io.StringIO()
        def fail(_):
            raise ValueError("fixture failure")
        with self.assertRaisesRegex(ValueError, "fixture failure"):
            runner.collect_checks([("bad", None, None)], fail, 1, stream)
        x = json.loads(stream.getvalue())
        self.assertEqual(x["event"], "runner_error")
        self.assertEqual(x["name"], "bad")
        self.assertEqual(x["error_type"], "ValueError")

    def test_nonzero_exit_code_preserved(self):
        with tempfile.TemporaryDirectory() as tmp:
            with open(Path(tmp) / "log", "w") as log:
                code = runner.run_bounded_command(
                    [sys.executable, "-c", "raise SystemExit(17)"],
                    cwd=tmp, env=os.environ.copy(), stream=log, timeout=5)
            self.assertEqual(code, 17)

    @unittest.skipUnless(os.name == "posix", "POSIX process-group test")
    def test_timeout_kills_ordinary_descendants(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            started = root / "child-started"
            sentinel = root / "late-writer"
            child = (
                "from pathlib import Path; import time; "
                f"Path({str(started)!r}).write_text('started'); "
                f"time.sleep(2.5); Path({str(sentinel)!r}).write_text('late')"
            )
            parent = (
                "import subprocess,sys,time; "
                f"subprocess.Popen([sys.executable,'-c',{child!r}]); "
                "time.sleep(5)"
            )
            with open(root / "log", "w") as log:
                code = runner.run_bounded_command(
                    [sys.executable, "-c", parent], cwd=tmp,
                    env=os.environ.copy(), stream=log, timeout=1.5)
            self.assertEqual(code, 124)
            self.assertTrue(started.exists(), "descendant actually started")
            time.sleep(1.3)
            self.assertFalse(sentinel.exists(), "timed-out descendant must not write evidence later")


if __name__ == "__main__":
    unittest.main()
