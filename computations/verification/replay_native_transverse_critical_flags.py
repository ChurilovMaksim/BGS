#!/usr/bin/env python3
"""Finite replay of the common-flat exponent and scalar Gaussian limit.

Default: exact rational ranks, maximum flags, and finite dyadic generating
coefficients. The optional --high-precision path uses mpmath for a separate
scalar Gaussian-integral check. Neither path tests original quantum traces.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from argparse import ArgumentParser
from fractions import Fraction
from itertools import permutations
from math import factorial

def rank(rows, d):
    a = [list(map(Fraction, r)) for r in rows]
    if not a:
        return 0
    k = 0
    for j in range(d):
        i = next((i for i in range(k, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[k], a[i] = a[i], a[k]
        lead = a[k][j]
        a[k] = [v / lead for v in a[k]]
        for r in range(k+1,len(a)):
            u = a[r][j]
            a[r] = [x-u*y for x,y in zip(a[r],a[k])]
        k += 1
        if k == len(a):
            break
    return k

def subsets(s):
    t = s
    while t:
        yield t
        t = (t-1) & s
    yield 0

def scc(A, perm):
    d=len(A)
    seen=[{j for j in range(d) if A[i][perm[j]]} for i in range(d)]
    for k in range(d):
        for i in range(d):
            if k in seen[i]:
                seen[i] |= seen[k]
    return len({tuple(j for j in range(d) if j in seen[i] and i in seen[j])
                for i in range(d)})

def dyadic(A):
    d=len(A)
    E=[[int(j==i) for j in range(d)] for i in range(d)]
    forms=E+list(A)
    n=2*d
    full=(1<<n)-1
    defects=[2*rank([forms[j] for j in range(n) if (s>>j)&1],d)-s.bit_count()
             for s in range(full+1)]
    assert min(defects)==0
    W=[Fraction(1,2**x) for x in defects]
    length=[0]*(full+1)
    poles= [None]*(full+1)
    poles[0]=[Fraction(1)]
    # Coefficients at z=1 of maximal poles from chains of nonempty subsets.
    for s in range(1,full+1):
        strict=[q for q in subsets(s) if q!=s]
        length[s] = max(length[q] for q in strict) + (defects[s] == 0)
        cur=[sum((poles[q][j] for q in strict if len(poles[q])>j),Fraction())
             for j in range(n+1)]
        if defects[s]==0:
            poles[s]=[Fraction()]+cur
        else:
            c=W[s]/(1-W[s])
            poles[s]=[c*x for x in cur]
    r=length[full]
    assert all(scc(A,p)==r for p in permutations(range(d))
               if all(A[i][p[i]] for i in range(d)))
    leading=sum((poles[s][r] for s in range(full+1)
                 if len(poles[s])>r),Fraction()) / factorial(r)
    assert leading>0
    # Finite truncated threshold sum in base 4 at t=1/2; exact rational.
    vals=[Fraction(1)]*(full+1)
    for L in range(1,129):
        v=[W[i]*vals[i] for i in range(full+1)]
        # Subset zeta transform, O(d 4^d) per level.
        for j in range(n):
            for m in range(1<<n):
                if (m>>j)&1:
                    v[m] += v[m^(1<<j)]
        vals=v
        if L in (64,128):
            ratio=vals[full]/(leading*L**r)
            assert Fraction(3,4) < ratio < Fraction(5,4)
    return r, leading, full+1

def main():
    parser=ArgumentParser()
    parser.add_argument("--high-precision",action="store_true")
    args=parser.parse_args()
    cases=[
        ([[1]],1), ([[1,0],[0,1]],2), ([[-1,1],[0,-1]],2),
        ([[1,1],[1,2]],1), ([[0,1],[1,1]],2),
        ([[1,1,1],[1,2,4],[1,3,9]],1),
        ([[1,1,1],[1,2,2],[0,0,1]],2),
        ([[1,2,3],[0,1,5],[0,0,1]],3)]
    total=0
    for A,r in cases:
        got,c,n=dyadic(A)
        assert got==r
        total+=n
        print(f'd={len(A)} flags={r}; exact leading dyadic coefficient={c}')
    print(f'PASS {len(cases)} matrices, {total} rank subsets, exact L=64,128.')
    if args.high_precision:
        import mpmath as mp
        mp.mp.dps=90
        for t in (mp.mpf("0.1"),mp.mpf("0.25"),mp.mpf("0.5"),mp.mpf("0.8")):
            s=1-t
            # Gaussian double integral computed independently by its moment
            # series/analytic continuation.
            v=mp.power(2,s)*mp.gamma(s/2)**2
            c=mp.sqrt(mp.pi)*mp.power(2,s)*mp.gamma(s/2)/mp.gamma(t/2)
            err=[]
            for e in (10,30,70):
                K=mp.power(10,e)
                I=v*mp.hyp2f1(s/2,s/2,mp.mpf("0.5"),-K*K)
                err.append(abs(K**s*I/(2*c*mp.log(K))-1))
            assert err[2]<err[1]<err[0] and err[2]<mp.mpf("0.1")
            print("scalar t=",t,"relative 1/log error at K=1e70:",
                  mp.nstr(err[2],13))
if __name__=="__main__":
    main()
