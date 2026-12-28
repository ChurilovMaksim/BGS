#!/usr/bin/env python3
"""Exact dependency traversal and source hashes at the stated baseline; run inside BGS git checkout."""
import json,hashlib,subprocess,collections
base='3c706f3d6c485b5aee8aca55baf118f49fd578be'
claims=subprocess.check_output(['git','show',base+':record/claims.json'])
assert hashlib.sha256(claims).hexdigest()=='0d27634aa2ab602a12724c62e3c68bf94beea7d08c52bbccf3885b43bd043743'
cs={x['id']:x for x in json.loads(claims)['claims']};rev=collections.defaultdict(set)
for x in cs.values():
 for d in x.get('dependencies',[]):
  if isinstance(d,str):rev[d].add(x['id'])
out={}
for target in ['BGS-TRACE-1801','BGS-TRACE-1802','BGS-TRACE-1803','BGS-TRACE-1787']:
 q=collections.deque([target]);seen={target}
 while q:
  for x in sorted(rev[q.popleft()]):
   if x not in seen:seen.add(x);q.append(x)
 out[target]={'direct':sorted(rev[target]),'transitive':sorted(seen-{target})}
for target in ['BGS-TRACE-1801','BGS-TRACE-1802','BGS-TRACE-1803','BGS-TRACE-1805','BGS-TRACE-1808','BGS-TRACE-1815','BGS-TRACE-1613','BGS-TRACE-1787','BGS-TRACE-1752']:
 x=cs[target];path=x['source'];b=subprocess.check_output(['git','show',base+':'+path]);out.setdefault('sources',{})[target]={'path':path,'sha256':hashlib.sha256(b).hexdigest(),'dependencies':x['dependencies'],'state':x['state']}
path='mathematics/fixed-map/native-harmonic-projective-complex-entry-clt.md';b=subprocess.check_output(['git','show',base+':'+path]);out['sources']['TRACE1805-companion']={'path':path,'sha256':hashlib.sha256(b).hexdigest()}
print(json.dumps(out,indent=2))
