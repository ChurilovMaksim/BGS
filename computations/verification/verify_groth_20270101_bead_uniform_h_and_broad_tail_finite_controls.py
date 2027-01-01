"""Finite/synthetic broad kernel and conditional mark controls, not stationary-law proof."""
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
from pathlib import Path
import json, math
import numpy as np
from scipy.special import gammaincinv
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(20270101)

# Broad Cauchy kernel denominator ratio, exact scaling tested across stress ranges.
max_viol=0.; min_factor=1e99; n_kernel=0
for _ in range(12000):
    R=10**rng.uniform(-2,5); A=10**rng.uniform(math.log10(2),5)
    u=rng.normal()*A*R*10**rng.uniform(-2,2); s=rng.uniform(-.5,.5)*A*R
    rat=A*A*(R*R+(u+s)**2)/(A*A*R*R+u*u)
    # K_AR(u) / [K_R(u+s)/A] = rat >= 1/2.
    max_viol=max(max_viol,.5-rat); min_factor=min(min_factor,rat);n_kernel+=1
assert max_viol<=1e-14
# Exact final-segment monotonicity identity for H_h, including very large h.
# Integral uses normalized segment coordinates; this numerical test checks the
# portion near its final endpoint against the explicit lower bound.
min_ratio=1e99;n_mono=0
for _ in range(2000):
    v=10**rng.uniform(-6,4); u=rng.normal()*10**rng.uniform(-2,5)
    h=float(rng.choice([-1,1])*10**rng.uniform(-2,8));d=abs(complex(u,math.pi-v));A=abs(complex(u-h,-v))
    cut=.25*min(1,A/d)
    # Algebraic lower bound on the final segment: v_t>=.75 v, |w_t-h|<=1.25 A.
    p=1-rng.random(8)*cut
    vt=(1-p)*math.pi+p*v; at=(p*u-h)-1j*vt
    ratio=vt/(np.abs(at)**2)/(v/A**2)
    min_ratio=min(min_ratio,float(ratio.min())); n_mono+=1
assert min_ratio>=.75/1.25**2-1e-7
# Conditional mark bias with aggregate of n near-coincident unmarked labels;
# quadrature samples a Gamma mean-one average, exact shape n*g. Real part
# can vary by deterministic canonical gauge; only positive-v conditional
# scalar estimate is tested. This is not a stationary ensemble.
nd,wts=leggauss(256);pp=(nd+1)/2;wts=wts/2
cases=0;max_norm_bias=0.;min_singular=1e99;singular=0; max_mono_negative=0.
for h in [-1e8,-1e4,-100.,-1.,0.,1.,100.,1e4,1e8]:
  for g in [.25,.5,1.,2.,8.]:
    for R in [100.,1000.,10000.]:
      for c0,nmode in [(0.,1),(.4,2),(4.,1),(8.,2)]:
        n=max(1,int(round(nmode*math.pi*R*(1+c0*c0)))) if nmode==2 else 1
        v=n/(R*(1+c0*c0));shape=n*g
        S=gammaincinv(shape,pp)/shape
        # u=near singular or near w0 or far (depending nmode), preserve v exactly.
        for u in [h+.001, .01, h+2.]:
          z=(u-h)-1j*v;z0=-h-1j*math.pi
          zmark=(u-h-c0*v*(S-1))-1j*v*S
          theta=np.angle(zmark); ell=np.log(np.abs(zmark));th0=np.angle(z0);el0=np.log(abs(z0))
          D=u*(wts@theta-th0)+(v-math.pi)*(wts@ell-el0)
          d=abs(complex(u,math.pi-v));A=abs(z)
          if A<.01 and R>=100:
            singular+=1;min_singular=min(min_singular,float(D));assert D>0
          if A>=.05:
            # Integrand remainder H(zmark)-H(z)-H'(z)ξ; remove tiny quadrature
            # error of E ξ explicitly. Denote H=-i log on lower half plane.
            dz=(-c0-1j)*v*(S-1)
            if np.isfinite(dz).all():
              bias=abs(wts@(-1j*(np.log(zmark)-np.log(z))+1j*dz/z))
              bound_scale=v/(R*A*A)
              # Finite quadrature is a stress check, not a sharp constant proof.
              if bound_scale>1e-14:max_norm_bias=max(max_norm_bias,float(bias/bound_scale))
          cases+=1
out=dict(status='PASS',broad_kernel_cases=n_kernel,min_broad_kernel_factor=float(min_factor),max_broad_kernel_violation=float(max(0,max_viol)),monotonicity_final_segment_cases=n_mono,min_monotonicity_integrand_ratio=min_ratio,conditional_mark_cases=cases,near_singular_cases=singular,minimum_near_singular_drift=min_singular,max_normalized_conditional_bias_observed=max_norm_bias,
 scope='finite kernel geometry and numerical conditional Gamma-mean quadrature only, not infinite stationary-law proof or universal sharp constants')
_bgs_write_replay_artifact(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(out)
