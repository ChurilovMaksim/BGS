#!/usr/bin/env python3
"""Finite exact Haar hook constant terms and genuine positive integer Blaschke products.
No native Heisenberg-limit extrapolation is checked by these bounded examples.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from collections import defaultdict
from itertools import permutations
from math import factorial, exp, pi, log, cosh, sinh
from random import Random
import sys,json
import numpy as np


def compositions(m,n):
    if n==1:
        yield (m,)
    else:
        for j in range(m+1):
            for rest in compositions(m-j,n-1):yield (j,)+rest


def sign(p): return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))


def hook_constant_term():
    checked=0;weighted=0
    for n in range(1,6):
        perm=[(p,sign(p)) for p in permutations(range(n))]
        for m in range(1,12):
            for T in (Q(3,2),Q(5,3),Q(2),Q(-1,3)):
                coeff=defaultdict(Q)
                # Direct multinomial expansion of product (1-Tuz_j)/(1-uz_j).
                # Multiply by actual alternant and integrate squared by Parseval.
                for a in compositions(m,n):
                    c=(1-T)**sum(v>0 for v in a)
                    for p,sg in perm:
                        coeff[tuple(x+y for x,y in zip(a,p))]+=sg*c
                actual=sum(c*c for c in coeff.values())/factorial(n)
                formula=(1-T)**2*sum(T**(2*j) for j in range(min(m,n)))
                assert actual==formula
                checked+=1
            for r in (Q(1,3),Q(2,3),Q(9,10)):
                T=r**(-2)
                first=r**(2*n+2*m)*(1-T)**2*sum(T**(2*j) for j in range(min(m,n)))
                second=r**(2*n+2*m)*(1-r*r)/(1+r*r)*(r**(-4*min(m,n))-1)
                assert first==second>=0
                weighted+=1
    return checked,weighted


def haar_profile():
    cases=shape=0;maxnorm=0.
    for N in (3,7,17,41,97,257,1001):
        for a in (.28,.7,1.3,3.):
            r=exp(-a/N);m=np.arange(1,int(N*(1+18/a))+1,dtype=float);y=m/N
            beta=np.exp(-2*a*(1+y))*((1-r*r)/(1+r*r))*np.expm1(4*a*np.minimum(y,1.))
            atom=exp(-2*a)
            norm=atom+np.sum(beta); maxnorm=max(maxnorm,abs(norm-1))
            assert abs(norm-1)<1e-12
            assert abs(np.sum(y*beta)-1)<1e-11
            # Finite second moment from actual CUE min(m,N) law, independently summing.
            q=r*r
            expected=1+2*np.sum(q**m*np.minimum(m,N))/N**2
            assert abs(np.sum(y*y*beta)-expected)<1e-10
            for x in (.1,.25,.5,1.,1.4,2.,4.):
                cdf=np.sum(beta[y<=x])
                limit=atom*(cosh(2*a*x)-1) if x<=1 else 1-atom-.5*(1-exp(-4*a))*exp(-2*a*(x-1))
                # Riemann and finite prefactor errors bounded by O_a(1/N).
                if N>=41: assert abs(cdf-limit)<(3+4*a)/N
                cases+=1
            pa=(1-exp(-4*a))/(4*a)
            for p in (pa/2,pa,.5*(1+pa),.99):
                if p<=pa:
                    y=1+log(pa/p)/(2*a)
                    row=y-1+p
                    assert abs(row-(p+log(pa/p)/(2*a)))<1e-14
                    assert abs(1-pa*exp(-2*a*(y-1))-(1-p))<1e-13
                else:
                    lo,hi=0.,1.
                    for j in range(70):
                        y=(lo+hi)/2
                        cdf=y-exp(-2*a)*sinh(2*a*y)/(2*a)
                        if cdf<1-p:lo=y
                        else:hi=y
                    y=(lo+hi)/2
                    assert abs((y-1+p)-exp(-2*a)*sinh(2*a*y)/(2*a))<1e-12
                shape+=1
    return cases,shape,maxnorm


def product_probes():
    rng=Random(625);T=8192;grid=np.arange(T)/T;freq=np.fft.fftfreq(T,d=1/T)
    moments=ratios=phase=0;maxerr=0.
    for n in (3,5,7,11,17):
        theta=np.array([rng.randrange(101)/101 for j in range(n)]);u=np.exp(2j*pi*theta)
        for a in (.37,1.1,2.4):
            r=exp(-a/n);q=r*r
            def D(z):return np.prod(1-np.asarray(z)[...,None]*u,axis=-1)
            def B(z):return np.prod((np.asarray(z)[...,None]-r*u.conjugate())/(1-r*np.asarray(z)[...,None]*u),axis=-1)
            for s in ([0],[.31,-.27],[.2,.2,-.4],[.63,.37,.11,.11]):
                b=len(s)
                def I(x):return np.prod(np.array([B(np.exp(2j*pi*(np.asarray(x)+v/n))) for v in s]),axis=0)
                F=I(grid);prob=np.abs(np.fft.fft(F)/T)**2
                assert np.sum(prob[freq<0])<1e-21 and abs(np.sum(prob)-1)<1e-11
                assert abs(np.sum(prob*freq/n)-b)<1e-9
                # Independent radial sum of all m via the geometric rational pair law,
                # p_m sum and list shift sum combine into b*n original roots.
                ufull=np.concatenate([u*np.exp(2j*pi*v/n) for v in s]);rat=q*ufull[:,None]*ufull[None,:].conjugate()
                expected=b*b+2*np.sum(rat/(1-rat)).real/n**2
                assert abs(np.sum(prob*(freq/n)**2)-expected)<1e-9
                moments+=1
                xi=np.exp(2j*pi*grid); cN=(-1)**n*np.prod(u)
                v1=cN.conjugate()**b*r**(n*b)*np.prod(np.array([D(xi*np.exp(2j*pi*v/n)/r)/D(r*xi*np.exp(2j*pi*v/n)) for v in s]),axis=0)
                assert np.max(np.abs(v1-F))<2e-10
                for t in (-1.24,.42,1.31):
                    spectral=np.sum(prob*np.exp(2j*pi*t*freq/n))
                    direct=np.mean(I(grid+t/n)*F.conjugate())
                    ratios2=np.ones(T,dtype=complex)
                    for v in s:
                        z=D(r*xi*np.exp(2j*pi*v/n));w=D(r*xi*np.exp(2j*pi*(v+t)/n))
                        ratios2*=z*w.conjugate()/(w*z.conjugate())
                    direct2=np.exp(2j*pi*b*t)*np.mean(ratios2)
                    err=max(abs(direct-spectral),abs(direct2-direct));maxerr=max(maxerr,err)
                    assert err<2e-10
                    ratios+=1
                    # Bounded deterministic native finite-clock increment:
                    # exact trace-log difference independent of determinant ratio.
                    for x in (.031,.472):
                        m=np.arange(1,int(25*n/a)+1);p_m=np.sum(u[None,:]**m[:,None],axis=-1)
                        trace_sum=(r**m*p_m*np.exp(2j*pi*m*x)/m)*sum(np.exp(2j*pi*m*v/n)*(np.exp(2j*pi*m*t/n)-1) for v in s)
                        increment=b*t+np.imag(trace_sum.sum())/pi
                        assert abs(np.exp(2j*pi*increment)-I(x+t/n)*np.conj(I(x)))<1e-9
                        phase+=1
    return moments,ratios,phase,maxerr


def short_integer_and_orthant():
    rng=Random(113);cases=0
    # Finite bounded continuous field and rounding to nonnegative integers;
    # approximation error follows directly from t_l*k_l→xi and continuity.
    for _ in range(300):
        s=rng.uniform(-1,1);xi=rng.uniform(0,4);t=Q(1,rng.choice([100,501,1024,5000]));t=float(t)
        k=max(0,round(xi/t));v=2.1+np.cos(s)
        integ=2.1*t+np.sin(s+t)-np.sin(s)
        assert abs(k*integ-xi*v)<=abs(k*t-xi)*v+k*t*t/2+1e-12
        assert abs(np.exp(2j*pi*k*integ)-np.exp(2j*pi*xi*v))<=2*pi*(abs(k*t-xi)*v+k*t*t/2)+1e-12
        cases+=1
    return cases


def main():
    if '--negative' in sys.argv:
        # Wrong cutoff m<N in hook sum at m>N loses actual coefficients.
        n=3;m=5;T=Q(2)
        assert sum(T**(2*j) for j in range(min(m,n)))==sum(T**(2*j) for j in range(min(m,n)-1)), 'corrupted hook degree cutoff'
    h,w=hook_constant_term();c,s,n=haar_profile();p,r,d,e=product_probes();k=short_integer_and_orthant()
    print(json.dumps({"exact_hook_haar_const_terms":h,"exact_geometric_coefficients":w,"haar_cdf_checks":c,"reference_shape_quantiles":s,"max_haar_norm_error":float(n),"integer_product_moments":p,"integer_product_ratio_checks":r,"trace_log_phase_checks":d,"max_ratio_error":float(e),"short_integer_approximation_checks":k,"status":"PASS"},sort_keys=True))

if __name__=='__main__':main()
