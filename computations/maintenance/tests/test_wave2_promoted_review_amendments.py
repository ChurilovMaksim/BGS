"""Negative tests for the explicit later-audit channel; old proof bytes remain sealed."""
import copy
import json
from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'computations/verification'))
from wave3_integration_audit import check_promoted_reviews


class PromotedReviewAmendmentTests(unittest.TestCase):
    def setUp(self):
        mapping=json.loads((ROOT/'record/wave3_promotion_mapping.json').read_text())
        self.old=json.loads((ROOT/mapping['v1_claims_artifact']).read_text())['claims']
        self.cur={r['id']:r for r in json.loads((ROOT/'record/claims.json').read_text())['claims']}
        self.amend=json.loads((ROOT/'record/wave2_promoted_claim_review_amendments.json').read_text())

    def test_exact_reviewed_contracts_pass(self):
        check_promoted_reviews(ROOT,self.old,self.cur,self.amend)

    def test_unreviewed_theorem_state_scope_and_formalization_rejected(self):
        for field,value in [('state','open'),('boundary','unrestricted BGS'),
                            ('formalization',['invented.lean']),('title','new theorem')]:
            with self.subTest(field=field):
                cur=copy.deepcopy(self.cur);cur['BGS-TRACE-024'][field]=value
                with self.assertRaisesRegex(RuntimeError,'non-path contract change'):
                    check_promoted_reviews(ROOT,self.old,cur,self.amend)

    def test_sealed_hash_and_amendment_field_set_rejected(self):
        a=copy.deepcopy(self.amend);a['amendments'][0]['historical_row_sha256']='0'*64
        with self.assertRaisesRegex(RuntimeError,'provenance differs'):
            check_promoted_reviews(ROOT,self.old,self.cur,a)
        a=copy.deepcopy(self.amend);a['amendments'][0]['fields']['state']='open'
        with self.assertRaisesRegex(RuntimeError,'field set differs'):
            check_promoted_reviews(ROOT,self.old,self.cur,a)
        a=copy.deepcopy(self.amend);a['amendments'].pop()
        with self.assertRaisesRegex(RuntimeError,'ID set differs'):
            check_promoted_reviews(ROOT,self.old,self.cur,a)

    def test_unrelated_review_receipt_rejected(self):
        a=copy.deepcopy(self.amend)
        a['amendments'][0]['review']='record/audits/legacy_batch1_20261227/review_receipt.json'
        with self.assertRaisesRegex(RuntimeError,'missing scoped receipt'):
            check_promoted_reviews(ROOT,self.old,self.cur,a)
