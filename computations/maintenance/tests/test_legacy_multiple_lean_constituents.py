"""Preserve the exact sealed multi-module receipt spelling, validate every path."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/"computations/verification"))
from legacy_audit_coverage import coverage


class LegacyMultipleLeanConstituents(unittest.TestCase):
    def test_every_member_checked(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            d=root/"record/audits/legacy_batch1_test"
            d.mkdir(parents=True)
            formal=root/"formalization/Bgs"
            formal.mkdir(parents=True)
            (formal/"A.lean").write_text("theorem a : True := trivial\n")
            (formal/"B.lean").write_text("theorem b : True := trivial\n")
            (root/"proof.md").write_text("proof")
            (d/"audit.md").write_text("audit")
            cid="BGS-TEST-001"
            claim={"id":cid,"title":"Test","state":"proved","source":"proof.md",
                   "boundary":"finite","dependencies":[]}
            (root/"record/claims.json").write_text(json.dumps({"claims":[claim]}))
            receipt=d/"review_receipt.json"
            row={"id":cid,"registered_state":"proved","audit":str((d/"audit.md").relative_to(root)),
                 "lean_constituent":"formalization/Bgs/A.lean; formalization/Bgs/B.lean",
                 "scope":"finite only"}
            def save():
                receipt.write_text(json.dumps({"schema":"bgs-legacy-proof-review-receipt-v1","base":"test","claims":[row]}))
            save()
            self.assertEqual(coverage(root)["unique_reviewed_claims"],1)
            (formal/"B.lean").unlink()
            with self.assertRaisesRegex(ValueError,"Missing or unsafe lean_constituent"):
                coverage(root)
            row["lean_constituent"]="formalization/Bgs/A.lean; ../escape.lean"
            save()
            with self.assertRaisesRegex(ValueError,"Malformed lean_constituent"):
                coverage(root)


if __name__=="__main__":
    unittest.main()
