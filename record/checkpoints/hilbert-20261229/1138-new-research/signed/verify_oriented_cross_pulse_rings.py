"""Full finite experiment: independent exact Weyl first designs, oriented ring, repeated labels and translated occupancy moments."""
if not __debug__: raise RuntimeError('optimized Python unsupported')
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from math import factorial
from random import Random
import json
Z=Counter();rng=Random(31183)
def ck(v,s):
    if not v:raise ArithmeticError(s)
    Z[s]+=1
N=4;angles=(0,0,1,2);E=(1,1j,-1,-1j)
def trace(ang,h,a,b):
 if a:return 0
 return sum(E[(h*t+b*i)%4]for i,t in enumerate(ang))
def direct(ang,fs,skip):
 k=len(fs);norm=N**(2*k+1)
 # Product of channel outputs with unscaled finite calendars; multiplying (1)'s two normalizations cancels to 1/N.
 words=[(0,b)for b in range(N)]if skip else list(product(range(N),repeat=2))
 val=0j
 for ws in product(words,repeat=k):
    acc=1
    for j,f in enumerate(fs):
       a,b=ws[j];d,e=ws[(j+1)%k]
       acc*=sum(w*trace(ang,h,a,b)*trace(ang,h,d,e).conjugate()for h,w in f)
    val+=acc
 return (Q(round(val.real),norm),Q(round(val.imag),norm))
def geom(ang,fs):
 k=len(fs);tot=0j
 for a in product(range(N),repeat=k):
    p=1
    for j,f in enumerate(fs):
       d=ang[a[j]]-ang[a[(j+1)%k]]
       p*=sum(w*E[(h*d)%4]for h,w in f)
    tot+=p
 return (Q(round(tot.real),N**(k+1)),Q(round(tot.imag),N**(k+1)))
for k in range(2,6):
 for i in range(11):
    ang=angles if i<4 else tuple(rng.randrange(4)for _ in range(N))
    fs=[[(rng.randrange(-5,6),rng.randrange(-2,3))for _ in range(3)]for j in range(k)]
    cp=geom(ang,fs)
    ck(direct(ang,fs,not(k==2 or(k==3 and i==0)))==cp,'actual-Haar-first-Weyl-design-exact-directed-full-ring')
    S=rng.randrange(1,11)
    ck(geom(ang,[[(h+S,b)for h,b in f]for f in fs])==cp,'common-positive-clock-translation-exact')
c=geom(angles,[[(0,1)],[(1,1)],[(2,1)]])
ck(c==(0,Q(1,64)) and geom(tuple(-x for x in angles),[[(0,1)],[(1,1)],[(2,1)]])==(0,-Q(1,64)),'strict-chiral-three-point-readout-reflection-reverses-sign')
# Positive intensity guards and arbitrary translated cubes: done directly on physical cyclic bins with nonuniform occupancy.
for L in (5,11,17,29):
 for k in (2,3,4,5):
    ns=[rng.randrange(6)for i in range(L)]
    for _ in range(38):
       off=[rng.randrange(L)for j in range(k)]
       calc=sum(__import__('math').prod(ns[(a+d)%L]for d in off)for a in range(L))
       ck(calc<=sum(v**k for v in ns),'translated-cube-occupancy-control-all-rings')
def pp(k):
 def recur(i,cur):
  if i==k: yield tuple(tuple(x)for x in cur);return
  for x in cur:
   x.append(i);yield from recur(i+1,cur);x.pop()
  cur.append([i]);yield from recur(i+1,cur);cur.pop()
 yield from recur(0,[])
for k in range(2,6):
 for _ in range(20):
    fs=[[rng.randrange(-2,4)for x in range(3)]for j in range(k)]
    labels=(0,0,1,2)
    lhs=sum(__import__('math').prod(fs[j][labels[a[j]]]for j in range(k))for a in product(range(4),repeat=k)if len(set(a))==k)
    rhs=0
    for p in pp(k):
      coef=__import__('math').prod((-1)**(len(b)-1)*factorial(len(b)-1)for b in p)
      rhs+=coef*__import__('math').prod(sum(__import__('math').prod(fs[j][x]for j in b)for x in labels)for b in p)
    ck(lhs==rhs,'all-partition-inverse-recovers-distinct-labels-with-colliding-coordinates')
for n in (16,64,256):
 k=3;N=n**2;K=n
 ck(Q(K,N)*n==1 and Q(K**k,N)==n,'rare-tooth-weak-and-unbounded-third-reading-have-different-costs')
print(json.dumps(dict(sorted(Z.items())),indent=2))
