#!/usr/bin/env python3
import json, random
from pathlib import Path
rng=random.Random(123)
checks=0
for N in (3,5,7,9,13):
 for _ in range(5):
  roots=[rng.choice((-1,1)) for _ in range(N)]
  c=[1]
  for v in roots:
   q=[0]*(len(c)+1)
   for j,a in enumerate(c):q[j]+=a;q[j+1]-=v*a
   c=q
  h=[1]
  for p in range(1,2*N+1):h.append(-sum(c[a]*h[p-a] for a in range(1,min(p,N)+1)))
  G={};Z={}
  for p in range(1,2*N+1):
   f=[c[a]*h[p-a] for a in range(min(p,N)+1)]
   assert sum(f)==0
   A=[sum(f[:j+1]) for j in range(len(f)-1)]
   for i,x in enumerate(A):
    for j,y in enumerate(A):G[p,i+j]=G.get((p,i+j),0)+x*y
   for i,x in enumerate(f):
    for j,y in enumerate(f):Z[p,i+j]=Z.get((p,i+j),0)+x*y
  def D(p,l):return G.get((p,l),0)-sum(u*Z.get((p-u,l-u+1),0) for u in range(1,p))
  for m in range(N+1,2*N+1):
   d=m+1-N
   lhs=sum(D(p,p-d) for p in range(1,m))
   rhs=sum(G.get((q,q-d),0) for q in range(1,m))-sum(G.get((m,L),0) for L in range(N,2*N-1))
   assert lhs==rhs,(N,roots,m,lhs,rhs)
   checks+=1
out={'status':'PASS','exact_integer_unitary_line_transport_controls':checks,'scope':'universal exact self-inverse finite identity, not native amplitude'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
