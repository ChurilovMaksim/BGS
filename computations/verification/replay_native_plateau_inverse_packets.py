#!/usr/bin/env python3
"""Finite cyclic arithmetic for the unmarked inverse packet estimate."""
from fractions import Fraction as Q
from itertools import product, permutations
from random import Random


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


checks=0
for N in range(3,256,2):
    K=N//4
    W=sum(16*max(Q(0),1-4*abs(Q(j,N)))**2 for j in range(-K,K+1))
    require(W==Q(8*N,3)+Q(64,3*N)+(1 if N%4==3 else -1)*Q(8,N*N),"centered weight mass")
    checks+=1
rng=Random(81)
for n in (9,12,17):
    def d(x,y):
        return min((x-y)%n,(y-x)%n)
    for trial in range(9):
        counts=[rng.randrange(5) for _ in range(n)]
        counts[0]+=1
        p=[Q(m,sum(counts)) for m in counts]
        for a in range(1,3):
            mass=[sum(p[y] for y in range(n) if d(x,y)<=a) for x in range(n)]
            beta=sum(p[x]*mass[x] for x in range(n))
            rho=max(sum(p[y] for y in range(n) if d(x,y)<=3*a) for x in range(n))
            for r in (1,2,3):
                exact=Q(0)
                for xs in product(range(n),repeat=r):
                    if any(d(x,y)<=2*a for i,x in enumerate(xs) for y in xs[:i]):
                        continue
                    term=Q(1)
                    for x in xs:
                        term*=p[x]*mass[x]
                    exact+=term
                    if r==3 and term and trial==0:
                        ys=xs
                        require(sum(all(d(xs[i],ys[h[i]])<=a for i in range(r))
                                    for h in permutations(range(r)))==1,
                                "disjoint permutation assignment")
                        checks+=1
                require(exact>=max(Q(0),beta-(r-1)*rho*rho)**r,"separated mass lower bound")
                checks+=1
            high=[x for x in range(n) if mass[x]>=Q(1,4)]
            centers=[]
            for x in high:
                if all(d(x,y)>2*a for y in centers):
                    centers.append(x)
            require(all(any(d(x,y)<=2*a for y in centers) for x in high),
                    "maximal disjoint-ball coverage")
            require(len(centers)<=4,"mass cap for disjoint balls")
            checks+=2
print(f"PASS {checks} exact window-mass, cyclic exclusion, and cover controls")
