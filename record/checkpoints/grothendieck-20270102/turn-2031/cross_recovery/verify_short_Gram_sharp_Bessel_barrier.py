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


def one(N,L):
    R=4*L+1
    C=R*((3*N)//(4*R))
    M=N-C
    x=2*np.pi*(np.arange(N)+.5)/N
    actual=x+0.07/np.log(N)*np.sin(x)+0.03/np.log(N)*np.cos(2*x)
    delta=discrepancy(actual)
    inc=np.arange(1,C//R+1)*N**-3/(C//R+1)
    centers=2*np.pi*np.arange(R)/R
    core=(centers[:,None]+inc[None,:]).ravel()
    ks=np.arange(1,2*L,dtype=float)
    T=np.exp(1j*ks[:,None]*actual).sum(axis=1)
    Ctr=np.exp(1j*ks[:,None]*core).sum(axis=1)
    need(np.max(np.abs(Ctr))<1e-10*N,'core short roots of unity')
    vp=2*np.maximum(0,1-ks/(2*L))-np.maximum(0,1-ks/L)
    a=vp*(T-Ctr)/M
    need(2*np.abs(a).sum()<.5,'reservoir density positive')
    theta0=2*np.pi*(np.arange(M)+.731)/M
    theta=theta0.copy()
    for _ in range(16):
        e=np.exp(-1j*ks[:,None]*theta)
        rho=1+2*np.real(np.sum(a[:,None]*e,axis=0))
        integ=theta+2*np.real(np.sum(a[:,None]*(e-1)/(-1j*ks[:,None]),axis=0))
        theta-=(integ-theta0)/rho
    cmp=np.r_[theta,core]
    low=np.exp(1j*ks[ks<=L,None]*cmp).sum(axis=1)
    err=np.max(np.abs(low-T[ks<=L]))
    need(err<1e-9*N,'actual low trace interpolation')
    ds=discrepancy(cmp)
    need(ds<=3*delta+4/R+5/N,'macro discrepancy')
    ms=[m for m in range(math.ceil(11*N/8),math.floor(13*N/8)+1) if m%R==0]
    # Sample actual full traces across selected multiples in largest case;
    # all core multiples use exact common-factor trace (no large matrix sum).
    actuals=ms if N<=4001 else np.unique(np.linspace(ms[0],ms[-1],31,dtype=int)//R*R)
    actuals=[m for m in actuals if m in ms]
    vals=[]
    for m in actuals:
        ctrace=R*np.exp(1j*m*inc).sum()
        t=ctrace+np.exp(1j*m*theta).sum()
        need(abs(ctrace-C)<C*m*N**-3+1e-8,'core coherence')
        need(abs(t)>=C-M-C*m*N**-3-1e-7,'reverse triangle lower bound')
        vals.append(abs(t)/N)
    lower=4*len(ms)*(max(0,C-M-2*C/N**2)/N)**2
    need(lower>0,'nontrivial band lower')
    return dict(N=N,L=L,R=R,C=C,source_discrepancy=delta,comparison_discrepancy=ds,
                low_error=float(err),multiples=len(ms),sampled=len(vals),min_trace_ratio=float(min(vals)),V_lower=lower,
                normalized_lower=lower/(N/R))


out=[one(N,L) for N,L in [(401,1),(1681,2),(4001,3),(68921,3)]]
print(json.dumps(dict(cases=out,scope='toy input empirical low-clock interpolation, finite root-of-unity cluster and canonical lower bound; not actual native spectrum'),indent=2))
