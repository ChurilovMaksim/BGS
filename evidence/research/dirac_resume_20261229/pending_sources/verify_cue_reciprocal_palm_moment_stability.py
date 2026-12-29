"""Finite Schur alternant versus tilted-complex-Gaussian Taylor replay.
No finite coefficient test establishes the infinite boundary theorem.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import combinations
from functools import lru_cache
from collections import defaultdict, Counter
from math import comb, factorial
import json

@lru_cache(None)
def parts(n,k,cap=None):
    if n==0:
        return ((),)
    if k==0:
        return ()
    return tuple((v,)+u for v in range(min(n,n if cap is None else cap),0,-1)
                 for u in parts(n-v,k-1,v))

def dim(lam,q):
    v=lam+(0,)*(q-len(lam)); d=Q(1)
    for i,j in combinations(range(q),2):
        d*=Q(v[i]-v[j]+j-i,j-i)
    assert d.denominator==1
    return d.numerator

def times_power(obj,k,N):
    out=defaultdict(int)
    for lam,a in obj.items():
        v=lam+(0,)*(N-len(lam))
        e=[v[i]+N-1-i for i in range(N)]
        for idx in range(N):
            b=e[:];b[idx]+=k
            if len(set(b))<N:
                continue
            inv=sum(b[i]<b[j] for i,j in combinations(range(N),2))
            row=tuple(z-(N-1-i) for i,z in enumerate(sorted(b,reverse=True)))
            row=tuple(c for c in row if c)
            out[row]+=a*(-1)**inv
    return {k:v for k,v in out.items() if v}

@lru_cache(None)
def coefficients(q,N,j,klist):
    initial={lam:dim(lam,q) for lam in parts(j,min(N,q))}
    for k in klist:
        initial=times_power(initial,k,N)
    return initial

def formal_moment(q,N,left,right,limit):
    terms=[]
    for degree in range(limit+1):
        tot=0
        # Central U(1) matching leaves at most one pair j,l for a total.
        for j in range(degree+1):
            t=degree-j
            if j+sum(left)!=t+sum(right):
                continue
            a=coefficients(q,N,j,left);b=coefficients(q,N,t,right)
            tot+=sum(v*b.get(s,0) for s,v in a.items())
        terms.append(tot)
    normalized=[]
    for d in range(limit+1):
        normalized.append(sum((-1)**i*comb(q*q,i)*terms[d-2*i]
                              for i in range(min(d//2,q*q)+1)))
    return normalized

def gaussian_answer(q,left,right,limit):
    m,n=Counter(left),Counter(right);poly={0:1}
    for k in set(m)|set(n):
        tmp=defaultdict(int)
        for t in range(min(m[k],n[k])+1):
            d=(m[k]+n[k]-2*t)*k
            a=(comb(m[k],t)*comb(n[k],t)*factorial(t)*k**t*
               q**(m[k]+n[k]-2*t))
            for j,v in poly.items():
                tmp[d+j]+=a*v
        poly=dict(tmp)
    return [poly.get(i,0) for i in range(limit+1)]

def main():
    choices=((),(1,),(2,),(3,),(1,1),(1,2),(2,2),(1,1,1))
    checks=0
    for q in (1,2,3):
        for left in choices:
            for right in choices:
                for extra in (0,1):
                    N=q+max(sum(left),sum(right))+extra
                    target=gaussian_answer(q,left,right,16)
                    assert formal_moment(q,N,left,right,16)==target
                    checks+=17
    # Violating the rank assumption may genuinely break the normalization.
    assert formal_moment(2,1,(),(),8)!=gaussian_answer(2,(),(),8)
    # Exact radius mixing constants and fractional moment UI constraints are
    # proved separately: these discrete checks only verify finite algebra.
    print(json.dumps(dict(status='passed',integer_charges=[1,2,3],
                          exact_taylor_coefficients=checks,
                          horizon=16,degree_bound_negative_control='detected')))

if __name__=='__main__':
    main()
