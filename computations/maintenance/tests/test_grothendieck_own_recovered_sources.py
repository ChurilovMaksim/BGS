"""Recovered exact previously unregistered proofs, new IDs, and all finite controls."""
import hashlib,json,tempfile,unittest,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/grothendieck_recovered_2398_2406_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class RecoveredGrothendieck(unittest.TestCase):
 def test_registered_source_and_execution_binding(self):
  manifest=json.loads((E/'MANIFEST.json').read_text());assets=manifest['assets'];r={r['id']:r for r in json.loads((ROOT/'record/claims.json').read_text())['claims']}
  self.assertEqual(set(assets),{f'BGS-TRACE-{k}' for k in range(2398,2407)})
  self.assertEqual(sha(ROOT/audit.GROTH_OWN_RECOVERED_TEX),manifest['chapter_sha256'])
  self.assertEqual(sha(E/'canonical_render.json'),manifest['canonical_render_sha256'])
  self.assertEqual(sha(E/'finite_replay.json'),manifest['finite_replay_sha256'])
  out=json.loads((E/'finite_replay.json').read_text())['runs'];self.assertEqual(len(out),70)
  self.assertTrue(all(x['pass_expected'] for x in out))
  imports=(ROOT/'formalization/Bgs.lean').read_text().splitlines()
  for cid,bind in assets.items():
   row=r[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.GROTH_OWN_RECOVERED_TEX])
   for rel,d in bind.items():self.assertEqual(sha(ROOT/rel),d)
   for p in row['proof_dependencies']+[row['source']]+row['verifiers']+row['formalization']:self.assertIn(p,bind)
   for p in row['verifiers']:
    self.assertTrue(is_root_python_check(ROOT/p))
    tests=[j for j in out if j['path']==p]
    self.assertEqual({j['mode'] for j in tests},{'positive','-O','-OO','env1','env2','import-optimized','mutant'})
    for j in tests:self.assertEqual(j['sha256'],bind[p]);self.assertEqual(j['exit']!=0,j['mode']!='positive')
   for p in row['formalization']:
    self.assertEqual(imports.count('import Bgs.'+Path(p).stem),1)
    tests=[j for j in out if j['path']==p]
    self.assertEqual(len(tests),1);self.assertEqual(tests[0]['mode'],'lean')
    self.assertTrue(tests[0]['exit']==0 and 'sorryAx' not in tests[0]['stdout'] and tests[0]['sha256']==bind[p])
  self.assertEqual(sum(j['stdout'].count('depends on axioms:') for j in out if j['mode']=='lean'),56)
 def test_reversible_presentation_and_whitespace(self):
  manifest=json.loads((E/'MANIFEST.json').read_text());r=json.loads((E/'canonical_render.json').read_text());self.assertEqual(len(r['sources']),10)
  for s in r['sources']:
   b=(ROOT/s['path']).read_bytes();self.assertEqual(hashlib.sha256(b).hexdigest(),s['source_sha256'])
   old=b
   if 'normalization' in s:
    n=s['normalization'];ls=b.split(b'\n')
    for ch in n['changes']:ls[ch['line']-1]+=ch['suffix'].encode('ascii')
    old=b'\n'.join(ls);self.assertEqual(hashlib.sha256(old).hexdigest(),n['checkpoint_sha256'])
   if 'presentation_escaping' in s:
    p=s['presentation_escaping'];self.assertEqual(hashlib.sha256(old).hexdigest(),p['source_sha256'])
    text=old.decode();offsets=set(p['inserted_escape_original_unicode_offsets']);self.assertEqual(len(offsets),p['inserted_count'])
    rebuilt=''.join(('\\' if i in offsets else '')+c for i,c in enumerate(text)).encode()
    self.assertEqual(hashlib.sha256(rebuilt).hexdigest(),p['presentation_sha256'])
 def test_no_missing_or_duplicate_last_anchor(self):
  prev,last=audit.GROTH_RECOVERED_HILBERT_TEX,audit.GROTH_OWN_RECOVERED_TEX
  with tempfile.TemporaryDirectory() as d:
   rr=Path(d);a=rr/prev;b=rr/last;a.parent.mkdir(parents=True)
   a.write_text('BGS-TRACE-2397\n');b.write_text(' '.join(f'BGS-TRACE-{k}' for k in range(2398,2407))+'\n')
   al=r'\input{'+prev.removeprefix('manuscript/')+'}';bl=r'\input{'+last.removeprefix('manuscript/')+'}'
   master=rr/'manuscript/BGS_unified.tex';master.write_text(al+'\n'+bl+'\n')
   self.assertEqual(audit.winding_w6_anchors(rr,prev,last),set(range(2398,2407)))
   for source in (al+'\n%'+bl,bl+'\n'+al,al+'\n'+bl+'\n'+bl):
    master.write_text(source)
    with self.assertRaises(SystemExit):audit.winding_w6_anchors(rr,prev,last)
if __name__=='__main__':unittest.main()
