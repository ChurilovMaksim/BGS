#!/usr/bin/env python3
"""Normalize exact approved fragments into an UNFROZEN local integration input.
No repository writes. Parent must separately approve immutable base/manifest.
"""
from pathlib import Path
import hashlib,json,sys
W=Path(__file__).resolve().parent
if not __debug__: raise RuntimeError('Assertions required')
sha=lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
files={1815:'native-scalar-deck-1815-three-proofs-reviewed-final-plan.json',1816:'native-leaf-porosity-1816-reviewed-fragment.json',1817:'logarithmic-packet-filter-1817-frozen-fragment-v2.json',1818:(sys.argv[1] if len(sys.argv)>1 else 'native-sum-graph-cubic-rank-1818-reviewed-fragment.json'),1819:'native-gibbs-conditional-frostman-1819-reviewed-final-plan.json',1820:'native-pressure-rank-1820-reviewed-fragment-v2.json',1821:'gibbs-integral-affine-factor-1821-reviewed-fragment.json'}
comp_scopes={
'native-compatible-angular-twirl-uniform-companion.md':'All-m bounded conjugation-invariant angular-Lipschitz tests: uniform deck vs independent scalar Haar twirl O(L log(2N)/sqrtN) canonical, O(L/sqrtN) even. No radial Haar or pin conclusion.',
'native-compatible-charged-hilbert-schmidt-companion.md':'All-m finite N arbitrary real strength, scalar-charge k nonzero homogeneous marked representation moments, optional scalar/conjugation-invariant bounded G; normalized HS upper C||G||∞p^{2v_p(k)} log²(2N)/N canonical, no logs even, Schatten via interpolation. No balanced/per-fibre full operator norm/pin law.',
'native-gibbs-homoclinic-conditional-net-companion.md':'Uniform lower conditional mass c r^{2(k−1)+2Σ oscψ_i/H} at all fibre centers via exact homoclinic covering net and Gibbs vertical translation comparability. Combined conditional bounds give full support and pointwise dimension squeeze; no exact dimension/AC/quantum-gap claim.'}
plan=dict(base_commit=None,base_tree=None,base_last_claim='BGS-TRACE-1814',base_claim_count=1732,base_external_count=128,old_cache='evidence/source_metadata/registry_metadata_20261227_trace1814.json',freeze_approved=False,note='UNFROZEN review-only proposed TRACE1815–1821 overlay. Exact prior source hashes and independent finite/analytic evidence verified; parent must authorize exact base, manifest, and isolated local application after 1814 gate. No main/remote writes. Pell 1822 and other pending companion claims excluded.',source_fragment_sha256={},claims=[],sha256={},archival_evidence={},direct_application_reviews={'EXT-POPESCU-2023':'Exact new direct use TRACE1815 only (Theorem 3.2 and Corollary 3.2; qualitative Lindemann–Weierstrass): compatible rational endpoints give algebraic spectral frequencies and coefficients after removing any deterministic bare scalar. At generic 5∤m, T^m−I invertible implies bare |Tr|²=1 by adjoint Weyl permutation, so the collected exponential polynomial is not identically zero. Distinct algebraic exponentials remain linearly independent over algebraic numbers at every common nonzero algebraic beta; generic trace never vanishes. No quantitative trace lower bound or pin asymptotic. Independent exact proof receipts accompany this application.'})
for i,f in files.items():
 p=W/f
 if not p.is_file():
  print('PENDING fragment',i,f,file=sys.stderr);continue
 d=json.loads(p.read_text()); plan['source_fragment_sha256'][f]=sha(p)
 assert len(d['claims'])==1 and d['claims'][0]['id']==str(i),(i,f)
 row=d['claims'][0]
 row['companions']=[dict(file=q,dest=q,scope=comp_scopes[q]) if isinstance(q,str) else q for q in row.get('companions',[])]
 scopes=[d.get('scope',d.get('note','')),row.get('gate_scope','')]
 row['gate_scope']=' '.join(x for x in scopes if x.strip())
 hashes=d.get('sha256',d.get('exact_source_sha256'))
 assert hashes is not None
 for n,h in hashes.items():
  assert Path(n).name==n and sha(W/n)==h,n
  assert plan['sha256'].setdefault(n,h)==h
 paths=[row.get('source_file',row['proof']),*[q['file'] for q in row['companions']],*row['evidence'],*[q['file'] for q in row['verifiers']],*[q+'.lean' for q in row['lean']]]
 assert set(paths)<=hashes.keys(),set(paths)-hashes.keys()
 plan['claims'].append(row)
# Later exact-hash audit receipts only, not additional mathematics. Retain all
# prior manifest hashes and source receipts; parent authorizes this proposal.
for cid,f,h in [('1817','audit-native-bilateral-conditional-entropy-nearcubic-monitor-rank-alt.md','d1f12e80385f0c77f5e1f3eb4ecf189b623d865d18e9321a42f2d9f08832b5c3'),('1819','audit-native-gibbs-homoclinic-conditional-net-neumann.md','4d895a05ff24607a99cd3f086d3a92314a4bba8ff5e79d92948428d2adab04d2')]:
 assert sha(W/f)==h
 row=next(x for x in plan['claims'] if x['id']==cid)
 if f not in row['evidence']:row['evidence'].append(f)
 plan['sha256'][f]=h
print(json.dumps(plan,ensure_ascii=False,indent=2))
