#!/usr/bin/env python3
"""Independent hidden-predecessor gauge and exact 4-register cyclic deck counts."""
from collections import defaultdict
from itertools import product
from math import gcd
from random import Random
def need(k,m):
 if not k:raise RuntimeError(m)
def test(n,e):
 M={};allpos=list(product(range(n),repeat=2));innov=list(product(range(-e,e+1),repeat=2));inv=pow(n,-1,4);bnd=0;shared=0
 for k,a in allpos:
  p,q=(3*k+2*a)%n,(4*k+3*a)%n
  for x,y in innov:
   mem=(a,(p+x)%n,(q+y)%n);g=inv*y%4
   if mem in M:need(M[mem]==g,'hidden predecessor e2 not gauge invariant');shared+=1
   M[mem]=g
 r=lambda z:(z+n//2)%n-n//2;rr=Random(n+e);keys=tuple(M)
 for _ in range(6000):
  a,k,b=rr.choice(keys);x,y=rr.choice(innov);p,q=(3*k+2*b+x)%n,(4*k+3*b+y)%n;force=r(6*b-a-q)
  need(abs(force)<=8*e,'two-edge deck force exceeded shell')
  for w in range(4):need((3*w+inv*force+M[(b,p,q)])%4==3*(w+M[(a,k,b)])%4,'reindexed prior memory register');bnd+=1
 return len(M),shared,bnd
def counts():
 rr=Random(99);count=0
 for n,m in product([19,41,101],range(1,15)):
  h=gcd(4,3**m-1);inv=pow(n,-1,4)
  for _ in range(100):
   raw=[rr.randrange(-n//2+1,n//2+1) for j in range(m)];w0=sum(3**(m-1-j)*inv*x for j,x in enumerate(raw));rev=sum(3**(m-1-j)*inv*(-x) for j,x in enumerate(reversed(raw)))
   num=0
   for w in range(4):
    v=w
    for x in raw:v=(3*v+inv*x)%4
    num+=v==w
   need(num==(h if w0%h==0 else 0),'true periodic-register multiplicity')
   need((rev%h==0)==(w0%h==0),'reversal plus sign deck condition')
   count+=1
 return count
if __name__=='__main__':print('PASS hidden predecessor deck-gauge:',test(103,1),test(199,2),';',counts(),'exact 4-register cyclic counts and reverse/sign tests.')
