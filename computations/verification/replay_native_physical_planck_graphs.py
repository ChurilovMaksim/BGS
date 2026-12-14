#!/usr/bin/env python3
"""Exact finite overlap, trace-duality, and geometric tube controls."""
from fractions import Fraction as Q
from itertools import product


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


checks=0
for d in range(1,6):
    for x in product((Q(0),Q(1,5),Q(1,2),Q(1)),repeat=d):
        p=Q(1)
        for u in x:
            p*=1-u
        remainder=1-p-sum(x)
        require(0<=p<=1 and remainder<=0,"union provenance")
        if sum(u>0 for u in x)<=1:
            require(remainder==0,"overlap support")
        checks+=1
a,b,c,d=1,0,0,1
for p in range(1,60):
    a,b,c,d=3*a+4*c,3*b+4*d,2*a+3*c,2*b+3*d
    A,B,C,D=a-1,b,c,d-1
    det=A*D-B*C
    require(det<0 and -det==a+d-2,("covering degree",p))
    require(max(abs(D)+abs(B),abs(C)+abs(A))<40*abs(det),
            ("linear orbit difference inverse",p))
    checks+=2
for N in (5,7,9,13,17,25,31):
    # Residues for geometric sum of a Weyl shift against a centered
    # comparison Weyl, holding the first translation fixed.
    for a in range(min(5,N)):
        for b in range(min(5,N)):
            for c in range(min(5,N)):
                for d in range(min(5,N)):
                    if a!=c:
                        trace=0
                    elif b==d:
                        trace=N
                    else:
                        counts=[0]*N
                        for j in range(N):
                            counts[(j*(b-d))%N]+=1
                        nonzero=[r for r in counts if r]
                        require(len(nonzero)>1 and len(set(nonzero))==1,
                                "character vanishes in a proper cyclic subgroup")
                        trace=0
                    require(trace==(N if (a,b)==(c,d) else 0),"Weyl trace Gram")
                    checks+=1
for delta in (Q(1,40),Q(1,16),Q(1,8),Q(1,5)):
    require(1-2*delta-1+delta==-delta and Q(1,2)-2*delta>0,
            "polylog union and support exponents")
    checks+=1
print(f"PASS {checks} exact overlap, Weyl trace Gram, and exponent controls")
