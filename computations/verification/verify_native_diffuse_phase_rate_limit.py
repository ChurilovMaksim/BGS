"""Finite exact covariance, Haar arc mass, and synthetic correlated phase bounds."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import itertools
from fractions import Fraction
import json
import numpy as np


def require(cond,msg):
    if not cond:
        raise RuntimeError(msg)


rng=np.random.default_rng(20261228)
checks=dict(covariance=0, correlated_charge=0, arc_mass=0, rate_budget=0,
            critical_velocity=0)
worst=dict(covariance_error=0., correlated_excess=0., arc_excess=0., velocity_error=0.)
for n in (3,4,5,7,9,13):
    B=np.eye(n)[[i for i in range(n) for j in range(n) if i!=j]]-np.eye(n)[[j for i in range(n) for j in range(n) if i!=j]]
    P=np.eye(n)-np.ones((n,n))/n
    cov=B.T@B/len(B)
    e=float(np.max(np.abs(cov-2*P/(n-1))))
    worst["covariance_error"]=max(worst["covariance_error"],e)
    require(e<1e-14 and np.max(np.abs(B.mean(0)))<1e-14,"isotropic pair covariance")
    checks["covariance"]+=1
    # Correlated noise on a fixed random direction, globally Rademacher.
    # Enumerate exactly two independent synthetic pair charges.
    b=(B[:,None,:]+B[None,:,:]).reshape(-1,n)
    for _ in range(10):
        d=rng.uniform(-0.2,0.2,n)
        d=d-d.mean()
        multiplier=np.cos(b@d)
        sq=float(np.dot(d,d))
        err=float(np.mean(np.abs(1-multiplier)))
        bd1=np.sqrt(4*sq/(n-1))
        bd2=2*sq/(n-1)
        worst["correlated_excess"]=max(worst["correlated_excess"],err-min(bd1,bd2))
        require(err<=min(bd1,bd2)+1e-12,"correlated synthetic charge inequality")
        checks["correlated_charge"]+=1

    # Exact angular arc incidence by uniform centers for various weights.
    phase=rng.uniform(-np.pi,np.pi,n)
    w=rng.random(n);w=w/w.sum()
    centers=np.linspace(-np.pi,np.pi,20001,endpoint=False)
    for radius in (0.03,0.1,0.6,1.3,1.99):
        avg=float(np.mean((np.abs(np.exp(1j*phase[:,None])-np.exp(1j*centers[None,:]))<=radius).T@w))
        exact=2/np.pi*np.arcsin(radius/2)
        require(abs(avg-exact)<2e-4,"Haar arc mass")
        excess=radius/np.pi-exact
        worst["arc_excess"]=max(worst["arc_excess"],float(excess))
        require(excess<1e-12,"arc lower bound")
        checks["arc_mass"]+=1

    # Exact covariance against a generic centered projection.
    if n<=9:
        X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        Q,_=np.linalg.qr(X)
        H=Q[:,:2]@Q[:,:2].conj().T
        T=P@H@P
        amp=1/np.sqrt(n)
        d=np.array(list(itertools.product((-1,1),repeat=n)),float)*amp
        lhs=float(np.mean(np.einsum('bi,ij,bj->b',d,T,d).real)/n)
        expected=amp**2/n*np.trace(T).real
        e=abs(lhs-expected)
        worst["velocity_error"]=max(worst["velocity_error"],e)
        require(e<1e-12,"critical covariance")
        checks["critical_velocity"]+=1

# Power-budget implication: for b=N^q, R=N^r, first two sufficient
# exponents must be negative; no q>=1/4 can satisfy both.
for qn in range(0,17):
    q=Fraction(qn,16)
    for rn in range(0,17):
        r=Fraction(rn,16)
        possible=(2*q+r-1<0 and 2*q-r<0)
        require(not possible or q<Fraction(1,4),"single-cut exponent ceiling")
        checks["rate_budget"]+=1
print(json.dumps({"checks":checks,"worst":worst,"status":"PASS"},sort_keys=True))
