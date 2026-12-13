#!/usr/bin/env python3
"""Independent exact guard for the colored multi-cycle matching term."""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import itertools
from collections import Counter
from fractions import Fraction


def pairings(x):
    if not x:
        yield []
    else:
        for j in range(1,len(x)):
            for sub in pairings(x[1:j]+x[j+1:]):
                yield [(x[0],x[j])]+sub


def gaussian_even(m):
    if m%2:
        return 0
    v=1
    for j in range(1,m,2):
        v*=j
    return v


def direct(n,sigma,col):
    tot=0
    for z in itertools.product(range(n),repeat=len(sigma)):
        counts=Counter((col[i],z[i],z[sigma[i]]) for i in range(len(sigma)))
        t=1
        for m in counts.values():
            t*=gaussian_even(m)
        tot+=t
    return Fraction(tot,n**(len(sigma)//2))


def predicted(n,sigma,col):
    R=len(sigma)
    mass=0
    for p in pairings(list(range(R))):
        if any(col[i]!=col[j] for i,j in p):
            continue
        reachable=list(range(R))
        def root(i):
            while reachable[i]!=i:
                i=reachable[i]
            return i
        for i,j in p:
            reachable[root(i)]=root(j)
            reachable[root(sigma[i])]=root(sigma[j])
        c=len({root(i) for i in range(R)})
        mass+=Fraction(n**c,n**(R//2))
    return mass


def main():
    count=0
    for R in [2,4,6,8]:
        sigmas=[tuple(range(R)),tuple((j+1)%R for j in range(R)),
                tuple((j+1)%(R//2)+(R//2)*(j>=R//2) for j in range(R))]
        sigmas += [tuple((a*(j+1))%R for j in range(R)) for a in range(1,R) if __import__('math').gcd(a,R)==1]
        colors=[tuple((0,))*(R)]
        colors += list(itertools.islice((x for x in itertools.product(range(2),repeat=R) if sum(x)%2==0),0,100))
        colors+=[tuple(j%3 for j in range(R))]
        for n in [2,3]:
            for col,sigma in itertools.product(colors,sigmas):
                assert direct(n,sigma,col)==predicted(n,sigma,col)
                count+=1
    print('Exact direct Gaussian moments vs Wick components on colored multi-cycle permutations:',count)


if __name__=="__main__":
    main()
