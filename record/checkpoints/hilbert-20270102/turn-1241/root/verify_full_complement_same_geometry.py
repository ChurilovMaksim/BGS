"""Exact period-Moebius and full same-orbit mask, incl proper periodic labels."""
import math,json
import numpy as np
from collections import deque
L=np.array([[3,-4],[-2,3]],dtype=object)
def power(m):
 a=np.eye(2,dtype=object)
 for _ in range(m):a=a@L
 return a
def mob(n):
 p=2;r=0
 while p*p<=n:
  if n%p==0:
   n//=p;r+=1
   if n%p==0:return 0
  p+=1
 if n>1:r+=1
 return (-1)**r
def roots(m):
 B=power(m)-np.eye(2,dtype=object);D=abs(int(B[0,0]*B[1,1]-B[0,1]*B[1,0]))
 ad=np.array([[B[1,1],-B[0,1]],[-B[1,0],B[0,0]]],dtype=object)
 gens=[tuple(int(z)%D for z in ad[:,i]) for i in [0,1]]
 G={(0,0)};q=deque(G)
 while q:
  v=q.popleft()
  for w in gens:
   u=tuple((a+b)%D for a,b in zip(v,w))
   if u not in G:G.add(u);q.append(u)
 return D,sorted(G)
total=0;proper=0;mask=0
for m in range(1,7):
 D,G=roots(m)
 powers=[power(j) for j in range(m+1)]
 def p(v,j):return tuple(int(z)%D for z in powers[j]@v)
 div=[e for e in range(1,m+1) if m%e==0]
 for x in G:
  e0=next(e for e in div if p(x,e)==x)
  period={e:sum(mob(e//a)*int(p(x,a)==x) for a in range(1,e+1) if e%a==0) for e in div}
  if any(period[e]!=int(e==e0) for e in div):raise RuntimeError('period selector mismatch')
  total+=len(div)
  if e0<m:proper+=1
  orb={p(x,j) for j in range(e0)}
  if len(orb)!=e0:raise RuntimeError('orbit graph collision')
  # all same-orbit targets and a deterministic collection of other labels.
  for y in list(orb)+G[:min(7,len(G))]:
   q=sum(period[e]*sum(p(x,j)==y for j in range(e)) for e in div)
   if q!=int(y in orb):raise RuntimeError('full same-geometry mask mismatch')
   mask+=1
print(json.dumps({"period_mobius_checks":total,"proper_roots_explicitly_checked":proper,"full_same_geometry_mask_checks":mask,"status":"PASS"},sort_keys=True,indent=2))
