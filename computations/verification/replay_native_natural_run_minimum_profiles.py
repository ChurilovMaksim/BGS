#!/usr/bin/env python3
"""Exact leading connected reconnection counts for the natural run statistic."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from itertools import combinations
from math import comb,factorial

def pairs(a):
    if not a:
        yield []
        return
    u=a[0]
    for v in a[1:]:
        for rest in pairs([i for i in a if i not in (u,v)]):
            yield [(u,v)]+rest

def profiles(p,h):
    n=2*p+3*h
    for U in combinations(range(n),3*h):
        V=[i for i in range(n) if i not in U]
        for two in pairs(V):
            if h:
                i,j,k=U
                yield [*two,(i,j,k)]
                yield [*two,(i,k,j)]
            else:
                yield two

def connected(profile,n):
    p=[None]*n
    for cyc in profile:
        for i,j in zip(cyc,cyc[1:]+cyc[:1]):
            p[i]=j
    seen={0}
    i=p[1%n]
    while i not in seen:
        seen.add(i)
        i=p[(i+1)%n]
    return len(seen)==n and i==0

def kernel_count(p,h):
    n=2*p+3*h
    A=[Q(comb(p,j)*(-2)**j) for j in range(p+1)]
    if h:
        B=[Q(0)]*(len(A)+2)
        for i,z in enumerate(A):
            for j,c in enumerate([1,-3,3]):
                B[i+j]+=z*c
        A=B
    return factorial(n)*sum(z/(j+1) for j,z in enumerate(A))/(2**p*factorial(p)*3**h*factorial(h))

def main():
    total=0
    for p,h in [(0,1),(2,0),(2,1),(4,0),(4,1),(6,0)]:
        n=2*p+3*h
        obs=count=0
        for prof in profiles(p,h):
            obs+=int(connected(prof,n))
            count+=1
        assert Q(obs)==kernel_count(p,h)
        assert count==factorial(n)//(2**p*factorial(p)*3**h*factorial(h))
        total+=count
        print(n,p,h,count,obs)
    print(f"PASS {total} labelled permutations, exact connected profile counts.")

if __name__=="__main__":
    main()
