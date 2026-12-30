"""Exact recovered source binding, corrected finite kernel, and signed Ward frontier coverage."""
import hashlib,json,tempfile,unittest,sys,difflib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/grothendieck_reviewed_legacy_2449_2461_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class RecoveredWard(unittest.TestCase):
 def test_registered_source_and_execution_binding(self):
  manifest=json.loads((E/'MANIFEST.json').read_text());assets=manifest['assets'];r={r['id']:r for r in json.loads((ROOT/'record/claims.json').read_text())['claims']}
  self.assertEqual(set(assets),{f'BGS-TRACE-{k}' for k in range(2449,2462)})
  self.assertEqual(sha(ROOT/audit.GROTH_LEGACY_TEX),manifest['chapter_sha256']);self.assertEqual(sha(E/'canonical_render.json'),manifest['canonical_render_sha256']);self.assertEqual(sha(E/'finite_replay.json'),manifest['finite_replay_sha256'])
  out=json.loads((E/'finite_replay.json').read_text())['runs'];self.assertEqual(len(out),106);self.assertTrue(all(x['pass_expected'] for x in out))
  imports=(ROOT/'formalization/Bgs.lean').read_text().splitlines();explicit=set()
  for cid,bind in assets.items():
   row=r[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.GROTH_LEGACY_TEX])
   for rel,d in bind.items():self.assertEqual(sha(ROOT/rel),d)
   for p in row['proof_dependencies']+[row['source']]+row['verifiers']+row['formalization']:self.assertIn(p,bind)
   for p in row['verifiers']:
    self.assertTrue(is_root_python_check(ROOT/p));tests=[j for j in out if j['path']==p];modes={j['mode'] for j in tests}
    if cid in explicit:
     good=[j for j in tests if j['mode']=='positive' or j['mode'].startswith('explicit-')];self.assertEqual({j['mode'] for j in good},{'positive','explicit-O','explicit-OO','explicit-env1','explicit-env2'});self.assertEqual(len({j['stdout'] for j in good}),1)
     bad=[j for j in tests if j['mode'].startswith('adverse-')];self.assertEqual(len(bad),6);self.assertEqual({j['mode'].removeprefix('adverse-') for j in bad if not j['mode'].startswith('adverse-O-')},{j['mode'].removeprefix('adverse-O-') for j in bad if j['mode'].startswith('adverse-O-')})
     for j in tests:self.assertEqual(j['sha256'],bind[p]);self.assertEqual(j['exit']!=0,j in bad)
    else:
     self.assertEqual(modes,{'positive','-O','-OO','env1','env2','import-optimized','mutant'})
     for j in tests:self.assertEqual(j['sha256'],bind[p]);self.assertEqual(j['exit']!=0,j['mode']!='positive')
   for p in row['formalization']:
    self.assertEqual(imports.count('import Bgs.'+Path(p).stem),1);tests=[j for j in out if j['path']==p];self.assertEqual(len(tests),1);self.assertEqual(tests[0]['mode'],'lean');self.assertTrue(tests[0]['exit']==0 and 'sorryAx' not in tests[0]['stdout'] and tests[0]['sha256']==bind[p])
  self.assertEqual(sum(j['stdout'].count('depends on axioms:')+j['stdout'].count('does not depend on any axioms') for j in out if j['mode'] in ('lean','lean-evidence')),92)
 def test_guard_norm_prior_lean_replay_and_new_external_contracts(self):
  m=json.loads((E/'MANIFEST.json').read_text());g=m['guard_normalizations'];self.assertEqual(len(g),1)
  for p,x in g.items():
   old=(ROOT/x['original_path']).read_bytes();new=(ROOT/p).read_bytes();self.assertEqual(sha(ROOT/x['original_path']),x['original_sha256']);self.assertEqual(sha(ROOT/p),x['maintained_sha256']);self.assertEqual(old.count(x['old'].encode()),1);self.assertEqual(old.replace(x['old'].encode(),x['canonical'].encode()),new);self.assertEqual(new.replace(x['canonical'].encode(),x['old'].encode()),old)
  r=json.loads((E/'canonical_render.json').read_text());self.assertEqual(len(r['sources']),13);self.assertEqual({x['id']:x['raw_html_literal_count'] for x in r['sources'] if x['raw_html_literal_count']},{'2452':1})
  for s in r['sources']:
   b=(ROOT/s['path']).read_bytes();self.assertEqual(hashlib.sha256(b).hexdigest(),s['source_sha256']);old=b
   if 'normalization' in s:
    n=s['normalization'];ls=b.split(b'\n')
    for ch in n['changes']:ls[ch['line']-1]+=ch['suffix'].encode('ascii')
    old=b'\n'.join(ls);self.assertEqual(hashlib.sha256(old).hexdigest(),n['checkpoint_sha256'])
  rows={r['id']:r for r in json.loads((ROOT/'record/claims.json').read_text())['claims']};p=rows['BGS-TRACE-2461'];self.assertEqual(p['formalization'],['formalization/Bgs/AllDimensionsChirpArith.lean','formalization/Bgs/NativePoissonAnovaInfluenceFinite.lean']);self.assertTrue({'BGS-TRACE-2447','BGS-TRACE-2448','BGS-TRACE-1447'}<=set(p['dependencies']))
  a=(ROOT/p['formalization'][0]).read_bytes();b=(E/'packets/all-odd-scope-manifest/all-odd-chirp-arithmetic-replay.lean').read_bytes();self.assertTrue(b.startswith(a));self.assertEqual(b[len(a):].count(b'#print axioms'),4)
  out=json.loads((E/'finite_replay.json').read_text())['runs'];le=[x for x in out if x['mode']=='lean-evidence'];self.assertEqual(len(le),1);self.assertEqual(le[0]['stdout'].count('depends on axioms:'),4 if le[0]['stdout'].count('does not depend on any axioms')==0 else 0);self.assertEqual(le[0]['sha256'],hashlib.sha256(b).hexdigest())
  old=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_native_anova_2447_2448.json').read_text());new=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_reviewed_legacy_2449_2461.json').read_text());projection=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(list(map(projection,old['records'])),list(map(projection,new['records'][:182])));self.assertEqual(len(new['records']),186)
 def test_no_missing_or_duplicate_last_anchor(self):
  prev,last=audit.GROTH_ANOVA_TEX,audit.GROTH_LEGACY_TEX
  with tempfile.TemporaryDirectory() as d:
   rr=Path(d);a=rr/prev;b=rr/last;a.parent.mkdir(parents=True);a.write_text('BGS-TRACE-2448\n');b.write_text(' '.join(f'BGS-TRACE-{k}' for k in range(2449,2462))+'\n');al=r'\input{'+prev.removeprefix('manuscript/')+'}';bl=r'\input{'+last.removeprefix('manuscript/')+'}';master=rr/'manuscript/BGS_unified.tex';master.write_text(al+'\n'+bl+'\n');self.assertEqual(audit.winding_w6_anchors(rr,prev,last),set(range(2449,2462)))
   for source in (al+'\n%'+bl,bl+'\n'+al,al+'\n'+bl+'\n'+bl):
    master.write_text(source)
    with self.assertRaises(SystemExit):audit.winding_w6_anchors(rr,prev,last)
if __name__=='__main__':unittest.main()
