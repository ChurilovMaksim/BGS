#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import argparse,json,collections,subprocess,hashlib
from pathlib import Path
PIN='df9452b3320873632622e9da4f537dd44b7082f2'
def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--expected',type=Path);a=p.parse_args()
 def git(*args): return subprocess.check_output(['git','-C',str(a.repo),*args])
 raw=git('show',PIN+':record/claims.json');o=json.loads(raw);rows=o['claims'];c={x['id']:x for x in rows}
 assert len(rows)==len(c)==1611
 rev=collections.defaultdict(set);edges=[];all_nonproved=[]
 for x in rows:
  for y in x.get('dependencies',[]):
   assert y in c,(x['id'],y)
   rev[y].add(x['id'])
   if x['state']=='proved' and c[y]['state']!='proved':all_nonproved.append((x['id'],y,c[y]['state']))
  if x['state']=='proved':
   d=[(y,c[y]['state']) for y in x.get('dependencies',[]) if c[y]['state'] in ('open','conditional','verification-pending')]
   if d:edges.append([x['id'],x['title'],[list(z) for z in d],x['source']])
 assert len(edges)==18 and len(all_nonproved)==20
 assert all(s in ('open','conditional','verification-pending') for _,_,s in all_nonproved)
 if a.expected:assert edges==json.loads(a.expected.read_text())
 def reach(x):
  seen={x};q=[x]
  for y in q:
   for z in sorted(rev[y]):
    if z not in seen:seen.add(z);q.append(z)
  return sorted(seen-{x})
 nodes=sorted({y for _,y,_ in all_nonproved}|{x for x,_,_ in all_nonproved})
 desc={x:reach(x) for x in nodes}
 assert all(x.startswith('BGS-TRACE-') and int(x.rsplit('-',1)[1])<=355 for y in desc.values() for x in y)
 assert max(int(x.rsplit('-',1)[1]) for x in desc['BGS-TRACE-206'])==355
 sourcehash={}
 for x,_,_,source in edges:
  sourcehash[source]=hashlib.sha256(git('show',PIN+':'+source)).hexdigest()
 out=dict(pin=PIN,registry_sha256=hashlib.sha256(raw).hexdigest(),states=dict(collections.Counter(x['state'] for x in rows)),proved_status_edges=edges,individual_edges=all_nonproved,descendants=desc,source_sha256=sourcehash)
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
