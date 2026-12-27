if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import permutations,product
from collections import Counter
from math import prod
# Independent cycle excess distribution against exact unsigned Stirling polynomial.
count=0
for m in range(1,8):
 st=[1]
 for i in range(m+1):
  nxt=[0]*(len(st)+1)
  for j,x in enumerate(st):nxt[j]+=i*x;nxt[j+1]+=x
  st=nxt
 C=tuple((i+1)%m for i in range(m));d=Counter()
 for sig in permutations(range(m)):
  inv=[sig.index(i) for i in range(m)]
  pi=tuple(sig[C[inv[(i-1)%m]]] for i in range(m))
  seen=set();cycles=0
  for j in range(m):
   if j in seen:continue
   cycles+=1
   while j not in seen:seen.add(j);j=pi[j]
  e=m-cycles;n=sum(i!=x for i,x in enumerate(pi))
  assert e%2==0 and n<=2*e and e<=n
  d[e]+=1;count+=1
 assert all(d[e]==2*st[m-e]//(m+1) if e%2==0 else d[e]==0 for e in range(m))
print('exact Hultman permutations',count)
# Search random fractional substochastic matching certificates for Hall rounding.
import random
rng=random.Random(616);count=0
for n in range(2,9):
 for _ in range(250):
  # average independent partial permutations. Their existence proves each positive edge allowed.
  A=[[F(0)]*n for i in range(n)]
  ks=[]
  for j in range(5):
   p=list(range(n));rng.shuffle(p);q=list(range(n));rng.shuffle(q);k=rng.randrange(n+1);ks.append(k)
   for a,b in zip(p[:k],q[:k]):A[a][b]+=F(1,5)
  d=F(n)-sum(map(sum,A));d0=d.numerator//d.denominator
  for mask in range(1,1<<n):
   rows=[i for i in range(n) if mask>>i&1]
   neigh={j for i in rows for j in range(n) if A[i][j]}
   assert len(neigh)+d0>=len(rows);count+=1
print('exact Hall fractional certificates',count)
# independent rational margins in exposed edge and threshold.
assert F(16)*F(4,5)**52*1080**2<200
assert F(4,5)**2*F(28,27)**2<1
assert F(2053,2001)>(F(5,4)+F(4,5))/2
assert F(220)/(4*F(1763,1000))>31
assert F(225)/F(704,100)<32
assert F(4,5)<F(7,8)
print('exact exposed-edge and bottleneck endpoint margins')
# algebraic affine transport identity, sample abstract d+,D,q obey branch (41)
count=0
for dp in (F(201,100),F(202,100),F(21,10)):
 for D in (F(199,100),F(2),F(2005,1000)):
  if D>=dp:continue
  for q in (F(-1,2),F(-1),F(-10)):
   b=dp*(F(1,2)-q);f=q*D+b
   alpha=(1/dp+1/D)/2
   beta=(alpha*dp-1)/(dp-D)
   assert 0<beta<alpha and beta*D<1
   sig=F(1,2)+beta*(f-D/2)
   assert sig==q+alpha*b and sig>F(1,2)
   count+=1
print('exact pressure branch identities',count)
