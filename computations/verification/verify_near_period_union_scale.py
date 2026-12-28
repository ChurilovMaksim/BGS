#!/usr/bin/env python3
"""Exhaustive divisor nesting, affine-force image saturation and a positive-square vs signed-union countercontrol."""
from itertools import product
from fractions import Fraction as F
from collections import Counter
import math
def need(k,m):
 if not k:raise RuntimeError(m)
def bad(x,p):
 return sum(len({x[i] for i in range(j,len(x),p)})>1 for j in range(p))
def force(x,n):return tuple((6*v-x[j-1]-x[(j+1)%len(x)])%n for j,v in enumerate(x))
def main():
 tests=0;images=0
 for n,m,den in [(2,8,2),(2,12,3),(3,6,2),(2,10,3)]:
  div=[j for j in range(1,m) if not m%j];maxp=[p for p in div if not any(q>p and q%p==0 for q in div)];Nsets={p:set() for p in div}
  for x in product(range(n),repeat=m):
   b={p:bad(x,p) for p in div};r=force(x,n)
   for p in div:
    if b[p]*den<=p:Nsets[p].add(r)
    for q in div:
     if q%p:continue
     need(b[q]<=b[p]*(q//p),'fold nesting false');tests+=1
  need(set().union(*Nsets.values())==set().union(*(Nsets[p] for p in maxp)),'maximal force image union')
  images+=sum(map(len,Nsets.values()))
 # Count all clocks in each integer interval; exact Fubini identity for divisor reciprocal cap.
 for a,b in [(11,89),(101,503),(499,1701)]:
  lhs=sum(F(1,j) for m in range(a,b+1) for j in range(2,m+1) if m%j==0)
  rhs=sum(F(b//j-(a-1)//j,j) for j in range(2,b+1));need(lhs==rhs,'weighted divisor incidence')
 # A small signed subtotal does not control arbitrary overlaps, in contrast with the positive sum of squares.
 w=[100,-100,100];S=[{0,1},{1,2}];need(all(not sum(w[j] for j in e) for e in S) and sum(w[j] for j in S[0]|S[1])==100,'signed-vs-square discriminator')
 print(f'PASS {tests} divisor refinements, {images} true-force image memberships, 3 exact divisor-clock incidence identities, 1 signed-overlap negative control.')
if __name__=='__main__':main()
