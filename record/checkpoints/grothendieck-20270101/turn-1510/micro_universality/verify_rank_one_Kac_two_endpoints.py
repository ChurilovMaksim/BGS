#!/usr/bin/env python3
"""Finite exact/float controls for rank-one Kac two endpoints; no analytic limits formalized."""
import json
from fractions import Fraction
import numpy as np
from scipy.integrate import quad

rng=np.random.default_rng(20270101)
counts={}; errs={}
def ck(name,a,b,tol=2e-10):
    e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    if not np.isfinite(e) or e>tol:
        raise RuntimeError(f'{name}: error {e}, tolerance {tol}')
    counts[name]=counts.get(name,0)+1
    errs[name]=max(errs.get(name,0.0),e)

def req(name,condition):
    if not condition: raise RuntimeError(name)
    counts[name]=counts.get(name,0)+1

# Positive exact generic telescoping finite masses, rational zero-atom algebra.
for _ in range(160):
    x=rng.integers(1,30,size=int(rng.integers(2,20)))
    p=[Fraction(int(a),int(np.sum(x))) for a in x]
    for M in [0,1,2,len(p)//2,len(p),len(p)+3]:
        a=sum(sum(p[k:]) for k in range(M))
        b=sum(min(m+1,M)*pm for m,pm in enumerate(p))
        req('exact_finite_integrated_survival',a==b)
    l=Fraction(int(rng.integers(0,20)),10); g=Fraction(int(rng.integers(-20,21)),10)
    A=((l-1)**2+g*g)/((l+1)**2+g*g)
    req('exact_zero_atom_detector',0<=A<=1 and A>=(l-1)**2/(l+1)**2 and (A==0)==(l==1 and g==0) and (A==1)==(l==0))

# Actual diagonal unitaries, all labels retained, coherent monitor and series recurrence.
for case in range(64):
    n=int(rng.integers(2,25)); d=int(rng.integers(1,n+1))
    angles=np.arange(d)*2*np.pi/d + rng.uniform(-0.15,0.15,size=d)/d
    angles=np.sort(angles%(2*np.pi))
    lab=np.r_[np.arange(d),rng.integers(0,d,size=n-d)]; rng.shuffle(lab)
    a=np.exp(1j*angles[lab]); v=rng.normal(size=n)+1j*rng.normal(size=n); v=v/np.linalg.norm(v)
    Ustar=np.diag(a.conj()); W=(np.eye(n)-np.outer(v,v.conj()))@Ustar
    state=v.copy(); WW=np.eye(n,dtype=complex); b=[]; un=[]; rec=[]
    wc=np.abs(v)**2
    for M in range(1,65):
        b.append(np.vdot(v,Ustar@state)); state=W@state; WW=W@WW
        un.append(np.dot(wc,a.conj()**M))
        rec.append(un[-1]-sum(rec[k]*un[M-2-k] for k in range(M-1)))
        ck('actual_coherent_first_return_series',b[-1],rec[-1])
        pm=np.abs(b)**2
        ck('initial_port_survival',np.vdot(state,state).real,1-np.sum(pm))
        # For finite truncation include known survival tail beyond M, exactly.
        tr=np.sum(np.arange(1,M+1)*pm)+M*(1-np.sum(pm))
        ck('full_HS_survival',np.linalg.norm(WW,'fro')**2/n,1-tr/n)
        req('causal_Hardy_cap',np.sum(pm) <= 4*np.sum(np.abs(un)**2)+2e-12)
    # Angular identity, each distinct gap one winding, including repeated labels.
    w=np.bincount(lab,weights=wc,minlength=d)
    for j in range(d):
        left=angles[j]; right=angles[(j+1)%d]+(2*np.pi if j==d-1 else 0)
        def wt(t):
            cc=(t-angles)/2
            yy=np.dot(w,1/np.tan(cc)); dy=-.5*np.dot(w,1/np.sin(cc)**2)
            return -2*dy/(1+yy*yy)
        result,err=quad(wt,left,right,epsabs=1e-10,epsrel=1e-10,limit=250)
        ck('distinct_gap_winding',result,2*np.pi,8e-8)
    # Poisson midpoint equality and analytic coefficients on a circle (boundary
    # quadrature may underresolve rare small residues: use finite exact rational
    # radial radii r1, r2 and compare to r1*r2 on boundary away from poles).
    # r chosen away from 1 so series powers truncate super-exponentially.
    theta=2*np.pi*(np.arange(4096)+.314)/4096
    def B(z):
        H=np.sum(w[:,None]*(1+z[None,:]/np.exp(1j*angles[:,None]))/(1-z[None,:]/np.exp(1j*angles[:,None])),axis=0)
        return (H-1)/(H+1)
    for r in [.22,.48,.7]:
        Br=B(r*np.exp(1j*theta)); Bs=B(r*r*np.exp(1j*theta))
        v0=B(np.exp(1j*theta))
        # Exact continuum midpoint follows from Parseval. Grid can be less
        # resolved near extremely narrow angular boundary poles, hence tolerance.
        ck('laplace_Hardy_Parseval',np.mean(abs(Br)**2),np.sum(np.abs(b)**2*r**(2*np.arange(1,len(b)+1))),2e-10)
        ck('poisson_midpoint_boundary',np.mean(abs(Br)**2),np.mean(np.conj(v0)*Bs).real,1e-4)

# Distinct tiny clusters: scaled early mass nearly one, but exact finite Kac
# mean (the full cyclic dimension / N) remains one. We test the first q return
# directly, not the unobservable extremely long tail with a floating clock.
for q,mult in [(7,29),(11,43),(17,61),(29,89),(41,127)]:
    n=q*mult; centers=np.repeat(np.arange(q)*2*np.pi/q,mult)
    split=np.tile(np.linspace(-n**-3,n**-3,mult),q)
    a=np.exp(-1j*(centers+split)); v=np.ones(n,dtype=complex)/np.sqrt(n)
    state=v.copy(); bb=[]
    for j in range(q):
        uv=a*state; amp=np.vdot(v,uv); bb.append(abs(amp)**2); state=uv-v*amp
    req('simple_cluster_early_mass',sum(bb)>1-1e-8)
    req('simple_cluster_first_moment_defect',sum((j+1)/n*x for j,x in enumerate(bb))<.04)
    # If collapsed to exact q-clock, pure monomial first-return B(z)=z^q.
    # Nearly coincident but simple labels keep finite Kac = 1 (not inferred
    # from numerically resolving tiny resonances).
    req('simple_cluster_distinct_finite',len(np.unique(centers+split))==n)
print(json.dumps({'status':'PASS','checks':counts,'max_error':errs,'total':sum(counts.values())},sort_keys=True,indent=2))
