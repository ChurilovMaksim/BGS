#!/usr/bin/env python3
"""Independent exact threshold algebra plus finite special-function checks for TRACE2070."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
import numpy as np
from scipy.special import gammainc,gammaincc,gamma


def exact_small_q():
    n=0
    # a=1/k, q_i=r_i^k, t=s^(2k); all power comparisons are rational.
    for k in (2,3,4,7):
        for vals in product(range(1,6),repeat=4):
            v=[Q(x,sum(vals)) for x in vals]
            for s in (Q(1,5),Q(1,3),Q(2,3),Q(4,5)):
                q=[x**k for x in v];t=s**(2*k)
                if max(q)<s**k:
                    assert all(min(Q(1),r/s**2)>=r/s for r in v)
                    assert sum(min(Q(1),r/s**2) for r in v)>=1/s
                else:
                    j=max(range(len(q)),key=q.__getitem__)
                    assert t/q[j]<=s**k
                n+=1
    return n


def max_cdf_checks():
    count=0
    arrays=[np.array([1.]),np.array([.99,.01]),np.array([.4,.3,.2,.1]),np.ones(100)/100,np.r_[.9,np.ones(999)*.1/999],np.geomspace(1,1e-40,101)]
    for a in (.1,.25,.5,.75,.99):
        c=np.exp(-1)/(a*gamma(a));C=max(1.,1/(a*gamma(a)))
        for u in np.geomspace(1e-5,1e8,40):
            tail=gammainc(a,1/u)
            assert c*min(1.,u**(-a))<=tail+1.e-14
            assert tail<=C*min(1.,u**(-a))+1.e-14
            count+=1
        for arr in arrays:
            p=arr/arr.sum();q=p/(sum(p**a)**(1/a))
            assert abs(sum(q**a)-1)<1.e-12
            for t in (1e-8,1e-5,.01,.1,.4,.9):
                f=gammaincc(a,q/t) # exact product expression: P(q_i/G_i <= t)
                logcdf=np.sum(np.log(f,where=f>0,out=np.full_like(f,-np.inf)))
                bound=max(gammaincc(a,1/np.sqrt(t)),np.exp(-c*t**(-a/2)))
                assert np.exp(logcdf)<=bound+1e-12
                count+=1
    return count


def finite_mean_integrals():
    count=0
    for a in (1.01,1.1,1.5,2.,3.,5.):
        mu=1/(a-1)
        for T in (1.,2.,10.,100.,1e4):
            eps=mu*gammainc(a-1,1/T)
            truncated=mu*gammaincc(a-1,1/T)
            assert abs(eps+truncated-mu)<1e-10*mu
            assert 0<=eps<=mu and 0<=truncated<=mu
            if a==2.:assert abs(eps-(1-np.exp(-1/T)))<1e-12
            if a==3.:assert abs(eps-(1-(1+1/T)*np.exp(-1/T))/2)<1e-12
            count+=1
    return count

if __name__=='__main__':
    print('PASS exact normalized threshold split',exact_small_q())
    print('PASS finite gamma tail/maximum CDF checks including highly heterogeneous arrays',max_cdf_checks())
    print('PASS finite mean truncation integral checks',finite_mean_integrals())
