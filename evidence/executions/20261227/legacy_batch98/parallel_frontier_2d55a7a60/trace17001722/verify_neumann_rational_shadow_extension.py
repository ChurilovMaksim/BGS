#!/usr/bin/env python3
"""Independent exact finite kernels for rational real-center and two-union extensions.
No asymptotic norm estimate or spectral-limit verification is asserted."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product,combinations
from random import Random
from math import gcd
from collections import Counter
L=((3,-4),(-2,3)); A=((3,2),(4,3)); S=((3,4),(2,3))
def mv(A,x):return tuple(sum(u*v for u,v in zip(row,x)) for row in A)
def sub(x,y):return tuple(u-v for u,v in zip(x,y))
def add(x,y):return tuple(u+v for u,v in zip(x,y))
def dot(x,y):return sum(u*v for u,v in zip(x,y))
def dist(x):return max(abs(u-round(u)) for u in x)
def frac(x):return tuple(u%1 for u in x)
def cent(x):return tuple(u-round(u) for u in x)
def ctN(x,n):return (x+n//2)%n-n//2
def realcenter_gauge():
 rng=Random(62027); N=41; m=7; s=(F(3,113),F(-2,113))
 clocks=[None]*m;clocks[-1]=s
 for t in range(m-2,-1,-1):clocks[t]=mv(S,clocks[t+1])
 n=nonintegral=wraps=0
 for d in (5,7,11,13,17,23):
  for _ in range(90):
   b=(F(rng.randrange(d),d),F(rng.randrange(d),d))
   if b==(0,0):continue
   # Physical torus seed b, real residue center r=NJb, with AJ=JL.
   bb=cent(b);r=(N*bb[1],-N*bb[0]);centers=[r]
   for t in range(m):
    r=tuple(x-N*round(x/N) for x in mv(A,r));centers.append(r)
   # In each ordinary physical basis choose actual integer label near the real center.
   pphys=[tuple(round(u)+rng.choice([-1,0,1]) for u in r) for r in centers]
   offsets=[sub(x,r) for x,r in zip(pphys,centers)]
   phases=[]
   for t in range(m):
    u=sub(offsets[t+1],mv(A,offsets[t])); assert all(x.denominator==1 for x in u)
    raw=sub(pphys[t+1],mv(A,pphys[t]))
    assert tuple(ctN(x,N) for x in raw)==u
    sth=clocks[t];prv=mv(S,sth)
    assert dot(u,sth)==dot(offsets[t+1],sth)-dot(offsets[t],prv)
    phases.append(dot(u,sth));n+=1
    nonintegral+=int(any(z.denominator!=1 for z in offsets[t]))
    wraps+=int(raw!=u)
   assert sum(phases)==dot(offsets[-1],clocks[-1])-dot(offsets[0],mv(S,clocks[0]))
 assert nonintegral==n and wraps>n/3
 return n,nonintegral,wraps
def sparse_words(maxQ=24,ell=12):
 pool={(F(i,d),F(j,d)) for d in range(1,maxQ+1) for i in range(d) for j in range(d)}
 words={}; count=Counter(); eps=F(1,20)
 for b in pool:
  b0=cent(b); x=b0; key=[]; info=0; nonzero=0
  for t in range(ell):
   event=max(map(abs,x))>=eps; info+=event
   if t<ell-1:
    y=cent(mv(L,x)); digit=sub(y,mv(L,x))
    assert all(v.denominator==1 for v in digit)
    nonzero+=int(digit!=(0,0)); assert digit==(0,0) or event
    key.append(digit); x=y
  key=tuple(key); assert key not in words
  words[key]=b; count[info]+=1
  assert nonzero<=info and ((not any(w!=(0,0) for w in key))==(b==(0,0)))
 assert len(words)==len(pool) and count[0]==1
 assert {frac(mv(L,b)) for b in pool}==pool
 return len(pool),len(count),count[0]
def signed_two_union():
 # Signed inclusion-exclusion of intersection of two event unions and restricted complement.
 rng=Random(14733); cases=0; changed=0
 for k,l in product(range(1,5),repeat=2):
  for a in range(1<<k):
   for b in range(1<<l):
    wt=rng.randrange(-47,48)
    U=bool(a); V=bool(b)
    Uie=sum((-1)**(t+1) for t in range(1,k+1) for s in combinations(range(k),t) if all((a>>j)&1 for j in s))
    both=sum((-1)**(t+r) for t in range(1,k+1) for r in range(1,l+1)
             for sx in combinations(range(k),t) for sy in combinations(range(l),r)
             if all((a>>j)&1 for j in sx) and all((b>>j)&1 for j in sy))
    assert wt*(Uie-both)==wt*int(U and not V)
    changed+=int(wt!=0 and U and V);cases+=1
 return cases,changed
if __name__=="__main__":
 print("real integer-Weyl gauge edges / fractional offsets / nonzero center wraps:",realcenter_gauge())
 print("all rational points at order<=24 / informative counts represented / sole zero-word:",sparse_words())
 print("two signed unions exact cases / genuine nonzero subtractions:",signed_two_union())

