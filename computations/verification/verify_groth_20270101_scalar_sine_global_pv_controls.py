#!/usr/bin/env python3
"""Finite controls only: log chords, Bernoulli compression Chernoff,
Poisson convolution/derivative and exact finite height difference. No proof of a
point-process theorem, canonical PV, or actual BGS evaluation."""
import json
import math
import sys
import numpy as np
from scipy.integrate import quad


def require(pred, context):
    if not pred:
        raise RuntimeError(f"control failed: {context}")


def c(r, x):
    return r / (math.pi * (r*r+x*x))


def dc(r, x):
    return -2*r*x / (math.pi * (r*r+x*x)**2)


def k(r, x):
    return x / (r*r+x*x)


def drk(r, x):
    return -2*r*x / (r*r+x*x)**2


def main():
    rng=np.random.default_rng(18012027)
    out={}
    counts=0; min_positive=1e9; min_negative=1e9
    for y in np.geomspace(1e-5,25,97):
        for f in np.linspace(0,1,51):
            if f == 0.0 or f == 1.0:
                pl=y*f; mi=-y*f
            else:
                pl=float(np.logaddexp(math.log1p(-f),math.log(f)+y))
                mi=float(np.logaddexp(math.log1p(-f),math.log(f)-y))
            a=pl-y*f; b=mi+y*f
            require(a>=-4e-15 and b>=-4e-15,(y,f,a,b))
            min_positive=min(min_positive,a); min_negative=min(min_negative,b); counts+=1
    out['chords']={'both_signs_cases':counts,'min_positive_gap':min_positive,'min_negative_gap':min_negative}
    # Genuine independent Bernoulli positive-diagonal multiplicative generating
    # function with general weights c_j≤m and exact EΣ Bernoulli*c_j=1.
    # Checks both transform bounds derived by the same chord mechanism.
    counts=0; lo=1e9; hi=1e9
    for m in [0.025,0.07,0.2,0.8,1.3,3.0]:
        n=max(12,math.ceil(8/m))
        for j in range(10):
            w=m*rng.uniform(0.35,1.0,n)
            raw=rng.uniform(0.5,1.5,n)
            p=raw/(w@raw)
            require(np.max(p)<1 and abs(w@p-1)<3e-15,(m,n))
            for y in np.geomspace(1e-4,9,39):
                lam=y/m
                pos=float(np.sum(np.log1p(p*np.expm1(lam*w)))-lam)
                neg=float(np.sum(np.log1p(p*np.expm1(-lam*w)))+lam)
                upper=(math.expm1(y)-y)/m
                lower=(math.expm1(-y)+y)/m
                require(pos<=upper+2e-12 and neg<=lower+2e-12,(m,y,pos,upper,neg,lower))
                lo=min(lo,lower-neg); hi=min(hi,upper-pos); counts+=1
    out['Bernoulli_transform']={'both_signs_cases':counts,'min_upper_slack':hi,'min_lower_slack':lo}
    # Poisson semigroup and derivative convolution, L1 derivative, signs.
    cn=0; err=0.; derr=0.; lerr=0.
    for r in [.17,.5,1.,3.,15.]:
        for y in [-12.,-1.6,-.3,0.,.42,2.,14.]:
            x=r*y
            # dimensionless integration avoids losing very small values at large scale
            cc=quad(lambda u: c(.5,y-u)*c(.5,u),-np.inf,np.inf,epsabs=1e-11,limit=250)[0]/r
            dd=quad(lambda u: dc(.5,y-u)*c(.5,u),-np.inf,np.inf,epsabs=1e-11,limit=250)[0]/r**2
            err=max(err,abs(cc-c(r,x))*r)
            derr=max(derr,abs(dd-dc(r,x))*r*r)
            require(abs(cc-c(r,x))*r<2e-10 and abs(dd-dc(r,x))*r*r<2e-10,(r,y,cc,dd))
            require(abs(drk(r,x)-math.pi*dc(r,x))<5e-14/max(1.,r),(r,x))
            cn+=1
        norm=quad(lambda u:abs(dc(r/2,u)),-np.inf,np.inf,epsabs=1e-11)[0]
        lerr=max(lerr,abs(norm-4/(math.pi*r))*r)
        require(abs(norm-4/(math.pi*r))*r<2e-10,(r,norm))
    out['Poisson_semigroup']={'cases':cn,'scaled_convolution_error':err,'scaled_derivative_error':derr,'scaled_l1_error':lerr}
    # Finite configurations: integrate ∂_R and compare genuine k_R difference;
    # negative sign and using an uncentered derivative are adverse controls.
    cn=0; err=0.; bad=0.; envelope=0.
    for i in range(120):
        b,r=sorted(rng.uniform(.25,7.,2))
        x=rng.uniform(-30,30,30)
        lhs=float(np.sum(k(b,x)-k(r,x)))
        rhs=-quad(lambda s: float(np.sum(drk(s,x))),b,r,epsabs=1e-10)[0]
        err=max(err,abs(lhs-rhs)); bad=max(bad,abs(lhs+rhs))
        require(abs(lhs-rhs)<3e-10,(b,r,lhs,rhs))
        # Elementary bound uses |x|/(x²+b²)≤1/(2b) and (1+x²)/(x²+r²)≤max(1,r^-2).
        cap=abs(r*r-b*b)*max(1.,r**-2)/(2*b)
        actual=float(np.max(np.abs(k(b,x)-k(r,x))*(1+x*x)))
        require(actual<=cap+2e-13,(b,r,actual,cap))
        envelope=max(envelope,actual/cap);cn+=1
    require(bad>1.,bad)
    out['finite_harmonic_difference']={'cases':cn,'max_error':err,'wrong_sign_adverse_error':bad,'max_envelope_fraction':envelope}
    print(json.dumps({'scope':'finite numerical controls only','status':'PASS',**out},sort_keys=True,indent=2))

if __name__ == '__main__':
    main()
