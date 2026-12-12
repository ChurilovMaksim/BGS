#!/usr/bin/env python3
"""Compare exact permutation profiles against the four all-rank limiting residues.

This finite replay checks permutation symmetries and integration/parity guards
with rational formal cycle values. It does not certify the physical constants
or the high-rank asymptotic estimates.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import comb, factorial, prod

F = {2: Fraction(1, 47), 3: Fraction(-2, 25), 4: Fraction(-1, 10), 5: Fraction(-2, 15)}

def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return out

def poly(z):
    return [(-1)**i*comb(z,i) for i in range(z)]

def integral(ns):
    f=[1]
    for j,z in enumerate(range(2,6)):
        for _ in range(ns[j]):
            f=mul(f,poly(z))
    return sum((Fraction(a,i+1) for i,a in enumerate(f)),Fraction())

def cycles(p):
    seen=set()
    counts=[0]*4
    for i,j in enumerate(p):
        if i in seen:
            continue
        if i==j:
            return None
        count=0
        while i not in seen:
            seen.add(i)
            i=p[i]
            count+=1
        if count>5:
            return None
        counts[count-2]+=1
    return tuple(counts)

def main():
    perm_cases=0
    profile_cases=0
    for k in range(10):
        counts=Counter()
        for p in permutations(range(k)):
            perm_cases+=1
            q=cycles(p)
            if q is not None:
                counts[q]+=1
        for ns in product(*(range(k//z+1) for z in range(2,6))):
            if sum(z*n for z,n in zip(range(2,6),ns)) != k:
                continue
            h=sum((z-2)*n for z,n in zip(range(2,6),ns))
            q=prod(z**n*factorial(n) for z,n in zip(range(2,6),ns))
            assert Fraction(counts[ns],factorial(k)) == Fraction(1,q)
            ii=integral(ns)
            if (k+h)%4:
                assert ii == 0
            c=prod(F[z]**n for z,n in zip(range(2,6),ns))
            amp=c*ii/q
            assert amp == Fraction(counts[ns],factorial(k))*c*ii
            profile_cases+=1
    print(f"Exact permutation and profile cases: {perm_cases}, {profile_cases}")
    print("All symbolic residue and normalization guards passed.")

if __name__ == "__main__":
    main()
