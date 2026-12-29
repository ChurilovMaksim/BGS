#!/usr/bin/env python3
"""Finite shear-log, simultaneous-chord Jensen, cap and scale controls.
Does not numerically resolve the actual literal logarithmic norm gap."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json
from itertools import product
import numpy as np


def require(ok, label):
    if not ok:
        raise ValueError(label)


NORMALS=[np.array([1.,0.]),np.array([0.,1.]),np.array([1.,1.])/np.sqrt(2),
         np.array([1.,-1.])/np.sqrt(2)]
S0=.001


def shears(z):
    out=[]
    for n in NORMALS:
        b=np.array([-n[1],n[0]])
        # Normalized direction corresponding to integer linear phase.
        n0=n*(np.sqrt(2) if np.count_nonzero(n)>1 else 1)
        for phase in (0,np.pi/2):
            for sign in (-1,1):
                s=sign*S0*np.cos(2*np.pi*np.dot(n0,z)+phase)
                out.append(np.eye(2)+s*np.outer(b,n))
    return np.array(out)


def stretch():
    rng=np.random.default_rng(5170);mn=1.;pairmn=1.;cases=0
    for _ in range(12000):
        z=rng.random(2);u=rng.normal(size=2);u/=np.linalg.norm(u)
        D=shears(z)
        norms=np.linalg.norm(D@u,axis=1)
        logs=np.log(norms)
        val=np.mean(logs)
        require(val>S0*S0/32,'uniform signed phase-shear averaged log stretch')
        # The second vector is allowed an entirely different base point and
        # direction. Jensen with starting weights controls combined stretch.
        z2=rng.random(2);v=rng.normal(size=2);v/=np.linalg.norm(v)
        eta=rng.random();nv=np.linalg.norm(shears(z2)@v,axis=1)
        combined=.5*np.log(eta*norms**2+(1-eta)*nv**2)
        require(np.min(combined-eta*logs-(1-eta)*np.log(nv))>-1e-14,
                'combined-chord logarithmic Jensen')
        pairmn=min(pairmn,float(np.mean(combined)))
        mn=min(mn,float(val));cases+=1
    return {'samples':cases,'minimum_log_stretch':mn,'minimum_pair_log_stretch':pairmn}


def cap(R,delta,r0):
    # A monotone C1 profile for a finite constituent test:
    # chi=1 below 1/2, 0 above 1, smoothstep in between.
    rr=np.geomspace(delta,r0,4097)
    t=np.clip(2*R/rr-1,0,1)
    chi=1-3*t*t+2*t*t*t
    return -np.sum((chi[1:]+chi[:-1])*.5*np.diff(np.log(rr)))


def caps():
    delta=1e-6;r0=.01;B=2.
    r=np.geomspace(delta/B**2,r0*B**2,180)
    errors=[]
    for R in r:
        for q in (1/B,1.1,B):
            a=cap(R,delta,r0);b=cap(q*R,delta,r0)
            require(abs(b-a)<=abs(np.log(q))+1e-7,'capped log Lipschitz')
            if B*delta<=R<=r0/(2*B):
                errors.append(abs((b-a)-np.log(q)))
                require(errors[-1]<1e-6,'exact middle log stretch')
    return {'middle_cases':len(errors),'maximum_quadrature_error':max(errors)}


def covariance_scaling():
    # Fixed exponent arithmetic using scaled relative Fourier bound r^-q.
    # δ=N^-2/5, cutoff N^3/5. Compare the three asymptotic error terms.
    for n in (10**5,10**10,10**15):
        d=n**(-.4);k=n**.6
        require(abs(n**-2*d**-3/n**(-.8)-1)<1e-10,'Moyal scale')
        require(abs(n**-.5/d/n**(-.1)-1)<1e-10,'anti-Wick scale')
        require(abs(n/k**2/n**(-.2)-1)<1e-10,'ambiguity scale')
    return 3


if __name__=="__main__":
    print(json.dumps({'stretch':stretch(),'caps':caps(),'scales':covariance_scaling(),'status':'PASS'},sort_keys=True))
