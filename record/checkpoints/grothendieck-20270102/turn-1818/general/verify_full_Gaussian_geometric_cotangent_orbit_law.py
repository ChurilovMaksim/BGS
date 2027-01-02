#!/usr/bin/env python3
"""Positive trace-deficit cutoff, centered rank-one tail and bare Gaussian moment controls."""
import json, math
import numpy as np
rng=np.random.default_rng(20270102)
counts={}; maxerr={}
def adj(x): return x.conj().T
def upper(k,x,y,tol=4e-9):
    counts[k]=counts.get(k,0)+1;maxerr[k]=max(maxerr.get(k,0),float(np.max(np.asarray(x)-np.asarray(y))))
    if np.any(np.asarray(x)>np.asarray(y)+tol*np.maximum(1,np.abs(y))):raise RuntimeError((k,x,y))
def equal(k,x,y,tol=4e-9):
    counts[k]=counts.get(k,0)+1;err=float(np.max(np.abs(np.asarray(x)-np.asarray(y))))
    maxerr[k]=max(maxerr.get(k,0),err)
    if not np.allclose(x,y,atol=tol,rtol=tol):raise RuntimeError((k,err))
for n in range(2,26):
  for j in range(10):
    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); A=X@adj(X); A*=n/np.trace(A).real
    if j%2==0:A[0,0]+=n*2 # explicit macroscopic identity mode, removed.
    C=np.diag(rng.random(n)); P=np.eye(n);P[0,0]=0
    Ac=P@A@P;Cc=C@Ac@C
    deficit=np.trace(Ac-Cc).real
    equal("trace_deficit",deficit,np.trace((np.eye(n)-C@C)@Ac).real)
    norm=np.linalg.svd(Ac-Cc,compute_uv=False).sum()
    upper("trace_norm_cutoff",norm,2*np.sqrt(max(0,deficit)*np.trace(Ac).real))
    v=rng.normal(size=n)+1j*rng.normal(size=n)
    if j%2==0:v[0]*=n
    R=np.outer(v,v.conj())-A; Rc=P@R@P
    upper("rank_two_removal",np.linalg.matrix_rank(R-Rc,1e-8),2)
    ea=np.linalg.eigvalsh(Ac); er=np.linalg.eigvalsh(Rc)
    neg=-np.minimum(er,0).sum()
    upper("centered_negative_upper",neg,np.trace(Ac).real)
    upper("centered_negative_lower",np.trace(Ac).real-ea[-1],neg)
    for H in [.1,1.,2.,5.,10.]:
      upper("negative_tail_count",sum(er<-H),np.trace(Ac).real/H+1e-8)
      # rank-one positive addition cannot increase negative tail count
      upper("negative_tail_interlace",sum(er<-H),sum(ea>H))
# Exact bare singular formula, Gaussian p2 contribution, and finite log-growth bound.
H=math.log(3+2*math.sqrt(2))
bare=[]
for j in range(0,18):
    a=math.cosh(j*H); b=math.sinh(j*H)
    Sj=np.array([[a,np.sqrt(2)*b],[b/np.sqrt(2),a]])
    sig=np.linalg.svd(Sj,compute_uv=False)[0]
    moment=1/(sig+1/sig)
    eqval=1/math.sqrt(4+4.5*b*b)
    equal("bare_gaussian_p2",moment,eqval)
    bare.append(moment)
full=.5+2*sum(1/math.sqrt(4+4.5*math.sinh(j*H)**2) for j in range(1,100))
equal("bare_p2_constant",full,.8831935575347787)
# Gaussian cutoff trace formula finite orbit sample monotonicity on test functions.
# Evaluate S_w by stable/unstable eigenbasis without raising a huge matrix to big powers.
S=np.array([[3.,4.],[2.,3.]])
vals,V=np.linalg.eig(np.linalg.inv(S).T); scale=np.log(vals)
for j in range(100):
    xi=rng.normal(size=2)
    amp=np.linalg.inv(V)@xi
    orbit=np.array([V@(amp*np.exp(scale*d)) for d in range(-50,51)])
    ws=np.exp(-np.pi*np.sum(orbit**2,axis=1)); Sg=ws.sum()
    log_bound=8*(1+sum(max(0,-math.log(max(abs(z),1e-200))) for z in amp))
    upper("log_orbit_bound",Sg,log_bound)
    prev=0
    for L in [1.1,2.,4.,8.,16.]:
        radii=np.linalg.norm(orbit,axis=1)
        SL=ws[(radii>1/L)&(radii<L)].sum()
        upper("cutoff_domination",SL,Sg)
        upper("cutoff_monotone",prev,SL);prev=SL
print(json.dumps({"checks":counts,"maxerr":maxerr,"bare_p2":full,"bare_terms_first18":bare},indent=2))
