"""Pin exact three-cycle contact receipt without duplicating the heavy replay.

The argument-free verification program is executed in the full workspace
replay and enforces the same receipt internally under normal and -OO runs.
"""
import ast
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[3]
REPLAY = ROOT / "computations/verification/replay_native_three_cycle_energy_contact.py"
EVIDENCE = ROOT / "evidence/research/native_generic_three_cycle_energy_contact_all_branch_certificate"

class NativeThreeCycleContactReceipt(unittest.TestCase):
    def test_receipt_and_fail_closed_guard(self):
        tree = ast.parse(REPLAY.read_text())
        assignments = [
            node.value.value for node in ast.walk(tree)
            if isinstance(node, ast.Assign)
            and any(isinstance(t, ast.Name) and t.id == "expected_receipt" for t in node.targets)
            and isinstance(node.value, ast.Constant)
        ]
        self.assertEqual(len(assignments), 1)
        expected = json.loads((EVIDENCE / "expected.json").read_text())
        self.assertEqual(json.loads(assignments[0]), expected)
        self.assertEqual(expected["total"], 280)
        self.assertEqual(len(expected["direct"]), 13)
        self.assertEqual(len(expected["moore_tests"]), 30)
        guards = [
            node for node in ast.walk(tree)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
            and node.func.id == "require" and node.args
            and isinstance(node.args[0], ast.Compare)
            and isinstance(node.args[0].left, ast.Name)
            and node.args[0].left.id == "observed"
            and any(isinstance(t, ast.Name) and t.id == "expected_receipt"
                    for t in node.args[0].comparators)
        ]
        self.assertEqual(len(guards), 1)
        self.assertFalse(any(isinstance(node, ast.Assert) for node in ast.walk(tree)))
        stdout = (EVIDENCE / "expected_stdout.txt").read_text().splitlines()
        self.assertEqual(json.loads(stdout[-2]), expected)
        self.assertEqual(stdout[-1], "PASS all 280 contact groups, 13 direct residual groups")

if __name__ == "__main__":
    unittest.main()
