"""Finite exact and floating sanity guards for TRACE-1554–1558, not native limits."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import argparse
import json
from pathlib import Path
from fractions import Fraction as F
import numpy as np

def verify():
    rng=np.random.default_rng(20261226)
    for _ in range(500):
        xs=[F(int(x),17) for x in rng.integers(-100,101,12)]
        m=sum(xs)/len(xs)
        perm=rng.permutation(len(xs))
        assert sum((xs[i]-xs[j])**2 for i,j in enumerate(perm))<=4*sum((x-m)**2 for x in xs)
    for k in range(8,1000):
        assert F(k*k,16)<= (F(k,4)-1)*F(k,2)
    # Exact rational periodic 41-node fixture, independently constructed.
    N=41; T=5; D=F(N,T)
    gaps=[F(1,4) if j%2 else F(12,7) for j in range(N)]
    factor=F(N)/sum(gaps); gaps=[g*factor for g in gaps]
    x=[F(0)]
    for g in gaps[:-1]:x.append(x[-1]+g)
    ep=[]
    for j,g in enumerate(gaps):
        if g>F(1,2):ep.extend([(x[j]%D,1),((x[j]+g-F(1,2))%D,-1)])
    assert len(ep)==42 and len(set(a for a,s in ep))==42
    assert F(len(ep),T)==F(42,5)
    assert sum(F(s*t,4*T*T) for a,s in ep for b,t in ep if a==b)==F(21,50)
    # Circular log deficit and positive Bregman decomposition.
    maxerr=0.
    for n in (11,23,41):
        x=np.sort(rng.uniform(0,n,n)); y=np.concatenate((x,x+n)); d=0.; b=0.
        f=lambda t:-np.log(2*np.sin(np.pi*t/n))
        for l in range(1,n):
            u=y[l:l+n]-x
            d+=sum(f(u)-f(l))
            b+=sum(f(u)-f(l)+(np.pi/n)/np.tan(np.pi*l/n)*(u-l))
        assert b>=0 and abs(d-b)<1e-8
        maxerr=max(maxerr,abs(d-b))
    # Poisson port bound on exact scalar-return circle.
    for _ in range(200):
        r=.8; t=(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))
        t=t*r/np.linalg.norm(t,2)
        v=np.exp(1j*rng.uniform(0,2*np.pi)); a,b,c,d=t.ravel()
        p=np.linalg.det(t); f=(a-p*v)/(1-d*v)
        assert abs(f)<=r+1e-12
    # Finite simple clustered and clock comparison with common Fourier basis.
    n=123; m=41; s=3
    x=np.arange(n); kc=np.arange(m).repeat(s)*s+np.tile(np.arange(s),m)*1e-8
    clock=np.exp(2j*np.pi*x/n); clustered=np.exp(2j*np.pi*kc/n)
    assert np.max(abs(clock-clustered))<=2*np.pi/m
    return {'paired_variance_exact':500,'count_exact':992,'folded_endpoints':42,'variation':'42/5','mean_times_pi_squared':'21/50','bregman_max_abs_error':maxerr,'port_tests':200,'comparator_dimension':n}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output');a=p.parse_args()
    res=verify(); print(json.dumps(res,indent=2))
    if a.output:Path(a.output).write_text(json.dumps(res,indent=2)+'\n')

