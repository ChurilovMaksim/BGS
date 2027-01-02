import json
import math
from fractions import Fraction
import numpy as np


def need(x, why):
    if not x:
        raise RuntimeError(why)


def quantile_case(N, L, c):
    r = int(c * math.sqrt(N))
    M = N-r
    small = np.arange(1,L+1,dtype=float)
    eps = 1/(15*math.log(N))
    T = N*eps*small*np.exp(1j*small*0.731)
    cluster = np.arange(1,r+1,dtype=float)*N**-3/(r+1)
    C = np.exp(1j*small[:,None]*cluster).sum(axis=1)
    a = (T-C)/M
    theta0 = (np.arange(M)+.5)*2*math.pi/M
    theta = theta0.copy()
    # Analytic normalized inverse CDF by Newton; density near 1.
    def rho(x):
        return 1+2*np.real(np.sum(a[:,None]*np.exp(-1j*small[:,None]*x),axis=0))
    def primitive(x):
        # 2πF(x)
        return x+2*np.real(np.sum(a[:,None]*(np.exp(-1j*small[:,None]*x)-1)/(-1j*small[:,None]),axis=0))
    need(2*np.abs(a).sum()<.5,'density lower bound')
    for _ in range(16):
        theta -= (primitive(theta)-theta0)/rho(theta)
    need(np.max(np.abs(primitive(theta)-theta0))<1e-12,'inverse quantile error')
    need(np.min(np.diff(theta))>0,'bulk distinct')
    if r:
        need(cluster[-1]<theta[0],'cluster separation')
    low = np.exp(1j*small[:,None]*theta).sum(axis=1)+C
    low_err = np.max(np.abs(low-T))
    need(low_err<1e-9*N,'low clock matching')
    m0=math.ceil(1.25*N)
    m1=math.floor(1.75*N)
    all_m=np.arange(m0,m1+1)
    full=N<=4001
    ms=all_m if full else np.unique(np.linspace(m0,m1,43,dtype=int))
    p=[]
    maxbulk=0.
    maxvariation=0.
    mindenom=2.
    tvbound=0.
    analytic_rho_prime=2*np.dot(small,np.abs(a))
    dtheta=np.diff(np.r_[theta,theta[0]+2*math.pi])
    # Variation bound from f'' = -(2π)^2 rho'/rho^3.
    fb=(2*math.pi)**2*analytic_rho_prime/(1-2*np.abs(a).sum())**3
    for m in ms:
        z=np.exp(1j*m*theta)
        delta=m*dtheta
        denom=np.exp(1j*delta)-1
        dmin=np.min(np.abs(denom))
        mindenom=min(mindenom,float(dmin))
        need(dmin>.25,'canonical band separated from increments pole')
        inv=1/denom
        via=np.sum(z*(np.roll(inv,1)-inv))
        bulk=np.sum(z)
        need(abs(via-bulk)<1e-8*N,'exact cyclic telescoping')
        variation=np.abs(delta-np.roll(delta,1)).sum()
        maxvariation=max(maxvariation,float(variation))
        bound=m/M*fb
        tvbound=max(tvbound,bound)
        need(variation<=bound+1e-7*N,'variation integral bound')
        maxbulk=max(maxbulk,float(abs(bulk)))
        pc=np.exp(1j*m*cluster).sum()
        need(abs(pc-r)<=r*m*N**-3+1e-9,'cluster trace')
        p.append(bulk+pc)
    w=16*np.maximum(0,1-4*np.abs(ms/N-1.5))**2
    V=float(np.dot(w,np.abs(p)**2)/N**2) if full else None
    if full:
        explicit=float(np.sum(w)*r*r/N**2)
        err=float(np.sum(w)*(2*r*maxbulk+maxbulk**2+1e-5)/N**2)
        need(abs(V-explicit)<err+1e-9,'canonical finite square bound')
    return dict(N=N,L=L,c=c,r=r,low_error=float(low_err),full=full,V=V,
                maxbulk=maxbulk,min_denom=mindenom,maxvariation=maxvariation,tvbound=tvbound)


def hyperplane_case(N):
    # Rational centers can coincide. A generic rational direction chosen via
    # large base ensures every positive multiplier difference separates.
    clocks=[1]+list(range(math.ceil(1.25*N),math.floor(1.75*N)+1))
    clocks=list(dict.fromkeys(clocks))
    B=4*max(clocks)+5
    direction=[B**j for j in range(N)]
    center=[Fraction((j%3)-1,7) for j in range(N)]
    avoid=set()
    freqs=[(m,i,j) for m in clocks for i in range(N) for j in range(N) if i!=j]
    # The direction values are distinct by signed base dominance (check).
    gs=[m*(direction[i]-direction[j]) for m,i,j in freqs]
    need(len(set(gs))==len(gs),'generic direction')
    cs=[m*(center[i]-center[j]) for m,i,j in freqs]
    for i in range(N):
        avoid.add(-center[i]/direction[i])
    for i in range(len(gs)):
        avoid.add(-cs[i]/gs[i])
        for j in range(i):
            avoid.add((cs[j]-cs[i])/(gs[i]-gs[j]))
    # Pick a rational line step in arbitrarily small box.
    epsilon=Fraction(1,10**18)
    denom=10**22*max(direction)
    s=next(Fraction(q,denom) for q in range(1,len(avoid)+2) if Fraction(q,denom) not in avoid)
    omega=[center[i]+s*direction[i] for i in range(N)]
    need(max(abs(omega[i]-center[i]) for i in range(N))<epsilon,'small rational adjustment')
    need(all(omega),'nonzero frequencies')
    vals=[m*(omega[i]-omega[j]) for m,i,j in freqs]
    need(len(vals)==len(set(vals)) and all(vals),'cross-clock differences')
    return dict(N=N,coincidence_hyperplanes=len(avoid),distinct_frequencies=len(vals))


cases=[]
for N,L,cs in [(101,1,[0.,.25]),(401,1,[0.,.25,.5]),(1681,1,[0.,.5,.75]),(4001,1,[0.,.75,1.5]),(68921,3,[0.,.75,1.5,2.0])]:
    for c in cs:
        cases.append(quantile_case(N,L,c))
out=dict(quantile_cases=cases,hyperplane_cases=[hyperplane_case(n) for n in [3,5,7,9]],
         scope="finite nonnative trace interpolation, cyclic arithmetic, rational hyperplane avoidance; no analytic LW formalization")
print(json.dumps(out,indent=2))
