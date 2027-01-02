"""Recovered-source provenance, exact scoped admission and bounded kernel regression tests."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[3]
E=ROOT/'evidence/research/dirac_20270101_reserved_eight'
FE='manuscript/unified_sections/dirac_20270101_reserved_eight.tex'
def get(p):return json.loads(Path(p).read_text())
def hexdig(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
AD='evidence/research/dirac_20270101_reserved_eight/admission_20270101/ADMISSION.json'
AD_SHA='e4d12c87f1b04ddb2188eefe51723d8c3388e51276128a8bdfce4c46788e3365'
def audit(root,manifest,admission=None,claims=None):
    if claims is None:claims={x['id']:x for x in get(root/'record/claims.json')['claims']}
    if admission is None:admission=get(root/AD)
    if hexdig(root/AD)!=AD_SHA or hashlib.sha256((json.dumps(admission,ensure_ascii=False,indent=2)+'\n').encode()).hexdigest()!=AD_SHA:
        raise ValueError('exact admission receipt differs')
    reviewed=admission['reviewed_claims']
    if set(reviewed)!={f'BGS-TRACE-{n}' for n in range(2728,2736)}:raise ValueError('incomplete admission')
    if any(hexdig(root/p)!=d for p,d in admission['exact_files'].items()):raise ValueError('admission exact source or review differs')
    for cid,item in reviewed.items():
        if claims[cid]['state']!='proved' or any(claims[cid].get(k)!=v for k,v in item.items()):raise ValueError('partial or altered scoped admission')
    chapter=(root/FE).read_text()
    inserted=[]
    for n,item in manifest['claims'].items():
        cid='BGS-TRACE-'+n
        src=root/item['proof']; row=claims[cid]
        if hexdig(src)!=item['sha256']:raise ValueError('recovered original differs')
        raw=src.read_bytes()
        if hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()!=item['blob']:raise ValueError('original blob differs')
        if any(hexdig(root/p)!=d for p,d in item['peer_sha256'].items()):raise ValueError('historical peer bytes differ')
        if row['state']!='proved' or cid not in chapter or item['sha256'] not in chapter:raise ValueError('scope or manuscript changed')
        if not all((root/p).is_file() for p in row['proof_dependencies']+row['verifiers']+row['formalization']):raise ValueError('incomplete coverage')
        if not all(claims[t]['state']=='open' for t in ('BGS-TRACE-005','BGS-BGS-001')):raise ValueError('global target changed')
        inserted.append(cid)
    if len(inserted)!=8:raise ValueError('incomplete packet')
    for dep in ('BGS-TRACE-1490','BGS-TRACE-1495','BGS-TRACE-1589'):
        if dep not in claims['BGS-TRACE-2728']['dependencies']:raise ValueError('required jet or Gram edge absent')
    if 'mathematics/fixed-map/native_unmarked_hard_box_physical_gibbs_endpoints.md' not in claims['BGS-TRACE-2728']['proof_dependencies']:raise ValueError('literal jet file absent')
class RecoveredEightTests(unittest.TestCase):
    def test_exact_hashes_and_open_boundary(self):
        audit(ROOT,get(E/'MANIFEST.json'))
    def test_adverse_primary_digest_and_lost_row(self):
        m=get(E/'MANIFEST.json');m['claims']['2728']['sha256']='0'*64
        with self.assertRaisesRegex(ValueError,'original differs'):audit(ROOT,m)
        m=get(E/'MANIFEST.json');del m['claims']['2731']
        with self.assertRaisesRegex(ValueError,'incomplete packet'):audit(ROOT,m)
    def test_bad_peer_is_not_a_pass(self):
        m=get(E/'MANIFEST.json');peer=m['claims']['2735']['peer_sha256'];peer[next(iter(peer))]='0'*64
        with self.assertRaisesRegex(ValueError,'peer bytes differ'):audit(ROOT,m)
    def test_partial_or_fabricated_admission_fails(self):
        c={x['id']:x for x in get(ROOT/'record/claims.json')['claims']};m=get(E/'MANIFEST.json')
        c['BGS-TRACE-2731']['state']='verification-pending'
        with self.assertRaisesRegex(ValueError,'partial or altered scoped admission'):audit(ROOT,m,claims=c)
        q=get(ROOT/AD);q['reviewed_claims']['BGS-TRACE-2731']['state']='verification-pending'
        with self.assertRaisesRegex(ValueError,'exact admission receipt differs'):audit(ROOT,m,admission=q)
        q=get(ROOT/AD);q['exact_files'][next(iter(q['exact_files']))]='0'*64
        with self.assertRaisesRegex(ValueError,'exact admission receipt differs'):audit(ROOT,m,admission=q)

    def test_literal_source_precedes_new_gates(self):
        r=get(E/'recovery.json')
        self.assertEqual(len(r['artifacts_from_first_six_DAG_groups_unlocated_by_full_sha256']),5)
        self.assertEqual(r['raw_commit'],'e00539e06e4a6695f3aa393b4bd1504006c4a409')
        a=get(E/'fresh_adverse_controls.json')['counters']
        self.assertEqual(a['strict_seam_stencils'],2072)
        self.assertEqual(a['strict_to_nonstrict_caught'],2072)
        self.assertGreater(a['finite_all_short_period_cases'],0)
    def test_editorial_article_contains_actual_equations(self):
        text=(ROOT/FE).read_text()
        self.assertEqual(text.count('Full source SHA-256'),9)
        self.assertEqual(text.count(r'\[ '),8)
        self.assertNotIn('**',text)
        self.assertNotIn(r'\textbackslash{}',text)
        self.assertNotIn(r'\$\$',text)
if __name__=='__main__':unittest.main()
