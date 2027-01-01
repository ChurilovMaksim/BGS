"""Finite general-positive-mark derivative/column and exponent controls."""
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

from pathlib import Path
import json, math
from fractions import Fraction as F
import numpy as np
from scipy.optimize import brentq
from scipy.special import gammaln
rng=np.random.default_rng(20270101)

# Finite rational field with h=0 lacks an exterior root, so its Herglotz
# derivative has a positive linear part. At h !=0 include all roots.
def roots(x,e,h):
    n=len(x); scale=e.sum();
    def ff(t):
        # Adjacent representable values at a pole may honestly overflow to
        # the correct signed infinity, usable as the bracketing endpoint.
        with np.errstate(over="ignore", divide="ignore"):
            return (e/(t-x)).sum()-h
    gaps=[(np.nextafter(x[i],np.inf),np.nextafter(x[i+1],-np.inf)) for i in range(n-1)]
    if h>0: gaps.append((np.nextafter(x[-1],np.inf),x[-1]+2*scale/h+1))
    elif h<0: gaps.insert(0,(x[0]-2*scale/abs(h)-1,np.nextafter(x[0],-np.inf)))
    return np.array([brentq(ff,a,b,xtol=5e-14,rtol=1e-14,maxiter=300) for a,b in gaps])

max_row=0.; max_col=0.; max_deriv=0.; count=0; zero_def=0
for dist in ['const','uniform','lognormal','gamma025','gamma05','gamma2','gamma10','gamma50']:
    for i in range(32):
        n=8
        x=np.r_[0,np.cumsum(rng.uniform(.3,1.8,n-1))]
        if dist=='const': e=np.ones(n)
        elif dist=='uniform': e=rng.uniform(.1,2.1,n)
        elif dist=='lognormal': e=rng.lognormal(-.5,1,n)
        else:
            shape={'gamma025':.25,'gamma05':.5,'gamma2':2.,'gamma10':10.,'gamma50':50.}[dist]
            # Truncation only to avoid floating-point unresolvable finite pole roots;
            # no truncation is used in the theorem.
            e=np.maximum(1e-4,rng.gamma(shape,1/shape,n))
        h=0. if i%4==0 else float(rng.choice([-1,1])*rng.uniform(.8,2.0))
        y=roots(x,e,h)
        K=e[None,:]/(y[:,None]-x[None,:])**2
        K/=K.sum(axis=1,keepdims=True)
        er=float(np.max(np.abs(K.sum(1)-1))); max_row=max(max_row,er)
        expected=np.ones(n) if h else 1-e/e.sum()
        er=float(np.max(np.abs(K.sum(0)-expected))); max_col=max(max_col,er)
        assert er<3e-8, (dist,h,er)
        if h==0: assert np.max(K.sum(0))<1.; zero_def+=1
        d=rng.normal(size=n)*.3; eps=2e-6
        yp=roots(x+eps*d,e,h); ym=roots(x-eps*d,e,h)
        er=float(np.max(np.abs((yp-ym)/(2*eps)-K@d))); max_deriv=max(max_deriv,er)
        assert er<5e-7,(dist,h,er)
        count+=1
# Exact rational polynomial exponents and moment thresholds.
v=F(1,16);q=F(5,4);eta=(q-1-v)/2;a=F(1,16);b=F(3,4)
assert eta==F(3,32) and 2*q<3-v and q<2-v and v<2*a
assert a-b*eta==F(-1,128) and 2*a-b/2==F(-1,4) and 2*a+b-1==F(-1,8)
# Inverse moment of a sum of Gamma(shape beta/2, scale 2/beta) weights
# via the exact Gamma integral formula, with varying smallest shape.
gamma=[]
for beta in [.01,.03,.1,.3,1.,2.,4.,10.,100.]:
    alpha=beta/2;k=max(2,math.ceil((float(q)+1)/alpha)); shape=k*alpha
    logmoment=float(q)*math.log(alpha)+float(gammaln(shape-float(q))-gammaln(shape))
    assert shape>float(q) and math.isfinite(logmoment)
    gamma.append(dict(beta=beta,k=k,shape=shape,inverse_moment=math.exp(logmoment)))
out=dict(status='PASS',root_cases=count,zero_level_column_deficit_cases=zero_def,max_row_error=max_row,
 max_column_identity_error=max_col,max_finite_derivative_error=max_deriv,gamma_inverse_controls=gamma,
 scope='finite rational fields, derivative and exact exponent arithmetic only; no infinite stationary law or native proof')
_bgs_write_replay_artifact(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(out)
