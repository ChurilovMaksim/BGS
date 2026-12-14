#!/usr/bin/env python3
"""Exact finite controls: separated graph relocation, signs, normalization."""
from fractions import Fraction as Q


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def advance(point, n, steps):
    a,b=point
    for _ in range(abs(steps)):
        if steps>0:
            a,b=(3*a+4*b)%n,(2*a+3*b)%n
        else:
            a,b=(3*a-4*b)%n,(-2*a+3*b)%n
    return a,b


checks=0
for n in (5,7,9,13,17,25,27,49):
    for J in range(5):
        d=2*J
        shifts=[(2*d+1)*i for i in range(4)]
        periods={s-t+k-l for s in shifts for t in shifts if s>t
                 for k in range(-d,d+1) for l in range(-d,d+1)}
        require(min(periods)>=1,("positive periods",n,J))
        for a in range(n):
            for b in range(n):
                y=(a,b)
                by_shift=[{advance(y,n,t+s) for t in range(-d,d+1)}
                          for s in shifts]
                for i in range(len(shifts)):
                    for j in range(i):
                        q=shifts[i]-shifts[j]
                        if by_shift[i]&by_shift[j]:
                            witnesses=[p for p in range(q-2*d,q+2*d+1)
                                       if advance(y,n,p)==y]
                            require(bool(witnesses),("intersection period",n,J,q,y))
                            require(all(advance(x,n,witnesses[0])==x
                                        for x in by_shift[i]&by_shift[j]),
                                    ("invariant orbit at intersection",n,J,q,y))
                        checks+=1
gamma=Q(1,2)-Q(1,10**50)
gap=8*gamma-Q(8,3)
require(gap==Q(4,3)-Q(8,10**50)>0,"canonical conditional negative sign")
for d in range(3,30):
    for j in range(1,30):
        bound=(1+Q(2,d-2))*(1+Q(1,j))
        require(bound>1 and gap/bound>0,"normalized distant witness")
        checks+=1
print(f"PASS {checks} exact finite controls; conditional canonical gap 4/3−8·10^−50")
