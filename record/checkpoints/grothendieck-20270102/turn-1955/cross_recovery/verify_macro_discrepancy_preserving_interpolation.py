import json
import math
import numpy as np


def need(x, why):
    if not x:
        raise RuntimeError(why)


def discrepancy(x):
    y=np.sort(np.mod(x,2*np.pi))/(2*np.pi)
    n=len(y)
    d=np.r_[0,np.arange(n)/n-y,np.arange(1,n+1)/n-y]
    return float(d.max()-d.min())


def case(N,L,c):
    x=2*np.pi*(np.arange(N)+.5)/N
    actual=x+0.22/np.log(N)*np.sin(x)+0.07/np.log(N)*np.cos(2*x)
    delta=discrepancy(actual)
    r=int(c*math.sqrt(N))
    M=N-r
    cluster=np.arange(1,r+1)*N**-3/(r+1)
    ks=np.arange(1,2*L,dtype=float)
    T=np.exp(1j*ks[:,None]*actual).sum(axis=1)
    C=np.exp(1j*ks[:,None]*cluster).sum(axis=1)
    vp=2*np.maximum(0,1-ks/(2*L))-np.maximum(0,1-ks/L)
    need(np.max(np.abs(vp[ks<=L]-1))<1e-14,'de la Vallee Poussin multiplier')
    a=vp*(T-C)/M
    need(2*np.abs(a).sum()<.5,'rho positivity finite threshold')
    t0=2*np.pi*(np.arange(M)+.5)/M
    theta=t0.copy()
    for _ in range(16):
        e=np.exp(-1j*ks[:,None]*theta)
        rho=1+2*np.real(np.sum(a[:,None]*e,axis=0))
        integ=theta+2*np.real(np.sum(a[:,None]*(e-1)/(-1j*ks[:,None]),axis=0))
        theta-=(integ-t0)/rho
    cmp=np.r_[theta,cluster]
    delta_cmp=discrepancy(cmp)
    bound=3*delta+4*r/N+2/N
    need(delta_cmp<=bound+1e-12,'comparison discrepancy')
    low=np.exp(1j*ks[ks<=L,None]*cmp).sum(axis=1)
    err=np.max(np.abs(low-T[ks<=L]))
    need(err<1e-9*N,'actual short data')
    return dict(N=N,L=L,c=c,source_discrepancy=delta,comparison_discrepancy=delta_cmp,
                bound=bound,low_error=float(err),min_density_bound=float(1-2*np.abs(a).sum()))


out=[case(N,L,c) for N,L,cs in [(401,1,[0.,.5]),(1681,2,[0.,.75]),(4001,2,[0.,.75,1.5]),(68921,3,[0.,.75,1.5,2.])]
         for c in cs]
print(json.dumps(dict(cases=out,scope='nonnative toy input empirical direction; exact formulas checked numerically'),indent=2))
