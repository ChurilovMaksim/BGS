import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from audit_registry_union import digest, plan, read_json


def row(n, value):
    return {"id": f"BGS-TRACE-{n:03}", "statement": value}


def doc(*rows):
    return {"schema": "bgs-claims-v1", "claims": list(rows)}


class RegistryUnionTest(unittest.TestCase):
    def test_disjoint_changes(self):
        old = row(1, "old")
        a, b = row(2, "left"), row(3, "right")
        self.assertEqual(plan(doc(old), doc(old,a), doc(old,b))["counts"]["union"], 3)

    def test_same_change(self):
        old, new = row(1,"old"), row(1,"new")
        self.assertEqual(plan(doc(old),doc(new),doc(new))["selection_counts"], {"both":1})

    def test_conflict_requires_review(self):
        old, a, b = row(1,"old"), row(1,"A"), row(1,"B")
        result=plan(doc(old),doc(a),doc(b))
        self.assertEqual(result["counts"]["unresolved"],1)
        review={"base":digest(old),"left":digest(a),"right":digest(b),
                "choose":"right","rationale":"Independent review receipt"}
        self.assertEqual(plan(doc(old),doc(a),doc(b),{old["id"]: review})["counts"]["unresolved"],0)
        review["left"]="f"*64
        with self.assertRaises(ValueError):
            plan(doc(old),doc(a),doc(b),{old["id"]: review})

    def test_reject_delete(self):
        old=row(1,"old")
        with self.assertRaises(ValueError):
            plan(doc(old),doc(),doc(old))

    def test_reject_duplicate_id(self):
        old=row(1,"old")
        with self.assertRaises(ValueError):
            plan(doc(old,old),doc(old),doc(old))

    def test_reject_unused_review(self):
        old=row(1,"old")
        with self.assertRaises(ValueError):
            plan(doc(old),doc(old),doc(old),{old["id"]:{}})

    def test_reject_duplicate_json_key(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"duplicate.json"
            path.write_text('{"a":1,"a":2}')
            with self.assertRaises(ValueError):
                read_json(path)


if __name__ == "__main__":
    unittest.main()
