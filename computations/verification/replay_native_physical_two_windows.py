#!/usr/bin/env python3
"""Finite combinatorial tower and polarization controls; not the smooth proof."""
from fractions import Fraction as Q
import random


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


checks=0
rng=random.Random(13717)
for J in range(0,5):
    r=2*J+1
    t=2*r+1
    K=10*t
    for n in range(K,7*K,1+K//13):
        for run in range(5):
            support=set()
            blocked=set()
            order=list(range(n))
            rng.shuffle(order)
            for x in order:
                if x not in blocked:
                    support.add(x)
                    blocked.update((x+j)%n for j in range(1-K,K))
            require(len(blocked)==n,"coverage")
            E=sorted(support)
            gaps=[(E[(i+1)%len(E)]-x)%n or n for i,x in enumerate(E)]
            require(all(K<=g<2*K for g in gaps),"return gaps")
            centers=[(x+r+i*t)%n for x,g in zip(E,gaps) for i in range(g//t)]
            moved=[(x+i)%n for x in centers for i in range(-r,r+1)]
            require(len(set(moved))==len(moved) and 10*len(moved)>=9*n,
                    "centered tower density")
            checks+=3
    for edge in (-r,0,r):
        for x in (Q(0),Q(1,2),Q(1)):
            for color in sorted({Q(0),x/2,x}):
                b=1-x+(t*(x-color) if edge==r else 0)
                require(0<=b<=t,"window height")
                checks+=1
    a=1/(2*Q(t))
    for c in (a,Q(3,4*t),Q(1,t)):
        require(t*a==Q(1,2) and 1-t*c+t*(c-a)==Q(1,2),"area identity")
        checks+=1
print(f"PASS {checks} exact tower, collar, and normalization controls")
