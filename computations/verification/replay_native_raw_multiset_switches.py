#!/usr/bin/env python3
"""Exact finite checks for fixed-pairing unions and the collision-block restriction."""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product, permutations, combinations
from collections import defaultdict
import numpy as np


def main():
    overlap_compressions = checked = forced_switches = 0
    for n,r,m in [(2,2,4),(2,3,3),(3,2,3),(3,3,2)]:
        u=np.array([i*i+i+1 for i in range(n)],dtype=object)
        s=u@u; C=s*np.eye(n,dtype=object)-2*np.outer(u,u)
        words=list(product(range(n),repeat=r))
        perms=list(permutations(range(r)))
        L=np.array([[int(np.prod([C[x,y] for x,y in zip(a,b)])) for b in words] for a in words],dtype=object)
        Q=[[(i,j) for i,a in enumerate(words) for j,b in enumerate(words) if all(b[t]==a[p[t]] for t in range(r))] for p in perms]
        for exact in combinations(Q,2):
            constrained=list(set.intersection(*map(set,exact)))
            for (a,b),(c,d) in product(constrained,repeat=2):
                predicted=np.prod([C[x,y]**2 for x,y in zip(words[a],words[c])])
                assert L[a,c]*L[b,d]==predicted
                overlap_compressions+=1
        hist=defaultdict(list)
        for i,w in enumerate(words):
            hist[tuple(sorted(w))].append(i)
        groups=list(hist.values())
        for record in product(groups,repeat=m):
            for left,right in product(product(*record),repeat=2):
                if not any(all((left[j],right[j]) in p for j in range(m)) for p in Q):
                    forced_switches+=1
                checked+=1
    print("M10 exact Hadamard block coefficient checks:",overlap_compressions)
    print("M10 exact finite Boolean pairing classification checks:",checked)
    print("M10 selected toy histories requiring switches:",forced_switches)


if __name__=="__main__":
    main()
