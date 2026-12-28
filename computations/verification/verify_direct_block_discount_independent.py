#!/usr/bin/env python3
"""Independent exact termwise checks for f794: chronological block+return algebra, not a physical FUP proof."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import json
from itertools import product
from random import Random
from math import comb
r=Random(7939); calls={}
def chk(x,kind):
    if not x: raise ValueError(kind)
    calls[kind]=calls.get(kind,0)+1
# Exact scalar block-return inequalities with sharp short-block convention. An equality case
# resets phase precisely every J dates (path ordered), hence a bound valid for all starting dates.
for J,rho,xi in product((2,3,4,7),(Q(1,8),Q(1,5)),(3,5)):
    chi=Q(3,4); a=Q(1,2**xi); ret=Q(1,10**7)
    def b(n):return a**(n//J)
    def K(n):return ret*n*n*rho**max(0,n-4)
    B=sum(chi**-i for i in range(J))/(1-a*chi**-J)
    retNorm=sum(K(n)*chi**-n for n in range(2,70))
    for n in range(1,4*J+1):
        for start in range(J):
            v=Q(1)
            for j in range(start,start+n):v*=a if j%J==0 else 1
            chk(v<=b(n),'blocked_every_start')
        q,rr=divmod(n,J)
        s=sum(b(i)*chi**-i for i in range(n)); chk(s<=B,'discounted_vacuum_partial_sum')
        chk(b(n)*chi**-n<=(chi**(1-J))*(a*chi**-J)**q,'incomplete_block_sup')
    for sgn in (1,-1):
        x=[Q(1)]
        for t in range(1,20):
            q=b(t)*sgn**t +sum(b(t-j)*sum(K(j-i+1)*(-1 if (i+j)%3==0 else 1)*x[i-1] for i in range(1,j)) for j in range(1,t+1))
            x.append(q);bound=(chi**(1-J))/(1-B*retNorm)
            chk(abs(q)<=chi**t*bound,'signed_volterra_finite_absorption')
    chk(b(J-1)>chi**(J-1),'reject_uniform_short_block_prefactor_one')
# A complete positive soft partition of the identity is NOT generally square tight.
# Use rational rank-one projectors at rotations of a 3:4:5 frame, half-weighted
# across two different bases, ensuring nonorthogonal neighboring cells.
P=[((Q(1,2),0),(0,0)),((0,0),(0,Q(1,2))),
   ((Q(9,50),Q(12,50)),(Q(12,50),Q(16,50))),
   ((Q(16,50),Q(-12,50)),(Q(-12,50),Q(9,50)))]
dot=lambda v,w:sum(a*b for a,b in zip(v,w))
def mv(A,x):return [dot(row,x) for row in A]
for _ in range(600):
    v=[Q(r.randint(-8,8),7) for _ in range(2)];w=[Q(r.randint(-8,8),5) for _ in range(2)]
    a,b=[mv(p,v) for p in P],[mv(p,w) for p in P]
    chk(sum(dot(x,y) for x in a for y in b)==dot(v,w),'cross_chart_two_image_sum')
    chk(sum(dot(x,x) for x in a)<=dot(v,v),'positive_square_sum_upper')
    if dot(v,w)!=0:chk(sum(dot(x,y) for x,y in zip(a,b))!=dot(v,w),'reject_same_cell_only')
print(json.dumps({'proof_sha256':'f794facbcee48ec289876c7bca7c912302fab1017624b89b15c06a972ab2e708','exact_rational_cases':calls,'scope':'Incomplete block prefactors, signed finite Volterra convolution, and cross-cell reconstruction only; not a numerical FUP, native transfer or asymptotic proof.'},sort_keys=True))
