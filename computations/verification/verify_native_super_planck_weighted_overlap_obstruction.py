"""Finite rounded cluster mass, simplicity and resonant-clock controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction
import json
import numpy as np


def require(cond,msg):
    if not cond:
        raise RuntimeError(msg)


rng=np.random.default_rng(20261228)
checks=dict(cluster_mass=0, simple=0, resonant_clock=0, exact_clock_count=0, origin_union=0)
worst=dict(cluster_excess=0., lower_cauchy_excess=0., resonance_excess=0., micro_excess=0.)
for n in (9,17,31,51):
    d=max(2,n//3)
    for _ in range(2):
        X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        S,_=np.linalg.qr(X)
        th=rng.uniform(-np.pi,np.pi,n)
        h=np.rint(d*th/(2*np.pi)).astype(int)%d
        alpha=2*np.pi*h/d+np.arange(1,n+1)/n**3
        z=np.exp(1j*alpha)
        p=np.abs(S)**2
        C=p.T@p
        same=h[:,None]==h[None,:]
        mass=float(C[same].sum())
        counts=np.bincount(h,minlength=d)
        lower=float(np.sum(counts**2)/n)
        worst["cluster_excess"]=max(worst["cluster_excess"],lower-mass)
        worst["lower_cauchy_excess"]=max(worst["lower_cauchy_excess"],n/d-lower)
        require(mass>=lower-1e-10 and lower>=n/d-1e-10,"cluster weighted lower bound")
        chords=np.abs(z[:,None]-z[None,:])
        micro=float(C[chords<=1/n].sum())
        worst["micro_excess"]=max(worst["micro_excess"],mass-micro)
        require(micro>=mass-1e-10,"micro cluster inclusion")
        checks["cluster_mass"]+=1
        require(np.min(chords[np.triu_indices(n,1)])>1e-10,"simple decorated spectrum")
        checks["simple"]+=1
        # Exact periodic common-origin indicator sampled on dense grid;
        # compare to deterministic union length bound, allowing quadrature.
        positions=(n*alpha/(2*np.pi))%n
        origin=np.linspace(0,n,40001,endpoint=False)
        ell=0.7
        rel=(positions[:,None]-origin[None,:])%n
        observed=float(np.any(rel<ell,axis=0).mean())
        bound=min(1.,d*(ell+2/(np.pi*n))/n)
        require(observed<=bound+2e-3,"rare clusters origin union")
        checks["origin_union"]+=1
        for m in range(1,2*n):
            if m%d:
                continue
            err=abs(np.mean(z**m)-1)
            worst["resonance_excess"]=max(worst["resonance_excess"],float(err-2*m/n**2))
            require(err<=2*m/n**2+1e-10,"resonant clock")
            checks["resonant_clock"]+=1

# Exact fixed positive-weight subband [7/5,8/5] contains linearly
# many multiples in N/d when a synthetic slowly growing a is used.
for N in (101,1001,10001,100001,1000001,10000001):
    a=max(2,int(N**0.2))
    d=N//a
    lo=(7*N+4)//5
    hi=8*N//5
    count=hi//d-(lo-1)//d
    require(count>=Fraction(N,5*d)-2,"multiple count lower")
    checks["exact_clock_count"]+=1
print(json.dumps({"checks": checks,"worst":worst,"status":"PASS"},sort_keys=True))
