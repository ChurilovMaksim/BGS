#!/usr/bin/env python3
"""Read-only independent audit of an explicitly pinned BGS consolidation tree.
Does not invoke resolver, build, write-tree, stage, commit, push or mutate worktree.
Scientific hypotheses/CI remain separate gates.
"""
import argparse,collections,hashlib,json,subprocess
from pathlib import Path
ap=argparse.ArgumentParser()
ap.add_argument('--root',required=True,type=Path)
ap.add_argument('--manifest',required=True,type=Path)
cfg=ap.parse_args(); V=json.loads(cfg.manifest.read_text())
def g(*args):return subprocess.check_output(['git',*args],cwd=cfg.root)
refs={'main':V['main'],'research':V.get('research',V.get('research_head_540')),'base':V.get('base',V.get('common_base')),'final':V.get('resolved_tree',V.get('final_tree'))}
extras=set(V.get('final_followon_added',[]))
def tree(ref):
 return {z.split(b'\t')[1].decode():(z.split(b'\t')[0].decode().split()[0],z.split(b'\t')[0].decode().split()[2])for z in g('ls-tree','-rz',ref).split(b'\0')if z}
T={k:tree(ref)for k,ref in refs.items()}
ix={z.split(b'\t')[1].decode():tuple(z.split(b'\t')[0].decode().split()[:2])for z in g('ls-files','-sz').split(b'\0')if z}
assert ix==T['final'],'index differs from recorded final tree'
assert g('rev-parse','HEAD').decode().strip()==refs['main']
assert not g('diff','--name-only').strip()
assert not g('ls-files','--others','--exclude-standard').strip()
if 'staged_name_status' in V:assert g('diff','--cached','--name-status').decode().splitlines()==V['staged_name_status']
print('TREE exact index, parent heads, clean staged-only status:',{k:len(v)for k,v in T.items()})
for k in ('main','research'):
 assert set(T[k])<=set(T['final'])
 ev=[p for p,v in T[k].items()if p.startswith(('evidence/','archive/evidence/'))and T['final'][p]!=v]
 assert not ev,('evidence mutation',k,ev)
print('NO missing paths or modified parent evidence files')
generated={'README.md','README.ru.md','RESULTS.md','STATUS.md','RESEARCH.md','docs/corpus_atlas.md',
 'formalization/Bgs.lean','formalization/README.md','literature/metadata_audit.json',
 'manuscript/README.md','manuscript/appendix_a_claim_index.tex','manuscript/appendix_c_scope_concordance.tex','manuscript/registry_snapshot.tex',
 'mathematics/results.md','mathematics/open_questions.md','record/claim_verification_inventory.json','record/manuscript_coverage.json',
 'record/scientific_dependency_graph.md','record/scientific_dependencies.json','record/claim_ledger.md','record/claim_registry.md','record/claims.json',
 'record/claim_integration_epochs.json','record/external_epoch_amendments.json','record/mathematics_topics.json',
 'literature/external_dependencies.json','literature/references.bib','manuscript/unified_bibliography.tex',
 'computations/verification/replay_h209_margins.py','manuscript/unified_sections/fixed_map_frontier.tex'}
for k,other in [('main','research'),('research','main')]:
 lost=[p for p,v in T[k].items()if v!=T['base'].get(p)and T[other].get(p)==T['base'].get(p)and T['final'][p]!=v]
 assert set(lost)<=generated,('one-sided source mutation',k,lost)
 print('one-sided parent changes regenerated/merged:',k,lost)
def load(ref,p):return json.loads(g('show',ref+':'+p))
def rows(ref,p,k):
 arr=load(ref,p)[k];out={x['id']:x for x in arr}
 assert len(out)==len(arr),('duplicate id',ref,p)
 return out
for p,key in [('record/claims.json','claims'),('record/claim_verification_inventory.json','claims')]:
 R={k:rows(ref,p,key)for k,ref in refs.items()}
 add=set(R['research'])-set(R['base'])
 assert add.isdisjoint(R['main'])
 assert set(R['final'])==set(R['main'])|add|extras
 assert all(R['final'][i]==v for i,v in R['main'].items())
 assert all(R['final'][i]==R['research'][i]for i in add)
 lost=[i for i,v in R['research'].items()if R['final'].get(i)!=v and R['base'].get(i)!=v]
 assert not lost,('research common base amendment lost',p,lost)
 print('ROW preservation',p,len(R['main']),len(add),len(R['final']))
cs=rows(refs['final'],'record/claims.json','claims')
parent=rows(refs['main'],'record/claims.json','claims')
add=set(cs)-set(parent)
trees=T['final']
for i in add:
 c=cs[i]
 for fld in ('source','evidence','verifiers','formalization','manuscript'):
  vals=c[fld]if isinstance(c[fld],list)else[c[fld]]
  for v in vals:
   if not isinstance(v,str):continue
   p=v.split('#')[0]
   assert p in trees or any(x.startswith(p.rstrip('/')+'/')for x in trees),('missing claim attachment',i,fld,v)
print('all new claim source/evidence/verifier/formalization/manuscript paths exist')
edges={(d,c['id'],'scientific-prerequisite')for c in cs.values()for d in c['dependencies']}
graph=load(refs['final'],'record/scientific_dependencies.json')
assert set(graph['nodes'])==set(cs)
assert edges=={(e['from'],e['to'],e['type'])for e in graph['edges']}
assert len(edges)==len(graph['edges'])
assert set(graph['terminal_open_claims'])=={i for i,c in cs.items()if c['state']=='open'}
assert all(d in cs for d,c,_ in edges)
out=collections.defaultdict(set)
for d,c,_ in edges:out[d].add(c)
print('exact regenerated graph',len(cs),'nodes',len(edges),'edges')
MD={}
for k,ref in refs.items():
 p=load(ref,'literature/metadata_audit.json')
 data=g('show',ref+':'+p['cache']);d=g('show',ref+':'+p['digest']).decode().split()[0]
 assert hashlib.sha256(data).hexdigest()==d
 rec=json.loads(data)['records'];MD[k]={x['id']:x for x in rec};assert len(MD[k])==len(rec)
final=MD['final']; lm=MD['main'];rr=MD['research']
deps=rows(refs['final'],'literature/external_dependencies.json','dependencies')
assert set(deps)==set(lm)|set(rr)==set(final)
fields=('title','authors','identifier','pinned_version','locator','dependency_role','mapping','project_sources','additional_uses')
changes=collections.defaultdict(list)
for i,f in final.items():
 assert all(f['accepted_registry_fields'].get(k)==deps[i].get(k)for k in fields)
 for prior,source in [(lm,'main'),(rr,'research')]:
  if i not in prior:continue
  p=prior[i]
  for k in ('identity_status','application_status','source_observations','field_coverage'):
   assert f.get(k)==p.get(k),(i,k,source)
  if f.get('application_review') != p.get('application_review'):
   changes[(source,'application_review')].append(i)
   assert p.get('application_review') in f.get('application_review'),(i,'review lost')
  af=p['accepted_registry_fields'];bf=f['accepted_registry_fields']
  if af!=bf:
   changes[(source,'accepted_fields')].append((i,[k for k in fields if af.get(k)!=bf.get(k)]))
  for k in ('direct_claim_dependencies','transitive_claim_dependencies'):
   if set(f[k])!=set(p[k]):
    changes[(source,k)].append((i,len(set(f[k])-set(p[k])),len(set(p[k])-set(f[k]))))
  # Any removal merits explicit final manual review; for reviewed current tree none.
  assert set(p['direct_claim_dependencies'])<=set(f['direct_claim_dependencies'])
  assert set(p['transitive_claim_dependencies'])<=set(f['transitive_claim_dependencies'])
 direct={x['id']for x in cs.values()if i in x['external_dependencies']}
 todo=list(direct);seen=set(todo)
 while todo:
  n=todo.pop()
  for v in out[n]-seen:todo.append(v);seen.add(v)
 assert direct==set(f['direct_claim_dependencies'])and seen-direct==set(f['transitive_claim_dependencies'])
print('all source cache digests/closures/status/observations preserved',len(final),'identities')
for k,v in changes.items():print('CACHE DELTA',k,len(v),v if len(v)<10 else v[:5]+[('...',)] +v[-2:])
# Check main historical lineage entries exactly, research additions exact, and
# research-only amended external contract rows handled separately (below).
canon=lambda x:json.dumps(x,ensure_ascii=False,sort_keys=True)
for p,key in [('record/claim_integration_epochs.json','after_wave3'),('record/claim_integration_epochs.json','historical_claim_amendments')]:
 a,b,c,z=[load(refs[k],p)[key]for k in ('main','research','final','base')]
 A=set(map(canon,a));B=set(map(canon,b));C=set(map(canon,c));Z=set(map(canon,z))
 assert A<=C
 assert B-Z<=C,('research lineage amendment lost',p,key)
 print('historical lineage',key,'main retained',len(A),'research common old superseded',len(B-C))
p='record/external_epoch_amendments.json';key='amendments'
a,b,c=[load(refs[k],p)[key]for k in ('main','research','final')]
A={x['id']+'|'+x['field']:x for x in a};B={x['id']+'|'+x['field']:x for x in b};C={x['id']+'|'+x['field']:x for x in c}
assert set(A)|set(B)==set(C)
for i in A:
 if A[i]!=C[i]:
  assert C[i]==B[i],('unreviewed external epoch amendment',i)
  assert all(A[i][k]==C[i][k]for k in ('id','field','historical_contract_sha256','old_value'))
  aa=A[i]['new_value'];bb=C[i]['new_value']
  assert isinstance(aa,list)and isinstance(bb,list)and set(map(canon,aa))<=set(map(canon,bb))
  print('EXACT ADDITIVE external epoch amendment superseding main:',i)
assert all(C[i]==v for i,v in B.items())
print('PASS read-only structural preservation, not full CI, scientific reviewer approval or current manuscript publication.')
