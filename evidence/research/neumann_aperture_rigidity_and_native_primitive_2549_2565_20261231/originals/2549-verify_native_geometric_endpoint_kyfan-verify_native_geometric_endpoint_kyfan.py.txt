#!/usr/bin/env python3
"""Finite spectral-filter, true nonlinear Gabor product, and gap countercontrols; not asymptotic proof."""
if not __debug__:raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
import json, math
from collections import Counter
import numpy as np
rng=np.random.default_rng(216355);counts=Counter();errors=Counter();neg=Counter()
def ck(key,x,t=1e-10):
    counts[key]+=1;errors[key]=max(errors[key],float(abs(x)))
    if not abs(x)<=t: raise AssertionError((key,x,t))
def unit(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q@np.diag(np.diag(r)/abs(np.diag(r)))
def adj(x):return x.T.conj()
def tn(x):return np.sum(np.linalg.svd(x,compute_uv=False))
def filt(s,x):
    w,V=np.linalg.eigh(s);w=np.maximum(w,0);return (V*(w**2/(w+x)))@adj(V)
def truecheck():
 for n in (3,5,8,13,23):
    for it in range(13):
       v=unit(n); w=unit(n); p=np.exp(-np.linspace(0,rng.uniform(1,20),n));p/=sum(p)
       if it%3==0:p[-n//3:]=0;p/=sum(p)
       q=np.roll(p,1); q=(q+.25*rng.random(n));q/=sum(q)
       A=(v*p)@adj(v);C=(w*q)@adj(w)
       if it%4==0:C=w@A@adj(w)
       for l in (1e-7,.0002,.04,.5,7.):
         a,b=filt(A,l),filt(C,l)
         res=np.linalg.solve(A+l*np.eye(n),(C-A)@np.linalg.inv(C+l*np.eye(n)))
         ck('noncommuting resolvent difference',np.linalg.norm(a-b-(A-C)-l*l*res),2e-8)
         ck('trace-Lipschitz independent of scale',max(0,tn(a-b)-2*tn(A-C)))
         ck('functional covariance',np.linalg.norm(w@a@adj(w)-filt(w@A@adj(w),l)))
         if it%4==0:
            den=np.trace(a).real
            ck('normalized trace defect cost',max(0,tn((a-b)/den)-2*tn(A-C)/den))
         # ordinary HS operation with explicit unobserved ancillary column; exact chosen marginal.
         X=(v*np.sqrt(p))@adj(w); G=(v*np.sqrt(p/(p+l)))@adj(v);Y=G@X
         ck('purified positive function marginal',np.linalg.norm(Y@adj(Y)-a))
         # Compare a discontinuous eigenprojection: stable f is needed.
       a=1/3;z=1e-6
       if n==3:
         E=np.diag([a+z,a-z,a]);B=w@E@adj(w)
         P=v[:,0:1]@adj(v[:,0:1]); A=v@E@adj(v);Q=w[:,0:1]@adj(w[:,0:1])
         neg['sharp spectral projector not uniformly trace-Lipschitz']+=int(tn(P-Q)>1e4*tn(A-B))
def crosscheck():
 for n,b in ((5,8),(9,17),(14,22),(19,31),(23,34)):
    for it in range(14):
      # Schmidt vectors may be arbitrarily oriented, remaining factors include unrestricted purification.
      v=unit(n);w=unit(b)[:,:n];p=np.exp(-np.arange(n)*rng.uniform(.13,.5));p/=sum(p)
      x=(v*np.sqrt(p))@adj(w);H=max(1,n//5);L=max(H+1,(2*n)//3)
      xh=(v[:,:H]*np.sqrt(p[:H]))@adj(w[:,:H]);xl=(v[:,L:]*np.sqrt(p[L:]))@adj(w[:,L:])
      A=unit(n)@np.diag(rng.random(n))@unit(n); B=unit(b)@np.diag(rng.random(b))@unit(b)
      cross=np.vdot(xh,A@xl@B.T); ck('product contraction on arbitrary entangled tail',max(0,abs(cross)**2-H*max(p[L:],default=0)))
      neg['undephased cross can be nonzero']+=int(abs(cross)>1e-8)
      PH=v[:,:H]@adj(v[:,:H]);rho=xl@adj(xl)
      ck('signed cross to positive endpoint trace',max(0,abs(cross)**2-np.trace(adj(A)@PH@A@rho).real))
      # Actual strongly correlated transformations, multiple discrete Weyl factors are not needed in this algebra test.
      l=np.sqrt(p[H-1]*p[L]);gv=(v*np.sqrt(p/(p+l)))@adj(v);YL=gv@x
      err=np.linalg.norm(YL-xh)**2;rat=p[H-1]/p[L]
      ck('multiplicative soft and hard head distance',max(0,err-(1/rat+sum(p[H:L])+1/np.sqrt(rat))))
      ck('soft-tail smallness',max(0,np.linalg.norm((np.eye(n)-PH)@YL)**2-sum(p[H:L])-1/np.sqrt(rat)))
      ck('soft-head nonvanishing mass',max(0,sum(p[:H])/(1+1/np.sqrt(rat))-np.linalg.norm(YL)**2))
def indexing():
 for m in (3,7,23,92,203,312,907,1961,6667):
   for j in (2,4,7,13):
    p=np.sort(rng.pareto(.6,m)+.01)[::-1];p/=sum(p)
    for D in (1,2,m//2):
      mass=sum(p[:D]);L=4*D/mass;B=4.
      # Use many actual gaps, not just fixed sample. Empty gaps/intrinsically partial head ok.
      cuts=np.geomspace(L,L*B**j,j+1);mid=[sum(p[(p<=1/a)&(p>1/b)]) for a,b in zip(cuts[:-1],cuts[1:])];yy=int(np.argmin(mid));H=cuts[yy]
      ck('disjoint spectral mass selecting a buffer',max(0,mid[yy]-1/j))
      ck('partial KyFan mass survives not all norm',max(0,.75*mass-sum(p[p>1/H])))
 for n in (6.,20.,40.,200.,1000.):
    for d in (1,2,3,7):
      N=np.exp(min(n,50)*2);rho=np.exp(-min(n,50));nn=np.log(1/rho);new=np.log(1/((1+nn)*rho))
      ck('Planck smoothing rank exponent slack',max(0,nn/2-new))
      for T in (d,2*d-1,2*d,3*d+1,19*d+2):
       if T<d:continue
       k,r=divmod(T,d); lens=[d]*(k-1)+[d+r]
       ck('ragged block exact count',sum(lens)-T)
       ck('ragged block allowed window',max(0,d-min(lens),max(lens)-2*d))
def spectral_endpoint_events():
 # Exact probability mass of coordinate-star union, including unrestricted spectators and signed zero.
 for d,n in ((2,4),(2,6),(3,3)):
    shape=(n,)*(2*d);p=rng.random(shape);p/=p.sum()
    for _ in range(10):
      hit=rng.integers(0,n,size=2*d); sheets=np.indices(shape);event=(sheets==hit.reshape((2*d,)+(1,)*(2*d))).any(axis=0)
      masses=np.array([p.sum(axis=tuple(j for j in range(2*d) if j!=i))[h] for i,h in enumerate(hit)])
      ck('high-rank union covers without spectator independence',max(0,p[event].sum()-sum(masses)))
 # Nonzero rank-one fraction inside arbitrarily high rank; naive global rank gate fails.
 for n in (11,23,47):
     p=np.r_[.21, np.full(n-1,.79/(n-1))]
     neg['full-rank but owns positive rank-one head']+=int(np.sum(p>0)==n and p[0]>.2)
truecheck();crosscheck();indexing();spectral_endpoint_events()
if any(neg[k]<3 for k in ('sharp spectral projector not uniformly trace-Lipschitz','undephased cross can be nonzero','full-rank but owns positive rank-one head')):raise AssertionError(neg)
print(json.dumps({'scope':'finite actual Hilbert/trace identities, partial-mass and sharp functional negative controls; no finite validation of native entropy asymptotic','counts':dict(counts),'max_error_or_violation':dict(errors),'adverse':dict(neg)},indent=2,sort_keys=True))
