#!/usr/bin/env python3
"""Independent source, graph, history and strict-formula structural checks on an exact commit."""
from pathlib import Path
import argparse,hashlib,json,subprocess
if not __debug__: raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--inputs',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--commit',required=True);p.add_argument('--tree',required=True);a=p.parse_args();R=a.repo.resolve();O=a.inputs.resolve();config=json.loads((O/'packet-config.json').read_text());cid=str(config['last']);label=config['label'];first=config['first'];B=config['base'];C=a.commit;T=a.tree;N=config['prior_count'];ev='evidence/research/'+config['evidence_dir']+'/'
H=lambda b:hashlib.sha256(b).hexdigest();g=lambda *x:subprocess.check_output(['git','-C',str(R),*x]);old=lambda p:g('show',B+':'+p);cur=lambda p:g('show',C+':'+p)
assert g('rev-parse','HEAD').decode().strip()==C and g('rev-parse','HEAD^{tree}').decode().strip()==T and not g('status','--porcelain')
f=O/('frozen-'+label+'.json');m=json.loads(f.read_text());assert m['base_commit']==B and (R/ev/f.name).read_bytes()==f.read_bytes()
p0=json.loads(old('record/claims.json'));p1=json.loads(cur('record/claims.json'));assert p0['claims']==p1['claims'][:N] and len(p1['claims'])==N+config['last']-first+1 and [r['id'] for r in p1['claims'][N:]]==[f'BGS-TRACE-{k}' for k in range(first,config['last']+1)] and all(r['state']=='proved' for r in p1['claims'][N:])
assert all(r['state']=='open' for r in p1['claims'] if r['id'] in ('BGS-TRACE-005','BGS-BGS-001'))
assert old('literature/external_dependencies.json')==cur('literature/external_dependencies.json') and old(m['old_cache'])==cur(m['old_cache'])
cb=json.loads(old(m['old_cache']));ca=json.loads(cur('evidence/source_metadata/registry_metadata_20261227_trace'+cid+'.json'));plan=json.loads((O/'integration-plan.json').read_text())
ix={r['id']:r for r in cb['records']};iy={r['id']:r for r in ca['records']};assert ix.keys()==iy.keys() and len(ix)==128
impact={}
for k,b in ix.items():
 z=iy[k];assert b.keys()==z.keys() and all(v==z[n] for n,v in b.items() if n!='transitive_claim_dependencies')
 x=set(b['transitive_claim_dependencies']);y=set(z['transitive_claim_dependencies']);assert x<=y
 if x!=y:impact[k]={'direct':[],'transitive':sorted(y-x)}
assert impact==plan['external_impact']
allraw={n:ev+n for q in m['claims'] for n in q['evidence']};allraw.update({src:ev+dst for src,dst in m['archival_evidence'].items()})
docs=[]
for q in m['claims']:
 docs.append((q['proof'],q['proof'],q['id']));docs.extend((x['file'],x['dest'],q['id']+'-companion-'+Path(x['dest']).stem) for x in q['companions'])
 for z in q['verifiers']:
  dest='computations/verification/'+z['dest'];assert cur(dest)==(O/'canonical'/z['dest']).read_bytes()
  allraw[z['file']]=dest
 for n in q['lean']:
  dest='formalization/Bgs/'+n+'.lean';assert H(cur(dest))==m['sha256'][n+'.lean'];allraw[n+'.lean']=dest
 for n in q['evidence']:assert H(cur(ev+n))==m['sha256'][n]
for n,dest,key in docs:
 path='mathematics/fixed-map/'+dest;ls=cur(path).decode().splitlines(keepends=True);assert 'BGS-TRACE-'+key.split('-companion-')[0] in ls[2] and ('**Registry:**' in ls[2] or '**Companion to' in ls[2]);target=(O/'inputs'/n).read_text().rstrip()+'\n';target=target.replace('). \n',').\n') if n=='clustered_carry_full_prefix_corollary.md' else target;assert (ls[0]+''.join(ls[3:])).rstrip()+'\n'==target
 allraw[n]=path
assert set(allraw)==set(m['sha256'])
allold=set(g('ls-tree','-r','--name-only',B,'mathematics/fixed-map').decode().splitlines());changed=set(g('diff','--name-only',B,C).decode().splitlines())
assert not allold & changed and not g('diff','--check',B,C).strip()
allowed={'README.md','README.ru.md','RESULTS.md','STATUS.md','docs/corpus_atlas.md','manuscript/appendix_a_claim_index.tex','manuscript/appendix_c_scope_concordance.tex','manuscript/registry_snapshot.tex','record/claim_registry.md','record/manuscript_coverage.json','record/scientific_dependencies.json','record/scientific_dependency_graph.md','mathematics/results.md'}
extra={n for n in changed if n.startswith(ev+'integration-verification/')}
assert changed<=set(plan['destinations'])|allowed|extra
for n,d in plan['destinations'].items():
 if n not in allowed:assert H(cur(n))==d,n
tex='manuscript/unified_sections/fixed_map_frontier.tex';assert cur(tex).startswith(old(tex));app=cur(tex)[len(old(tex)):].decode();pos=-1
for n,dest,key in docs:
 ss=(O/'preflight'/(key+'.tex')).read_text();i=app.find(ss,pos+1);assert i>pos;pos=i
assert plan['formula_count']==config['formula_count']
pr={'status':'PASS','checked_commit':C,'checked_tree':T,'base':B,'old_claims_unchanged':N,'new_scoped_claims':config['last']-first+1,'old_proof_bytes_preserved':len(allold),'external_registry_entities_unchanged':128,'transitive_attachments_changed':len(impact),'direct_external_additions':0,'scientific_raw_files':len(allraw),'explicit_formula_bodies':plan['formula_count'],'changed_files':len(changed),'receipt_only_files':len(extra)}
a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(pr,indent=2)+'\n');print(json.dumps(pr,indent=2))
