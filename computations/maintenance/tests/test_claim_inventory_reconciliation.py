"""Conservative reconciliation may refresh metadata, never declare proof."""
import copy
import json
from pathlib import Path
import tempfile
import subprocess
import sys
import unittest

from computations.maintenance.reconcile_claim_inventory import blob_id, reconcile


def encode(data):
    return json.dumps(data, ensure_ascii=False, indent=2).encode()


class InventoryReconciliationTests(unittest.TestCase):
    def setUp(self):
        claims=[
            {"id":"BGS-TRACE-001","title":"Finite lemma","state":"proved",
             "ledger_status":"scoped","boundary":"finite only",
             "source":"source.md","evidence":["note.md"],"verifiers":[],
             "formalization":[],"dependencies":[],"external_dependencies":[]},
            {"id":"BGS-TRACE-005","title":"Open problem","state":"open",
             "ledger_status":"open","boundary":"not proved",
             "source":"open.md","evidence":[],"verifiers":[],
             "formalization":["Statement.lean"],"dependencies":[],"external_dependencies":[]},
        ]
        self.old={"schema":"bgs-claims-v1","updated":"2026-12-28",
                  "status_authority":"record/claims.json","claims":claims}
        self.inv={"schema":"bgs-claim-verification-inventory-v1",
                  "source_blob_sha":blob_id(encode(self.old)),
                  "claims":[],"last_reconciled":"2026-12-28"}
        for c in claims:
            r={k:copy.deepcopy(c[k]) for k in ("id","title","state","ledger_status","boundary","evidence","verifiers","formalization")}
            r["receipt_counts"]={k:len(c[k]) for k in ("evidence","verifiers","formalization")}
            r["unevidenced"]=c["state"]=="open"
            r["methods"]=["unevidenced"] if r["unevidenced"] else ["analytic_proof","independent_review"]
            r["spof"]="unformalized_analytic_chain"
            r["spof_detail"]="historical scoped assessment"
            self.inv["claims"].append(r)
        self.new=copy.deepcopy(self.old)
    def run_reconcile(self, reviewed):
        return reconcile(self.inv,encode(self.old),encode(self.new),set(reviewed))
    def test_noop_preserves_bytes_and_classifications(self):
        out,ids=self.run_reconcile([])
        self.assertEqual(out,self.inv)
        self.assertEqual(ids,[])
    def test_append_receipt_and_lean_tag_does_not_promote_risk(self):
        c=self.new["claims"][0]
        c["evidence"].append("new-review.md")
        c["formalization"].append("FiniteLemma.lean")
        c["boundary"]="finite with revised constants"
        out,ids=self.run_reconcile([c["id"]])
        self.assertEqual(ids,[c["id"]])
        d=out["claims"][0]
        self.assertEqual(d["receipt_counts"],{"evidence":2,"verifiers":0,"formalization":1})
        self.assertIn("lean_formalization",d["methods"])
        self.assertEqual(d["spof"],self.inv["claims"][0]["spof"])
        self.assertEqual(d["spof_detail"],self.inv["claims"][0]["spof_detail"])
        self.assertEqual(out["source_blob_sha"],blob_id(encode(self.new)))
        self.assertEqual(self.inv["claims"][0]["formalization"],[])
    def test_open_statement_never_becomes_a_lean_proof_tag(self):
        c=self.new["claims"][1]
        c["formalization"].append("FurtherStatement.lean")
        out,_=self.run_reconcile([c["id"]])
        self.assertEqual(out["claims"][1]["methods"],["unevidenced"])
        self.assertTrue(out["claims"][1]["unevidenced"])
    def test_full_claim_drift_even_dependencies_needs_exact_review_ids(self):
        c=self.new["claims"][0]
        c["dependencies"].append("BGS-TRACE-005")
        with self.assertRaisesRegex(ValueError,"missing"):
            self.run_reconcile([])
        with self.assertRaisesRegex(ValueError,"extra"):
            self.run_reconcile([c["id"],"BGS-TRACE-005"])
        out,ids=self.run_reconcile([c["id"]])
        self.assertEqual(ids,[c["id"]])
        self.assertEqual(out["claims"][0]["methods"],self.inv["claims"][0]["methods"])
    def test_state_change_rejected_even_with_review_id(self):
        self.new["claims"][1]["state"]="proved"
        with self.assertRaisesRegex(ValueError,"state change"):
            self.run_reconcile(["BGS-TRACE-005"])
    def test_removed_receipt_rejected(self):
        self.new["claims"][0]["evidence"].clear()
        with self.assertRaisesRegex(ValueError,"removed or duplicate"):
            self.run_reconcile(["BGS-TRACE-001"])
    def test_duplicate_receipt_rejected(self):
        self.new["claims"][0]["evidence"].append("note.md")
        with self.assertRaisesRegex(ValueError,"removed or duplicate"):
            self.run_reconcile(["BGS-TRACE-001"])
    def test_new_id_rejected(self):
        c=copy.deepcopy(self.new["claims"][0]);c["id"]="BGS-TRACE-006"
        self.new["claims"].append(c)
        with self.assertRaisesRegex(ValueError,"ID set changed"):
            self.run_reconcile(["BGS-TRACE-006"])
    def test_duplicate_id_rejected(self):
        self.new["claims"].append(copy.deepcopy(self.new["claims"][0]))
        with self.assertRaisesRegex(ValueError,"duplicate"):
            self.run_reconcile(["BGS-TRACE-001"])
    def test_transient_wrong_anchor_and_stale_inventory_rejected(self):
        self.inv["source_blob_sha"]="0"*40
        with self.assertRaisesRegex(ValueError,"anchor"):
            self.run_reconcile([])
        self.inv["source_blob_sha"]=blob_id(encode(self.old))
        self.inv["claims"][0]["boundary"]="silently relaxed"
        with self.assertRaisesRegex(ValueError,"metadata drift"):
            self.run_reconcile([])
    def test_registry_policy_change_rejected(self):
        self.new["status_authority"]="other"
        with self.assertRaisesRegex(ValueError,"policy changed"):
            self.run_reconcile([])
    def test_cli_recovers_exact_old_git_blob_and_reconciles(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            (root/"record").mkdir()
            subprocess.run(["git","init","-q",td],check=True)
            blob=subprocess.check_output(["git","-C",td,"hash-object","-w","--stdin"],
                                         input=encode(self.old)).decode().strip()
            self.assertEqual(blob,self.inv["source_blob_sha"])
            ip=root/"record/claim_verification_inventory.json"
            ip.write_bytes(encode(self.inv))
            ip.chmod(0o644)
            self.new["claims"][0]["boundary"]="new finite bound"
            (root/"record/claims.json").write_bytes(encode(self.new))
            command=[sys.executable,"-m","computations.maintenance.reconcile_claim_inventory","--root",td]
            q=subprocess.run(command,capture_output=True,text=True)
            self.assertNotEqual(q.returncode,0)
            self.assertEqual(ip.read_bytes(),encode(self.inv))
            q=subprocess.run(command+["--reviewed-id","BGS-TRACE-001"],capture_output=True,text=True)
            self.assertEqual(q.returncode,0,q.stdout+q.stderr)
            expected,_=self.run_reconcile(["BGS-TRACE-001"])
            self.assertEqual(json.loads(ip.read_text()),expected)
            self.assertEqual(ip.stat().st_mode & 0o777,0o644)
            q=subprocess.run(command+["--check"],capture_output=True,text=True)
            self.assertEqual(q.returncode,0,q.stdout+q.stderr)
            # A second reviewed edit, without staging or committing, must
            # recover the newly saved blob and retain the prior row.
            self.new["claims"][0]["boundary"]="second finite bound"
            (root/"record/claims.json").write_bytes(encode(self.new))
            q=subprocess.run(command+["--reviewed-id","BGS-TRACE-001"],capture_output=True,text=True)
            self.assertEqual(q.returncode,0,q.stdout+q.stderr)
            self.assertEqual(json.loads(ip.read_text())["claims"][0]["boundary"],"second finite bound")
            q=subprocess.run(command+["--check"],capture_output=True,text=True)
            self.assertEqual(q.returncode,0,q.stdout+q.stderr)
    def test_no_evidence_flag_promotion(self):
        self.inv["claims"][1]["methods"]=["lean_formalization"]
        with self.assertRaisesRegex(ValueError,"proof tags"):
            self.run_reconcile([])


if __name__ == "__main__":
    unittest.main()
