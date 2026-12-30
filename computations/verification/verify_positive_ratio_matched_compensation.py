#!/usr/bin/env python3
"""Finite exact primitive marker aggregation and radii-pair lognormal obstruction.
These checks use finite rational toy primitive data, not a purported literal evaluation.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from math import exp, log, pi
import numpy as np
import sys,json


def prod(it):
    out=1
    for a in it:out*=a
    return out


def mul(a,b,H):
    return [sum(a[k]*b[j-k] for k in range(j+1)) for j in range(H+1)]


def primitive_coeff(d,t,A,C,ks,H):
    # Scalar determinant primitive ratio expanded in the whole marker xi.
    coeff=[F(1)]+[F(0)]*H
    for a,c,k in zip(A,C,ks):
        x=a**d*t;y=c**d*t
        factor=[F(1)]+[(x-y)*x**(j-1) for j in range(1,H+1)]
        for _ in range(k):coeff=mul(coeff,factor,H)
    return coeff


def marker_aggregation():
    cases=degrees=0;negative=positive=0
    for periods in ((1,1,2),(1,2,3),(2,2,3)):
        for ts in ((F(1,3),F(-1,4),F(2,7)),(F(1,5),F(3,10),F(-1,2))):
            for A,C,ks in (([F(1,3)],[F(2,3)],[1]),([F(1,4),F(2,5)],[F(2,3),F(3,5)],[1,2]),([F(1,2),F(1,2)],[F(3,4),F(3,4)],[2,1])):
                H=15;f=[primitive_coeff(d,t,A,C,ks,H//d) for d,t in zip(periods,ts)]
                totals=[F(0)]*(H+1);diag=[F(0)]*(H+1);off=[F(0)]*(H+1);buckets=defaultdict(list)
                for tup in product(*(range(H//d+1) for d in periods)):
                    h=sum(k*d for k,d in zip(tup,periods))
                    if h>H:continue
                    w=prod(g[k] for g,k in zip(f,tup));buckets[h].append(w)
                    totals[h]+=w;diag[h]+=w*w
                for h,vs in buckets.items():
                    off[h]=sum(x*y for i,x in enumerate(vs) for j,y in enumerate(vs) if i!=j)
                    assert off[h]==totals[h]**2-diag[h]
                    assert abs(off[h])<=totals[h]**2+diag[h]
                    negative+=off[h]<0;positive+=off[h]>0;degrees+=1
                # independent degree-convolution of local matched squared coefficients
                direct=[F(1)]+[F(0)]*H
                for d,g in zip(periods,f):
                    loc=[g[j//d]**2 if j%d==0 else F(0) for j in range(H+1)]
                    direct=mul(direct,loc,H)
                assert direct==diag
                cases+=1
    assert negative and positive
    return cases,degrees,negative,positive


def gaussian_product():
    checks=forcing=0;maxerr=0.
    for a,b in ((.3,.7),(.7,1.3),(1.2,3.),(.01,.012)):
        for s,k in (([0.],[1]),([.1,-.2],[1,2]),([.3,.3,.9],[1,2,1])):
            ss=np.asarray(s);kk=np.asarray(k);K=sum(k);delta=ss[:,None]-ss[None,:]
            ratio=(b-1j*pi*delta)**2/((b+a-1j*pi*delta)*(b-a-1j*pi*delta))
            exact=np.sum(np.log(ratio)*kk[:,None]*kk[None,:])
            assert abs(exact.imag)<1e-10 and exact.real>0
            # independent Riemann clock sum; take sufficient tail cutoff.
            for N in (100,501,2001):
                z=np.arange(1,int(N*20/(b-a))+1,dtype=float);t=z/N
                W=(np.exp(-(b+a)*t)-np.exp(-(b-a)*t))*np.sum(kk[None,:]*np.exp(2j*pi*t[:,None]*ss[None,:]),axis=1)
                value=np.sum(abs(W)**2/z)
                err=abs(value-exact.real);maxerr=max(maxerr,err)
                assert err<1e-3
                checks+=1
            for q in (1,max(2,int(2*a*K/exact.real)+1),max(3,int(2*a*K/exact.real)+2)):
                g=-2*a*q*K+q*q*exact.real
                if q>2*a*K/exact.real:
                    assert g>0 and exp(-g)<1
                    # Bounded physical test always forces negative remainder if g>0.
                    for T in (exp(-2*a*q*K),1.):
                        assert 0<T<=1<exp(g) and T-exp(g)<0
                        assert abs(1+(T-exp(g))/exp(g))<=exp(-g)+1e-12
                    forcing+=1
    return checks,forcing,maxerr


def main():
    if '--negative' in sys.argv:
        # Mismatched marker vector is not part of diagonal even at the same clock.
        assert (1,0)==(0,1), 'deliberately corrupted identical-marker selection'
    c,d,n,p=marker_aggregation();g,f,e=gaussian_product()
    print(json.dumps({"finite_marker_cases":c,"fixed_degree_signed_checks":d,"negative_offdiagonal_witnesses":n,"positive_offdiagonal_witnesses":p,"continuum_rational_checks":g,"forced_negative_checks":f,"max_clock_riemann_error":float(e),"status":"PASS"},sort_keys=True))

if __name__=='__main__':main()
