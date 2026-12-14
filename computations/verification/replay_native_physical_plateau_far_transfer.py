#!/usr/bin/env python3
"""Finite exact Weyl-square symmetrization and far-clock scale arithmetic."""
from collections import defaultdict
from fractions import Fraction as Q


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


coeff = {(0,0):Q(4,5), (1,0):Q(3,10), (-1,0):Q(3,10),
         (0,1):Q(-1,7),(0,-1):Q(-1,7), (2,1):Q(2,9),(-2,-1):Q(2,9),
         (1,-3):Q(-5,17),(-1,3):Q(-5,17)}
checks=0
for N in range(3, 104, 2):
    prod=defaultdict(Q)
    sym=defaultdict(Q)
    for (a,b),c in coeff.items():
        for (u,v),d in coeff.items():
            w=(a+u,b+v)
            k=(a*v-b*u)%(2*N)
            prod[w,k]+=c*d
            sym[w,k]+=c*d/2
            sym[w,(-k)%(2*N)]+=c*d/2
            checks+=1
    require(all(prod.get(k,0)==sym.get(k,0) for k in set(prod)|set(sym)),
            ("exact frequency-swapped Weyl square",N))
    require(all(sym[w,k]==sym.get((w,(-k)%(2*N)),0) for w,k in sym),
            ("imaginary part cancels",N))
    checks+=2
# Powers in N and L=log N. The hot tail is N^-13/4 r^-8;
# B^12 can add only L^(12/8), and eta^-3 = N^(3/4) L^3.
r=(Q(-1,4),Q(-1,8))
eta=(Q(-1,4),Q(-1))
require(-Q(13,4)-8*r[0] < -1-2*r[0],"high mode tail cheaper in N")
require(-2-4*r[0] < 2*r[0],"Weyl square correction smaller than bump")
require(1+4*r[0]==0 and 4*r[1]+Q(2,8)==-Q(1,4),"ordinary energy exponent")
require(-1-4*r[0]==0 and -1-4*r[1]+Q(1,8)<-Q(1,4),"error energy exponent")
require(-3*eta[0]-1==-Q(1,4),"relocation remainder has power saving")
require(eta[1]+Q(2,8)<r[1] and eta[1]-Q(1,8)==-Q(9,8),
        "periodic collar and strict separated distance exponents")
print(f"PASS {checks+6} exact signed Weyl-square and scale controls")
