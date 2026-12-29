#!/usr/bin/env python3
"""Finite factor identities, envelope and coarse-cluster scale controls."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
import json
import math
import random


def rational_unit(t):
    return (1-t*t)/(1+t*t),2*t/(1+t*t)

def exact_identity():
    count=0
    for r in (F(1,3),F(2,3),F(9,10),F(99,100)):
        for c in (r,(1+r)/2,F(1)):
            for u in (-2,-1,F(-1,7),0,F(1,3),1,3):
                X,Y=rational_unit(F(u))
                for v in (-1,F(-1,11),0,F(1,17),2):
                    C,S=rational_unit(F(v))
                    Z=X*C-Y*S
                    q=r+1/r-2*X
                    gamma=r+1/r-c-1/c
                    z=(2*(X-Z)-gamma)/q
                    lhs=(1+c*c-2*c*Z)/(1+r*r-2*r*X)
                    rhs=c/r*(1+z)
                    assert lhs==rhs and 1+z>=0 and gamma>=0
                    count+=1
    return count


def envelope(N,a,c,delta,y):
    r=math.exp(-a/(2*N))
    th=y/N;phi=delta/N
    q=(1-r)**2/r+4*math.sin(th/2)**2
    gamma=(1-r)**2/r-(1-c)**2/c
    G=N*N*gamma
    n=4*math.sin(th+phi/2)*math.sin(phi/2)
    z=(n-gamma)/q
    E=max(z,0.)
    A=6/min(a*a/16,4/math.pi**2)
    assert E<=A*abs(delta)/(1+abs(y))+1e-10
    if G>0 and delta**2<=G/2 and abs(delta)>0 and E>1e-11:
        assert abs(y)>G/(4*abs(delta))-1e-7
        assert E<=math.pi**2*abs(delta)/abs(y)+1e-10
        assert E<=4*math.pi**2*delta**2/G+1e-10
    return E


def envelope_checks():
    rng=random.Random(778941)
    count=0
    for N in (41,1009,1681,68921,100000):
        for a in (.25,1.,2.,5.):
            r=math.exp(-a/(2*N))
            for frac in (0.,.1,.5,1.):
                c=r+(1-r)*frac
                for delta in (-.9,-.05,-.001,0.,.0004,.05,.4):
                    for y in (0.,.001,a/2,1.,10.,math.pi*N,-.5,-5.,
                              *(rng.uniform(-math.pi*N,math.pi*N) for _ in range(5))):
                        envelope(N,a,c,delta,y)
                        count+=1
    return count


def mean_controls():
    # Finite quadrature of nonnegative envelope for actual center variable.
    # This illustrates the analytic one-mark integral; no spectrum is randomized as physics.
    count=0
    for N in (41,73,137):
        for a in (.5,2.):
            r=math.exp(-a/(2*N))
            for frac in (0.,.5,1.):
                c=r+(1-r)*frac
                for delta in (.04,.2):
                    K=4096
                    # Integrating each center-shifted summand separately: translation leaves exact integral.
                    E=sum(envelope(N,a,c,delta,(-math.pi+2*math.pi*(j+.5)/K)*N)
                          for j in range(K))*N/K
                    A=6/min(a*a/16,4/math.pi**2)
                    assert E<=2*A*delta*math.log(2*N)+1e-8
                    count+=1
    return count


def cluster_controls():
    # Base single cluster determinant (1-z)^M, replicated comparison only.
    count=0
    for M in (1000,10000,100000,1000000):
        a=2.
        for b in (0.,.5,1.):
            r=math.exp(-a/(2*M));c=math.exp(-b/M)
            G=M*M*((1-r)**2/r-(1-c)**2/c)
            if b<1:
                delta=2*math.sqrt(math.log(M)/M)
                K=4*math.pi**2*(1+G)
                # For finite controls use larger M where y/M is genuinely small.
                if 2*K/(M*delta)>.1:
                    continue
                ys=[K/delta,1.5*K/delta,2*K/delta]
            else:
                delta=10*math.log(M)/M
                ys=[a/2,3*a/4,a]
            for y in ys:
                q=(1-r)**2/r+4*math.sin(y/(2*M))**2
                n=4*math.sin((y+delta/2)/M)*math.sin(delta/(2*M))
                z=(n-G/(M*M))/q
                assert z>0
                scaled=math.log(c/r)+math.log1p(z)
                if b<1:
                    assert scaled>=1e-5*delta**2
                else:
                    assert scaled>=.01*delta
                count+=1
    return count


def main():
    print(json.dumps({"exact_rational_factor_identities":exact_identity(),
                      "numerical_envelope_controls":envelope_checks(),
                      "origin_mean_quadrature_controls":mean_controls(),
                      "nonnative_cluster_scale_controls":cluster_controls(),
                      "scope":"finite kernels and cluster-scale controls, not native asymptotic proof"},
                     sort_keys=True))
if __name__=="__main__":
    main()
