#!/usr/bin/env python3
"""Declared graph ordering for substantive constituent Lean formalization; not proof risk inference."""
if not __debug__: raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import argparse,collections,json,pathlib,subprocess
p=argparse.ArgumentParser();p.add_argument('--repo',type=pathlib.Path,required=True);p.add_argument('--ref',default='b8fea7ced97c3f83a9b62a5436b807dcda9d35fe');a=p.parse_args()
def git(*args):return subprocess.check_output(['git','-C',str(a.repo),*args],text=True)
assert git('rev-parse',a.ref+'^{tree}').strip()=='9ca720d4c5d6769aeb2069f18fb55e1ee833e14d'
C=json.loads(git('show',a.ref+':record/claims.json'))['claims'];D={r['id']:r for r in C};assert len(D)==len(C)
rev=collections.defaultdict(list);counts={}
for r in C:
 counts[r['id']]=len(r['dependencies']);assert len(set(r['dependencies']))==counts[r['id']]
 for k in r['dependencies']:assert k in D;rev[k].append(r['id'])
q=collections.deque(k for k,c in counts.items() if not c);order=[]
while q:
 k=q.popleft();order.append(k)
 for v in rev[k]:
  counts[v]-=1
  if counts[v]==0:q.append(v)
assert len(order)==len(C)
desc={}
for k in reversed(order):
 z=set(rev[k]);z.update(v for h in rev[k] for v in desc[h]);desc[k]=z
rows=[]
for k,r in D.items():
 if r['state']=='proved' and not r['formalization']:
  rows.append({'id':k,'title':r['title'],'source':r['source'],'direct_dependents':len(rev[k]),'proved_transitive_declared_dependents':sum(D[v]['state']=='proved' for v in desc[k]),'total_transitive_declared_dependents':len(desc[k])})
rows.sort(key=lambda r:(-r['proved_transitive_declared_dependents'],-r['direct_dependents'],r['id']))
print(json.dumps({'snapshot_remote_head':'b8fea7ced97c3f83a9b62a5436b807dcda9d35fe','snapshot_tree':'9ca720d4c5d6769aeb2069f18fb55e1ee833e14d','claims':len(C),'proved_with_no_lean_source_link':len(rows),'scope':'Declared topology ranking only; semantic dependency importance requires independent proof scrutiny. Existing link is not evidence of full formalization, and missing link is not evidence of incorrect proof.','ranked':rows},ensure_ascii=False,indent=2))
