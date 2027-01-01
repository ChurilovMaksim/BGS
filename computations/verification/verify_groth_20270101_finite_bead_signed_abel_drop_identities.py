"""Finite normalized Dirichlet and signed-height/Abel exact identities only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

# Maintained artifact routing only: no source-tree side effect by default.
def _bgs_write_replay_artifact(payload):
    import argparse as _pa
    from pathlib import Path as _Path
    _p=_pa.ArgumentParser()
    _p.add_argument("--output", type=_Path)
    _args=_p.parse_args()
    if _args.output is not None:
        _args.output.parent.mkdir(parents=True, exist_ok=True)
        _args.output.write_text(payload)

import sys
import json, math
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
rng=np.random.default_rng(20270101)

def kc(z,x,N):
    p=2j*np.pi/N
    a=np.exp(p*(np.asarray(z)[...,None]-x))
    return p*a/(a-1)
def field(z,x,e,N): return np.sum(kc(z,x,N)*e,axis=-1)-1j*np.pi/N*np.sum(e)
def deriv(z,x,e,N):
    p=2j*np.pi/N;a=np.exp(p*(np.asarray(z)[...,None]-x))
    return np.sum((-p*p*a/(a-1)**2)*e,axis=-1)

def roots(x,e,h,N):
    xx=np.r_[x,x[0]+N]
    # root on each gap. Numerically avoid tiny clamped endpoint weights only
    # in this finite root test, not in the theorem or moment controls.
    return np.mod([brentq(lambda z:float(field(z,x,e,N).real-h),xx[i]+1e-10,xx[i+1]-1e-10,xtol=1e-12) for i in range(N)],N)

max_identity=0.;max_deriv=0.;max_shape=0.;max_vweight=0.;cases=0;moment=0
for N in [3,5,11,17,31]:
  x=np.sort(rng.uniform(0,N,N))
  for g in [.25,.5,1.,2.,8.]:
    E=np.maximum(rng.gamma(g,1/g,N),1e-3);e=N*E/E.sum()
    for h in [-3.,0.,5.]:
      yy=roots(x,e,h,N)
      for R in [.5,2.,10.,10*N]:
        grid=np.arange(4096)*N/4096
        fx=field(grid+1j*R,x,np.ones(N),N)
        wm=field(grid+1j*R,x,e,N)-h
        d=deriv(grid+1j*R,x,e,N)/wm
        fy=field(grid+1j*R,yy,np.ones(N),N)
        er=float(np.max(abs(fy-fx-d)));max_deriv=max(max_deriv,er)
        assert er<3e-9
        M=max(1,int(math.ceil(38*N/(4*np.pi*R))))
        m=np.arange(1,M+1)
        px=np.exp(2j*np.pi*m[:,None]*x/N).sum(1)
        py=np.exp(2j*np.pi*m[:,None]*np.asarray(yy)/N).sum(1)
        weight=np.exp(-4*np.pi*R*m/N)/m
        rhs=np.pi/N*np.sum(weight*(abs(py-px)**2+abs(px)**2-abs(py)**2))
        lhs=float(np.mean(np.conj(fx+1j*np.pi)*(-1j*(np.log(wm)-np.log(-h-1j*np.pi)))).real)
        er=abs(lhs-rhs);max_identity=max(max_identity,er)
        assert er<3e-9,(N,g,h,R,lhs,rhs,er)
        cases+=1
    # Exact conditional covariance and centered-kernel scale versus Monte Carlo
    # at selected R, using truly UNCLAMPED normalized Gamma marks.
    for R in [.05,1.,N,50*N]:
      x0=rng.uniform(0,N);c=kc(x0+1j*R,x,N);b=-field(x0+1j*R,x,np.ones(N),N).imag
      ratio=np.sum(abs(c)**2)/(b/R)
      max_vweight=max(max_vweight,ratio)
      assert ratio<=1+1e-12
      cp=c-c.mean();ss=np.sum(abs(cp)**2)
      if ss<1e-250: continue
      # Scale normalized centered coefficient vector to test very large heights.
      cp=cp/np.sqrt(ss)
      X=rng.gamma(g,1/g,(24000,N));X=N*X/X.sum(1,keepdims=True)
      xi=(X-1)@cp
      empirical2=np.mean(abs(xi)**2)
      expected2=N/(N*g+1)
      # For concentrated g=.25 finite fourth sample noise is non-negligible.
      assert abs(empirical2/expected2-1)<.12
      max_shape=max(max_shape,float(abs(empirical2/expected2-1)));moment+=1
      assert np.isfinite(np.mean(abs(xi)**4))
res=dict(status='PASS',integrated_signed_abel_cases=cases,normalized_dirichlet_mc_cases=moment,max_signed_identity_error=max_identity,max_periodic_log_derivative_error=max_deriv,max_centered_cot_variance_ratio=max_vweight,max_relative_mc_second_moment_error=max_shape,scope='finite identities and normalized Dirichlet covariance stress only, no native stationarity or energy bound')
_bgs_write_replay_artifact(json.dumps(res,indent=2,sort_keys=True)+'\n')
print(res)
