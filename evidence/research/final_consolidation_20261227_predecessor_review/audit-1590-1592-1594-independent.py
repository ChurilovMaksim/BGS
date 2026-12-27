#!/usr/bin/env python3
"""Synthetic independent finite controls of deposited #519 analytic source lemmas.
No native asymptotic or actual huge spectrum computation is made.
"""
import numpy as np
from scipy.special import roots_legendre

# Exact Cauchy force under arbitrary deterministic circle arrays, multiplicities included.
x=np.array([0]*8+[.173]*5+[.38,.49,.5,.61,.77,.91,.934])
N=len(x); s=(np.arange(100000)+.370671)/100000
force=np.mean(1/np.tan(np.pi*(s[:,None]-x[None,:])),axis=1)
errs=[]
for t in [.25,.8,1,3,7]:
    errs.append(abs(np.mean(abs(force)<=t)-2*np.arctan(t)/np.pi))
assert max(errs)<3e-4
print('TRACE1590 Cauchy empirical cdf max',max(errs))

# Full trigonometric B_y(T) soft nonlinear factor in two scaled coordinates.
# Synthetic repeated-clock values, no assertion about actual native trace data.
t=1.5;z=.4
r,w=roots_legendre(120)
p=12*r;wp=12*w; v=5*r;wv=5*w
P,V=np.meshgrid(p,v,indexing='ij');Pwt=wp[:,None]*wv[None,:]
# Orthogonal traceless v vector=(V,-V)/sqrt2; Delta(v)^2=2V^2.
lim=np.exp(-4*np.pi**2*z*z*P**2-4*np.pi**4*z*z*V**4)*2*V**2
limval=np.sum(lim*Pwt)
rel=[]
for S in [10**3,10**5,10**8,10**11]:
    vn=V/(S*t*t)**.25;pn=P/np.sqrt(S)
    y1=pn/2+vn/np.sqrt(2);y2=pn/2-vn/np.sqrt(2)
    B=np.expm1(-2j*np.pi*t*y1)+np.expm1(-2j*np.pi*t*y2)
    b=-z*B/t
    arg=abs(np.expm1(-b))**2
    zpoly=np.where(arg<1,np.exp(S*np.log1p(-np.minimum(arg,1-1e-14))),0)*2*V**2
    val=np.sum(zpoly*Pwt)
    rel.append(val/limval)
assert abs(rel[-1]-1)<2e-4
print('TRACE1590 n=2 scaled true chord-deficit integral ratios',rel)

# Exact arcsine CDF gives unit-window mean count under independent hard-arc cell model.
a=.23; a0=np.sin(np.pi*a)
def cdf(t): return .5+np.arcsin(np.clip(np.sin(np.pi*np.clip(t,-a,a))/a0,-1,1))/np.pi
u=(np.arange(1_000_000)+.3)/1_000_000-.5
stats=[]
for M in [41,41**2,41**3]:
    lam=M*(cdf(u+1/M)-cdf(u))
    stats.append((M,float(lam.mean()),float(np.mean(lam**1.5)),float(np.mean(lam**2))))
assert all(abs(x[1]-1)<2e-3 for x in stats)
assert stats[0][3]<stats[1][3]<stats[2][3]
print('TRACE1592 unit intensity, strict subquadratic vs square smoothing',stats)

# Arbitrarily nonuniform base, guard insertion, exterior force estimate without global density control.
rng=np.random.default_rng(7441)
ratios=[]
for m in [2000,12000,50000]:
    eta=1/np.log1p(m)
    x=np.mod(rng.normal(.45*m,.11*m,m),m)
    # Average cutoff selection (nonuniform base; can take best among fixed cuts).
    cand=np.linspace(0,m,100,endpoint=False)
    dist=lambda t: (t+m/2)%m-m/2
    k=min(cand,key=lambda q:np.count_nonzero(abs(dist(x-q))<2*eta*m))
    x=dist(x-k);inds=abs(x)<eta*m; old=x[inds]; new=eta*m+eta*m*(np.arange(len(old))+.5)/max(1,len(old))
    if not len(old):continue
    s=np.linspace(np.sqrt(eta)*m,m/2,120)
    orig=(np.pi/m)/np.tan(np.pi*(s[:,None]-old[None,:])/m)
    moved=(np.pi/m)/np.tan(np.pi*(s[:,None]-new[None,:])/m)
    # ignore finite near-field s when the asymptotic half-distance guarantee doesn't hold
    safe=np.minimum(abs(dist(s[:,None]-old)).min(axis=1),abs(dist(s[:,None]-new)).min(axis=1))>=.5*np.sqrt(eta)*m
    if safe.any():ratios.append(float(np.max(abs(np.sum((moved-orig)[safe],axis=1)))/eta))
assert not ratios or max(ratios)<20
print('TRACE1594 guard remote force / eta synthetic',ratios)
