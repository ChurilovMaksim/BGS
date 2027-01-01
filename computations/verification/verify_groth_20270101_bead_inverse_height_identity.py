"""Finite exact-structure replay: cot roots, complex log derivative, Poisson midpoint.
Not a proof of infinite stationary variance theorem. All checks are assertions guarded.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
import numpy as np
from scipy.optimize import brentq
import json
rng=np.random.default_rng(20270101)
stats={"cases":0,"root":0.0,"root_newton_distance":0.0,"log_derivative":0.0,"poisson_midpoint":0.0,"analytic_product":0.0,"height_identity":0.0}
def field(z, x, w, N):
    t=np.pi/N*(np.asarray(z)[...,None]-x)
    c=1/np.tan(t)
    return np.pi/N*np.sum(w*c,axis=-1), -(np.pi/N)**2*np.sum(w*(1+c*c),axis=-1)
for N in (5,11,17,31):
  x=np.sort(rng.uniform(0,N,N)); xx=np.r_[x,x[0]+N]
  for beta in (.25,1,2,8):
    w=np.maximum(rng.gamma(beta/2,2/beta,N),1e-3) # bounded finite stress, not exact marks law
    for h in (-2.,0.,3.):
      y=np.array([brentq(lambda z:float(field(z,x,w,N)[0]-h),xx[i]+1e-10,xx[i+1]-1e-10,xtol=1e-12) for i in range(N)])
      fr,fp=field(y,x,w,N)
      stats["root"]=max(stats["root"],float(np.max(abs(fr-h))))
      stats["root_newton_distance"]=max(stats["root_newton_distance"],float(np.max(abs(fr-h)/np.maximum(1,abs(fp)))))
      grid=np.arange(4096)*N/4096
      for R,T in ((.8,2.1),(2.,5.)):
        def terms(r):
          f,_=field(grid+1j*r,x,np.ones(N),N); wm,wp=field(grid+1j*r,x,w,N); wm-=h
          fy,_=field(grid+1j*r,y,np.ones(N),N)
          d=wp/wm
          return f, np.log(wm), -d.imag,fy
        fR,lR,dR,fyR=terms(R);fT,lT,dT,fyT=terms(T)
        stats["log_derivative"]=max(stats["log_derivative"],float(np.max(abs(-fyR.imag+fR.imag-dR))))
        # direct analyticity: product of two positive-frequency differences has mean zero
        A=fR-fT; B=-1j*(lR-lT)
        stats["analytic_product"]=max(stats["analytic_product"],float(abs(np.mean(A*B))))
        # midpoint transfers work before stationarity and do not assume noise expectations
        for a,b in ((R,T),(T,R)):
          fa,_,_,_=terms(a);_,_,db,_=terms(b);fm,_,dm,_=terms((a+b)/2)
          stats["poisson_midpoint"]=max(stats["poisson_midpoint"],float(abs(np.mean(-fa.imag*db)-np.mean(-fm.imag*dm))))
        stats["height_identity"]=max(stats["height_identity"],float(abs(np.mean(np.conj(A)*B).real-2*np.mean((-A.imag)*(lR.real-lT.real)))))
        stats["cases"]+=1
assert stats["root_newton_distance"]<1e-10 and all(stats[k]<1e-10 for k in ("log_derivative","poisson_midpoint","analytic_product","height_identity")),stats
print(json.dumps(stats,sort_keys=True,indent=2))
