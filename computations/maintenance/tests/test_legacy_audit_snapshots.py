"""Negative controls for the historical-review freshness indicator."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/"computations/verification"))
from legacy_audit_coverage import coverage, reviewed_snapshot_issues


class LegacyAuditSnapshotTests(unittest.TestCase):
    def test_unreviewed_source_and_contract_changes_are_detected(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            folder=root/"record/audits/legacy_batch1_test"
            folder.mkdir(parents=True)
            proof=root/"proof.md";proof.write_text("original proof\n")
            note=folder/"audit.md";note.write_text("independent note\n")
            cid="BGS-TEST-001"
            claim={"id":cid,"title":"Test","state":"proved","source":"proof.md",
                   "boundary":"finite","dependencies":[]}
            registry=root/"record/claims.json"
            def save_registry():
                registry.write_text(json.dumps({"claims":[claim]}))
            save_registry()
            path=folder/"review_receipt.json"
            row={"id":cid,"registered_state":"proved","audit":str(note.relative_to(root)),"scope":"test"}
            path.write_text(json.dumps({"schema":"bgs-legacy-proof-review-receipt-v1","base":"test","claims":[row]}))
            fields=["id","title","state","source","boundary","dependencies","proof_dependencies","external_dependencies"]
            obj={k:claim.get(k) for k in fields}
            contract=hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()
            snap={"schema":"bgs-legacy-review-source-snapshots-v1","contract_fields":fields,"claims":{
                cid:{"receipt":str(path.relative_to(root)),"contract_sha256":contract,
                     "direct_source_sha256":{"proof.md":hashlib.sha256(proof.read_bytes()).hexdigest()}}}}
            sp=root/"record/audits/legacy_review_source_snapshots.json"
            sp.write_text(json.dumps(snap))
            out=coverage(root)
            self.assertEqual(out["unique_reviewed_claims"],1)
            self.assertEqual(out["changed_direct_source_or_contract_requires_review"],{})
            proof.write_text("modified proof\n")
            self.assertEqual(coverage(root)["changed_direct_source_or_contract_requires_review"],{cid:["proof.md"]})
            claim["boundary"]="asymptotic";save_registry()
            self.assertEqual(coverage(root)["changed_direct_source_or_contract_requires_review"],{cid:["claim contract","proof.md"]})
            claim["state"]="open";save_registry()
            self.assertEqual(coverage(root)["changed_state_requires_review"],[cid])
            sp.unlink()
            self.assertEqual(coverage(root)["missing_current_source_snapshot"],[cid])
            # Numeric batch order, not lexical order, determines succession.
            for batch,state in [(9,"verification-pending"),(11,"proved")]:
                folder2=root/f"record/audits/legacy_batch{batch}_test"
                folder2.mkdir()
                newrow=dict(row,registered_state=state,independent_analytic_review="PASS_WITH_REGISTERED_SCOPE" if batch==11 else "STATUS_ONLY_VERIFICATION_PENDING")
                (folder2/"review_receipt.json").write_text(json.dumps({"schema":"bgs-legacy-proof-review-receipt-v1","base":"test","claims":[newrow]}))
            latest=coverage(root)
            self.assertEqual(latest["reviewed_registered_states"],{"proved":1})
            self.assertEqual(latest["complete_scoped_proof_reviews"],1)


    def test_missing_required_proof_dependency_digest_is_detected(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            folder=root/"record/audits/legacy_batch1_test"
            folder.mkdir(parents=True)
            proof=root/"proof.md"; proof.write_text("proof")
            dep=root/"dependency.md"; dep.write_text("dependency")
            cid="BGS-TEST-001"
            claim={"id":cid,"title":"test","state":"proved","source":"proof.md",
                   "boundary":"finite","dependencies":[],"proof_dependencies":["dependency.md"]}
            (root/"record/claims.json").write_text(json.dumps({"claims":[claim]}))
            receipt=folder/"review_receipt.json"
            receipt.write_text(json.dumps({"schema":"bgs-legacy-proof-review-receipt-v1","base":"test",
                 "claims":[{"id":cid,"registered_state":"proved","scope":"test"}]}))
            fields=["id","title","state","source","boundary","dependencies","proof_dependencies","external_dependencies"]
            contract=hashlib.sha256(json.dumps({k:claim.get(k) for k in fields},sort_keys=True,
                                              separators=(",",":"),ensure_ascii=False).encode()).hexdigest()
            snapshot={"schema":"bgs-legacy-review-source-snapshots-v1","contract_fields":fields,
                      "claims":{cid:{"receipt":str(receipt.relative_to(root)),"contract_sha256":contract,
                      "direct_source_sha256":{"proof.md":hashlib.sha256(proof.read_bytes()).hexdigest()}}}}
            sp=root/"record/audits/legacy_review_source_snapshots.json"
            sp.write_text(json.dumps(snapshot))
            self.assertEqual(coverage(root)["changed_direct_source_or_contract_requires_review"],
                             {cid:["missing reviewed source digest: dependency.md"]})
            snapshot["claims"][cid]["direct_source_sha256"]["dependency.md"]=hashlib.sha256(dep.read_bytes()).hexdigest()
            sp.write_text(json.dumps(snapshot))
            self.assertEqual(coverage(root)["changed_direct_source_or_contract_requires_review"],{})
            dep.write_text("changed dependency")
            self.assertEqual(coverage(root)["changed_direct_source_or_contract_requires_review"],{cid:["dependency.md"]})

    def test_reviewed_gate_does_not_promote_or_block_later_unreviewed_ids(self):
        result={"changed_state_requires_review":[],
                "changed_direct_source_or_contract_requires_review":{},
                "missing_current_source_snapshot":[],
                "unreviewed_count":1}
        self.assertFalse(any(reviewed_snapshot_issues(result).values()))
        result["changed_direct_source_or_contract_requires_review"]={"BGS-TEST-001":["missing reviewed source digest: dependency.md"]}
        self.assertTrue(any(reviewed_snapshot_issues(result).values()))
