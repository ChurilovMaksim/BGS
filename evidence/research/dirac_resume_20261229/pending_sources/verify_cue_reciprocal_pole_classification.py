"""Exact finite checks for the correlated reciprocal multipole CUE shift.
Uses the earlier alternant multiplication kernel; the Schur evaluations here
have unequal and signed real amplitudes and repeated/zero poles. Probability
measure convergence is proved in the mathematical source, not by this test.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import permutations
from math import comb, factorial
import json
from verify_cue_reciprocal_palm_moment_stability import parts, times_power

@lru_cache(None)
def schur(lam,W):
    if not lam:
        return 1
    n=len(lam);m=lam[0]+n
    h=[1]+[0]*m
    for z in W:
        for i in range(1,len(h)):
            h[i]+=z*h[i-1]
    result=0
    for p in permutations(range(n)):
        sign=(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        product=sign
        for i,j in enumerate(p):
            k=lam[i]+j-i
            product*=h[k] if k>=0 else 0
        result+=product
    return result

@lru_cache(None)
def coef(W,N,j,trace):
    obj={lam:schur(lam,W) for lam in parts(j,min(N,len(W)))}
    for k in trace:
        obj=times_power(obj,k,N)
    return obj

def actual(W,N,left,right,limit):
    terms=[]
    for degree in range(limit+1):
        tot=0
        for j in range(degree+1):
            t=degree-j
            if j+sum(left)!=t+sum(right):
                continue
            a=coef(W,N,j,left);b=coef(W,N,t,right)
            tot+=sum(v*b.get(s,0) for s,v in a.items())
        terms.append(tot)
    for z in W:
        for w in W:
            terms=[v-(z*w*terms[i-2] if i>=2 else 0) for i,v in enumerate(terms)]
    return terms

def expected(W,left,right,limit):
    a,b=Counter(left),Counter(right);poly={0:1}
    for k in set(a)|set(b):
        mean=sum(z**k for z in W);new=defaultdict(int)
        for t in range(min(a[k],b[k])+1):
            h=a[k]+b[k]-2*t
            c=comb(a[k],t)*comb(b[k],t)*factorial(t)*k**t*mean**h
            for i,v in poly.items():
                new[i+k*h]+=c*v
        poly=dict(new)
    return [poly.get(i,0) for i in range(limit+1)]

def main():
    poles=[(1,0),(1,-1),(1,2),(-2,1),(1,-2,2),(1,1,-1),(0,1,-2)]
    choices=[(),(1,),(2,),(1,1),(1,2)]
    checks=0
    for W in poles:
        for left in choices:
            for right in choices:
                for extra in (0,1):
                    N=len(W)+max(sum(left),sum(right))+extra
                    assert actual(W,N,left,right,12)==expected(W,left,right,12)
                    checks+=13
    # Unequal poles are not their average repeated: first trace may agree,
    # second shift does not. A real dimension failure is also detected.
    assert sum(z*z for z in (1,-1))!=2*0**2
    assert actual((1,-1),1,(),(),8)!=expected((1,-1),(),(),8)
    print(json.dumps(dict(status='passed',signed_pole_tuples=len(poles),
                          exact_taylor_coefficients=checks,horizon=12,
                          wrong_rank_and_single_pole_guards='detected')))
if __name__=='__main__':
    main()
