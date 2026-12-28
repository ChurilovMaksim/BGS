#!/usr/bin/env python3
# Independent exact finite counting constituents for TRACE1802; no harmonic/mixing proof.
from itertools import product,permutations,combinations
from collections import Counter,defaultdict
from math import comb,factorial
from fractions import Fraction

def comp(a,b):return tuple(a[b[i]] for i in range(len(a)))
def inv(a):return tuple(a.index(i) for i in range(len(a)))
def cycles(p):
 unseen=set(range(len(p)));out=[]
 while unseen:
  i=min(unseen);n=0
  while i in unseen:unseen.remove(i);n+=1;i=p[i]
  out.append(n)
 return out
def length(p):return len(p)-len(cycles(p))
def cat(j):return comb(2*j,j)//(j+1)
def p0(p):
 a=1
 for n in cycles(p):a*=cat(n-1)
 return a

def compat(pos,neg):
 # enumerate compatible permutations within each label block
 if Counter(pos)!=Counter(neg):return []
 idx=defaultdict(list);idy=defaultdict(list)
 for i,a in enumerate(pos):idx[a].append(i)
 for i,a in enumerate(neg):idy[a].append(i)
 keys=sorted(idx);out=[]
 for blocks in product(*(permutations(idy[a]) for a in keys)):
  s=[None]*len(pos)
  for a,dest in zip(keys,blocks):
   for src,dst in zip(idx[a],dest):s[src]=dst
  out.append(tuple(s))
 return out
# All auxiliary tuple pairs with matched original distinct labels, via normalization alpha=id.
cases=checks=0
for r in range(1,5):
 for d in range(1,min(r,2)+1):
  R=r+d;iden=tuple(range(R));labels=range(R)
  for v in product(labels,repeat=d):
   for w in product(labels,repeat=d):
    S=compat(tuple(range(r))+v,tuple(range(r))+w);cases+=1
    assert len(S)<=sum(comb(r,j)*factorial(j+d) for j in range(d+1))<=R**(4*d)
    for p in S:
     assert sum(a!=b for a,b in zip(p,iden))<=2*d
     assert length(p)<=2*d
     checks+=1
print('Auxiliary compatibility',cases,'tuples;',checks,'compatible permutations: PASS')
# Check exact Catalan ratio under each transposition, all perms degree 2..7.
checks=0
for R in range(2,8):
 for p in permutations(range(R)):
  v=p0(p)
  for i,j in combinations(range(R),2):
   t=list(range(R));t[i],t[j]=t[j],t[i]
   q=comp(p,t);w=p0(q)
   assert w<=16*R**4*v and v<=16*R**4*w
   assert abs(length(q)-length(p))==1
   checks+=1
print('Catalan ratio and transposition lengths',checks,'directed edges: PASS')
# Rational check the published example exponents.
g,u,d=Fraction(1,7),Fraction(1,25),Fraction(1,30)
assert 0<=d<u and g>Fraction(1,8)
for lhs,rhs in [(u+Fraction(18,5)*g,Fraction(3,5)),(u+2*g,Fraction(1,2)),(u+3*g,Fraction(1,2)),(u+Fraction(7,2)*g,Fraction(5,8))]:assert lhs<rhs;print('strict gauge margin',rhs-lhs)
print('Finite counting/arithmetic constituents only; no native harmonic decay, asymptotic Haar or Lean claim.')
