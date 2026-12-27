#!/usr/bin/env python3
"""Independent exact structural gate for the four-claim local scientific overlay."""
from pathlib import Path
import argparse,hashlib,json,re,subprocess
if not __debug__: raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--inputs',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--commit',required=True);p.add_argument('--tree',required=True);a=p.parse_args()
R=a.repo.resolve();O=a.inputs.resolve();B='d34e4994d99ac915bab655e8a7dc40a26e7b30a8';C=a.commit;T=a.tree;S='796610c0b42c4492b948836f7ac2ca512e8b9981'
H=lambda b:hashlib.sha256(b).hexdigest();g=lambda *x:subprocess.check_output(['git','-C',str(R),*x])
assert g('rev-parse','HEAD').decode().strip()==C and g('rev-parse','HEAD^{tree}').decode().strip()==T and not g('status','--porcelain')
old=lambda p:g('show',B+':'+p);cur=lambda p:g('show',C+':'+p);E='evidence/research/grothendieck_moving_polarization_coherence_20261227/'
m=json.loads((O/'frozen-1849-1852.json').read_text());assert m['base_commit']==B and H(cur(E+'frozen-1849-1852.json'))=='0bb957a16ec247a019800901c911d87a46b04c37f22be10c3ecb74fcea8a26c1'
p0=json.loads(old('record/claims.json'));p1=json.loads(cur('record/claims.json'));assert p0['claims']==p1['claims'][:1766] and len(p1['claims'])==1770 and [r['id'] for r in p1['claims'][-4:]]==['BGS-TRACE-'+n for n in ('1849','1850','1851','1852')]
assert all(r['state']=='open' for r in p1['claims'] if r['id'] in ('BGS-TRACE-005','BGS-BGS-001'))
assert old('literature/external_dependencies.json')==cur('literature/external_dependencies.json') and old(m['old_cache'])==cur(m['old_cache'])
cb=json.loads(old(m['old_cache']));ca=json.loads(cur('evidence/source_metadata/registry_metadata_20261227_trace1852.json'));plan=json.loads((O/'integration-plan.json').read_text())
ix={r['id']:r for r in cb['records']};iy={r['id']:r for r in ca['records']};assert ix.keys()==iy.keys() and len(ix)==128
impact={}
for k,b in ix.items():
 z=iy[k];assert b.keys()==z.keys() and all(v==z[n] for n,v in b.items() if n!='transitive_claim_dependencies')
 x=set(b['transitive_claim_dependencies']);y=set(z['transitive_claim_dependencies']);assert x<=y
 if x!=y:impact[k]={'direct':[],'transitive':sorted(y-x)}
assert impact==plan['external_impact'] and len(impact)==36
allraw={n:E+n for q in m['claims'] for n in q['evidence']};allraw.update({src:E+dst for src,dst in m['archival_evidence'].items()})
for q in m['claims']:
 n=q['proof'];path='mathematics/fixed-map/'+n;raw=(O/'inputs'/n).read_bytes();assert H(raw)==m['sha256'][n]
 s=cur(path).decode();ls=s.splitlines(keepends=True);assert n==Path(path).name and '**Registry:** BGS-TRACE-'+q['id'] in ls[2]
 canonical=(ls[0]+''.join(ls[3:])).rstrip()+'\n';target=raw.decode().rstrip()+'\n'
 if n in plan['canonical_whitespace_only']:target='\n'.join(x.rstrip(' ') for x in target.split('\n'))
 assert canonical==target,(q['id'],'unexpected proof change')
 allraw[n]=path
 for z in q['verifiers']:
  dest='computations/verification/'+z['dest'];assert cur(dest)==(O/'canonical'/z['dest']).read_bytes()
  allraw[z['file']]=dest
 for n in q['lean']:
  dest='formalization/Bgs/'+n+'.lean';assert H(cur(dest))==m['sha256'][n+'.lean'];allraw[n+'.lean']=dest
 for n in q['evidence']:assert H(cur(E+n))==m['sha256'][n]
assert set(allraw)==set(m['sha256']) and len(allraw)==23
allold=set(g('ls-tree','-r','--name-only',B,'mathematics/fixed-map').decode().splitlines());changed=set(g('diff','--name-only',B,C).decode().splitlines())
assert not allold & changed and not g('diff','--check',B,C).strip()
allowed_derived={'README.md','README.ru.md','RESULTS.md','STATUS.md','docs/corpus_atlas.md','manuscript/appendix_a_claim_index.tex','manuscript/appendix_c_scope_concordance.tex','manuscript/registry_snapshot.tex','record/claim_registry.md','record/manuscript_coverage.json','record/scientific_dependencies.json','record/scientific_dependency_graph.md','mathematics/results.md'}
extra={n for n in changed if n.startswith(E+'integration-verification/')}
assert changed<=set(plan['destinations'])|allowed_derived|extra,changed-set(plan['destinations'])-allowed_derived-extra
if C!=S:assert set(g('diff','--name-only',S,C).decode().splitlines())==extra and extra
for n,d in plan['destinations'].items():
 if n not in allowed_derived:assert H(cur(n))==d,n
tex='manuscript/unified_sections/fixed_map_frontier.tex';assert cur(tex).startswith(old(tex));app=cur(tex)[len(old(tex)):].decode();pos=-1
for n in ('1849','1850','1851','1852'):
 ss=(O/'preflight'/(n+'.tex')).read_text();i=app.find(ss,pos+1);assert i>pos;pos=i
assert 'TRACE-1290 already gave the equal-index' in app and 'TRACE-1813 and TRACE-1814' in app and plan['formula_count']==517
pr={'status':'PASS','checked_commit':C,'checked_tree':T,'base':B,'old_claims_unchanged':1766,'new_scoped_claims':4,'old_proof_bytes_preserved':len(allold),'external_registry_entities_unchanged':128,'transitive_attachments_changed':36,'direct_external_additions':0,'scientific_raw_files':len(allraw),'explicit_formula_bodies':517,'changed_files':len(changed),'receipt_only_files':len(extra)}
a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(pr,indent=2)+'\n');print(json.dumps(pr,indent=2))
