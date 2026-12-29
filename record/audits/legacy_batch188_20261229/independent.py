"""Finite checks of distinct-label near-charge count and three-mode separation."""
from fractions import Fraction as F
from itertools import product,permutations
from math import comb,ceil
from collections import Counter
import random
def need(b):
 if not b:raise ValueError('finite control failed')
cnt=Counter();rng=random.Random(20512052)
# Exact circle with discrete modulus Q; enumerate collision count and fixed singleton arc.
for N in range(4,12):
 for Q in [17,37]:
  for _ in range(32):
   x=[rng.randrange(Q) for i in range(N)]
   for width in [1,2,4]:
    M=max(sum(1 for a in x if (a-j)%Q<=2*width) for j in range(Q))
    close=[]
    for tup in product(range(N),repeat=4):
     a,b,c,d=tup;s=(x[a]+x[b]-x[c]-x[d])%Q
     if min(s,Q-s)<=width:close.append(tup)
    repeated=sum(len(set(t))<4 for t in close)
    need(repeated<=comb(4,2)*M*N**2)
    all_distinct=sum(len(set(t))==4 for t in close)
    need(repeated+all_distinct==len(close))
    cnt['collision']+=1
# Exact Fourier coefficient of r(q)=(1-cos(7q))(1+cos(q)).
def conv(a,b):
 out=Counter()
 for i,u in a.items():
  for j,v in b.items():out[i+j]+=u*v
 return out
r=conv({0:F(1),7:F(-1,2),-7:F(-1,2)},{0:F(1),1:F(1,2),-1:F(1,2)})
need(dict(r)=={0:F(1),1:F(1,2),-1:F(1,2),7:-F(1,2),-7:-F(1,2),6:-F(1,4),8:-F(1,4),-6:-F(1,4),-8:-F(1,4)})
# Complex rationals represented by pair.
def mult(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return (a[0],-a[1])
def norma(a):return a[0]**2+a[1]**2
def div(a,b):v=mult(a,conj(b));q=norma(b);return tuple(x/q for x in v)
gb=(F(-3,1000),F(-4,1000));gc=(F(1,20),F(-1,200));gd=tuple(-v/2 for v in gb)
sb,sc,sd=[div(conj(g),g) for g in [gb,gc,gd]]
need(sb==sd==(-F(7,25),-F(24,25)));need(sc==(F(99,101),F(20,101)))
mismatch=tuple(x-y for x,y in zip(mult(sb,sc),sd))
need(norma(mismatch)>F(1,100))
cnt['phase']+=4
# Exact integer bracket support and equal scalar in twin negative shore.
def det(a,b):return a[0]*b[1]-a[1]*b[0]
for a,b in product(product(range(-5,6),repeat=2),repeat=2):
 need(det(a,b)==det(tuple(-x for x in a),tuple(-x for x in b)))
 cnt['bracket']+=1
# One shore independent integer lattice generation by nonparallel addition.
known={(1,0),(-1,0),(0,1),(0,-1)}
for _ in range(16):
 extra={tuple(x+y for x,y in zip(a,b)) for a,b in product(known,repeat=2) if det(a,b) and max(abs(a[i]+b[i]) for i in (0,1))<=6}
 if extra<=known:break
 known|=extra
need(known=={a for a in product(range(-6,7),repeat=2) if a!=(0,0)})
cnt['lattice']+=len(known)
# If a balanced block has nonzero signed charge, its modular pushforward is Haar
# continuous torus; in finite cyclic groups exact size N/gcd and multiplicity.
for N in range(2,80):
 for charge in range(-8,9):
  if charge==0:continue
  from math import gcd
  hist=Counter(charge*x%N for x in range(N))
  need(len(hist)==N//gcd(charge,N) and set(hist.values())=={gcd(charge,N)})
  cnt['charge']+=1
print('PASS independent finite controls',dict(cnt),'total',sum(cnt.values()))
