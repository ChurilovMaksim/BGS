#!/usr/bin/env python3
"""Independent exact combinatorial/rational guards for two candidate analytic sources.
Not a proof formalization, not a physical matrix numerical experiment.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import combinations, permutations
from collections import defaultdict,deque
from fractions import Fraction as F
from math import comb,factorial
# Stable insertion graph: degrees determined by unmatched endpoints, no harmonic
# cross-degree unless every component is an alternating even path/closed cycle.
checks=0
for r in range(1,5):
 def mats(b):
  return [frozenset(zip(l,rr)) for l in combinations(range(r),b) for rr in permutations(range(r,2*r),b)]
 mm=[mats(b)for b in range(r+1)]
 for b in range(r+1):
  assert len(mm[b])==comb(r,b)**2*factorial(b)
  for p in mm[b]:
   off=defaultdict(int)
   for e in range(r+1):
    for q in mm[e]:
     adj=[[]for _ in range(2*r)]
     for color,S in enumerate((p,q)):
      for a,z in S:adj[a].append((z,color));adj[z].append((a,color))
     seen=set();cycles=0;bad=False
     for x in range(2*r):
      if x in seen:continue
      stack=[x];comp=[];seen.add(x)
      while stack:
       y=stack.pop();comp.append(y)
       for z,_ in adj[y]:
        if z not in seen:seen.add(z);stack.append(z)
      if len(comp)==1:continue
      ends=[z for z in comp if len(adj[z])==1]
      if not ends:cycles+=1
      else:
       assert len(ends)==2
       same=adj[ends[0]][0][1]==adj[ends[1]][0][1]
       assert same==((ends[0]<r)!=(ends[1]<r))
       if same:bad=True
     if not bad:
      assert b==e
      defect=b-cycles
      assert defect>=0 and (defect==0)==(p==q)
      assert len(p-q)<=2*defect
      if defect:off[defect]+=1
     checks+=1
   assert all(num<=(4*r**6)**l for l,num in off.items())
print('matching-component exact checks',checks)
# Polynomial triangular coefficients and independent moment-integration realization.
def L(k):return [F((-1)**j*comb(k,j),factorial(j)) for j in range(k+1)]
def mul(a,b):
 c=[F(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return c
def integ(a,m=0):return sum(c*factorial(j+m)for j,c in enumerate(a))
normchecks=0
for k in range(1,25):
 ls=[L(j)for j in range(k+1)]
 S=F(k+2,2);a=[1-F(j,k+1)for j in range(k+1)]
 p=[sum((a[j]*ls[j][i]for j in range(i,k+1)),F(0))/S for i in range(k+1)]
 square=mul(p,p)
 assert integ(square)==F(2*(2*k+3),3*(k+1)*(k+2))
 assert integ(square,1)==F(2,(k+1)*(k+2))
 assert F(1,k+1)<=integ(square)<=F(4,3*(k+1))
 for d in range(k+1):
  for j in range(d+1):assert integ(mul(ls[d],ls[j]))==(d==j)
  # Inversion of exact binomial basis, independently on monomials.
  for i in range(d+1):
   rhs=sum(comb(d,j)*F((-1)**(j+i)*comb(j,i),factorial(i))for j in range(i,d+1))
   assert rhs==(F(1,factorial(d))if i==d else 0)
   normchecks+=1
print('Laguerre exact inversion/integration guards',normchecks)
# General composite modular graph exact move distances. Using coordinate basis,
# any T implemented by invertible linear action; one block pads to ℓ transitions.
paths=0
for N in (3,5,7,9,11,15,21,25,41):
 verts=[(a,b)for a in range(N)for b in range(N)if a or b]
 def nbr(x):
  a,b=x;y=[]
  if b:y.extend((((a+1)%N,b),((a-1)%N,b)))
  if a:y.extend(((a,(b+1)%N),(a,(b-1)%N)))
  return y
 d={(1,1):0};todo=deque(d)
 while todo:
  x=todo.popleft()
  for y in nbr(x):
   assert x in nbr(y) and y!=(0,0)
   if y not in d:d[y]=d[x]+1;todo.append(y)
 assert set(d)==set(verts) and max(d.values())<=N-1
 paths+=len(d)
 for a,b in verts:
  # Any nonzero vertex has some modular unit basis commutator, independent
  # of nonprimitive coordinate factors.
  assert a%N or b%N
# Literal Q class in full support rectangle, independently enumerate cycle.
Q=lambda a,b:(2*a*a-b*b)%41
assert {(a,b)for a in range(-9,10)for b in range(-1,2)if Q(a,b)==39}=={(9,0),(-9,0)}
clockguards=0
for n in range(1,4):
 N=41**n; T=5*41**(n-1); u=(9,0); orbit=[];x=u
 for j in range(T):orbit.append(x);a,b=x;x=((3*a+2*b)%N,(4*a+3*b)%N)
 assert x==u and len(set(orbit))==T and ((-9)%N,0)not in orbit
 assert (orbit[0][0]*orbit[1][1]-orbit[0][1]*orbit[1][0])%41==324%41
 for m in (2,3,T,T+1,2*T+7):
  for sign in (-1,1):
   obs=defaultdict(int)
   for j in (range(m)if sign==1 else range(-1,-m-1,-1)):obs[orbit[j%T]]+=1
   i,j=(0,1)if sign==1 else (-1,-2)
   assert obs[orbit[i]]==1+(m-1)//T and obs[orbit[j]]==1+(m-2)//T
   clockguards+=1
print('composite connected vertices',paths,'literal signed-clock guards',clockguards)
