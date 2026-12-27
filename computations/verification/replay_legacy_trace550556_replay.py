if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from itertools import product
from collections import defaultdict
from math import factorial,gcd
import random
import sympy as sp
if not __debug__: raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
# independent exact bad patterns and linear elimination
bad=[]
for k0,k1 in product(range(7),repeat=2):
 for d in (-3,3):
  w=[k0,k1]
  for j in range(1,6):w.append((6*w[j]-w[j-1]+(d if j==3 else 0))%7)
  assert w[0]==w[-1];bad.append(tuple(w))
assert len(set(bad))==98
v=sp.symbols('t0:7');h=[None]+[v[j-1]-6*v[j]+v[j+1] for j in range(1,6)]
assert sp.expand(35*h[3]-(v[0]+v[6]-198*v[3]-h[1]-6*h[2]-6*h[4]-h[5]))==0
assert 200*Q(51,100)+49*Q(5600,10**80)<105
# disjoint-window greedy guarantee including cyclic wrap for 7 distinct vertices
r=random.Random(550556); windows=0
for M in range(7,100):
 for _ in range(60):
  st={i for i in range(M) if r.randrange(3)==0};orig=len(st); chosen=[]
  while st:
   i=min(st);A={(i+j)%M for j in range(7)};chosen.append(A)
   st={p for p in st if A.isdisjoint({(p+j)%M for j in range(7)})}
  assert 13*len(chosen)>=orig
  assert all(a.isdisjoint(b) for i,a in enumerate(chosen) for b in chosen[:i]);windows+=1
# exact independent polynomial coefficient DP (forward Laurent index convolution)
seed={0:4,1:-2,-1:-2,7:2,-7:2,6:-1,-6:-1,8:-1,-8:-1};rows=[]
for m in range(-5,6):
 if m==0:rows.append({-2:1});continue
 s=1 if m>0 else -1;n=4*abs(m); grade={}
 # matrix of backwards composition applied as bivariate coefficient table; each initial k is checked by forward iteration
 for k in range(3*m-2-8*n,3*m-2+8*n+1):
  dp={k:1}
  for j in range(n):
   nxt=defaultdict(int);z=-4+s*j
   for u,val in dp.items():
    for p,a in seed.items():nxt[u+p]+=val*a*(s*u-p*z)
   dp={x:y for x,y in nxt.items() if y}
  if dp.get(3*m-2):grade[k]=dp[3*m-2]
 rr=abs(m);ext=(35*rr-2 if m>0 else -35*rr-2);assert grade[ext]==(35*rr-34 if m>0 else 35*rr+34)**n
 rows.append(grade)
A=rows[4].copy(); B=rows[6].copy();A.pop(-2,None);B.pop(-2,None);a=sum(x*x for x in A.values());b=sum(x*x for x in B.values());c=sum(x*B.get(k,0) for k,x in A.items());assert (a,b,c)==(19626855216817316964,165016804,-57716413608)
# exact cyclic block determinants and periodic winding identities
L=sp.Matrix([[3,-4],[-2,3]]); dims=0
for k in range(1,9):
 for _ in range(12):
  BB=[sp.Matrix([[r.randrange(-3,4),r.randrange(-3,4)],[r.randrange(-3,4),r.randrange(-3,4)]]) for j in range(k)]
  J=sp.zeros(2*k);P=sp.eye(2)
  for j,B in enumerate(BB):
   i=(j+1)%k;J[2*j:2*j+2,2*j:2*j+2]-=B;J[2*j:2*j+2,2*i:2*i+2]+=sp.eye(2);P=B*P
  assert J.det()==(sp.eye(2)-P).det();dims+=1
for m in range(1,17):
 for d in range(1,m+1):
  if m%d==0:
   A=sum((L**i for i in range(0,m,d)),sp.zeros(2));assert A*(L**d-sp.eye(2))==L**m-sp.eye(2)
# cusp and graded remainder margins outward rational
for rr,tol in enumerate([Q(1,10**62),Q(1,10**48),Q(1,10**34),Q(1,10**20),Q(4,10**7)],1):
 t=Q(1,10**80);d=9*t*3000**(4*rr-3);assert 3*t*3000**(4*rr+1)+4*10**6*d+6*10**6*t**4<tol
assert Q(4*10**5,10**20)+Q(4*10**14,10**80)<Q(5,10**15)
print('PASS 98 forbidden labels, cyclic windows',windows,'offset rows',len(rows),'cyclic determinants',dims,'periodic winding maps and exact margins')
