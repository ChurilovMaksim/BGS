#!/usr/bin/env python3
"""Exact covariance over mixtures of latent continuous-label equality patterns.
Finite rational F-cell integration; distinct Haar labels are nonatomic in the
actual identity, not assumed discrete injective samples here."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from fractions import Fraction as Q
import random,json

def parts(n):
    if n==0: yield ();return
    for a in parts(n-1):
        for j in range(1+max(a,default=-1)+1):yield a+(j,)

def check():
    rng=random.Random(733);ncase=nbound=0
    for ell in range(1,8):
        labels=list(parts(ell))
        for _ in range(30):
            b=[rng.randrange(-5,6) for i in range(ell)];v=[Q(-2),Q(1),Q(1)] # Haar equal-mass cells, centered
            q=Q(sum(x*x for x in v),len(v));npat=min(len(labels),6);chosen=rng.sample(labels,npat);w=[rng.randrange(1,9) for i in chosen];w=[Q(x,sum(w)) for x in w]
            aa=[[sum(wi for wi,p in zip(w,chosen) if p[i]==p[j]) for j in range(ell)] for i in range(ell)]
            rhs=q*sum(b[i]*b[j]*aa[i][j] for i,j in product(range(ell),repeat=2));exact=Q(0);unbalanced=Q(0);charge=Q(0)
            for wi,p in zip(w,chosen):
                k=max(p)+1;bc=[sum(b[i] for i in range(ell) if p[i]==l) for l in range(k)]
                local=Q(sum(sum(bc[i]*v[x[i]] for i in range(k))**2 for x in product(range(3),repeat=k)),3**k)
                exact+=wi*local;charge+=wi*sum(c*c for c in bc)
                if any(bc):unbalanced+=wi
            assert exact==rhs==q*charge and unbalanced<=exact/q
            if sum(b)==0:assert 2*unbalanced<=exact/q;nbound+=1
            ncase+=1
    return {'covariance_mixture_cases':ncase,'zero_total_doubled_bound_cases':nbound,'status':'PASS'}
if __name__=='__main__':print(json.dumps(check(),sort_keys=True))
