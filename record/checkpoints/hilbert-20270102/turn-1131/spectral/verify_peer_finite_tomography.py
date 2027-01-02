#!/usr/bin/env python3
"""Independent deterministic budget and forced-coupon replay for finite passive estimator."""
import math,collections,itertools,json,mpmath as mp
import numpy as np
if not __debug__:raise RuntimeError('fail closed')
cnt=collections.Counter()
def ck(k,y):
 if not y:raise ArithmeticError(k)
 cnt[k]+=1
rng=np.random.default_rng(202701026)
for n in (2,3,5,11,23,41):
 for fi in range(10):
  t=np.sort((np.arange(n)+rng.uniform(-.24,.24,n))*2*np.pi/n)
  gap=n*np.min(np.diff(np.r_[t,t[0]+2*np.pi]));e=min(1.,gap/10);B=16;d=e*e/(128*B);rho=d/(16*n)
  v=np.exp(1j*t)
  for alpha in np.arange(121)*2*np.pi/121+.0274:
   ds=n*abs(np.angle(np.exp(1j*(t-alpha))));j=np.argmin(ds);dd=n*abs(np.angle(np.exp(1j*(t-t[j]))));rest=np.arange(n)!=j;H=np.sum(1/dd[rest]**2)
   ck('nearest_site_nonlocal_inverse_square_bound',np.all(ds[rest]>=dd[rest]/2-1e-12))
   if ds[j]>=e:
    ck('no_fake_positive_row_budget',4*B*d*np.sum(1/ds**2)<1)
  for j in range(n):
   # Force exactly one tiny mark; retain nonuniform positive other weights.
   w=rng.uniform(.5,1.5,n);w[j]=0;wj=d/(512*n);w=w/w.sum()*(1-wj);w[j]=wj
   A=lambda z:sum(w[k]/(z-v[k]) for k in range(n) if k!=j)
   grid=v[j]+rho*np.exp(np.arange(36)*2j*np.pi/36)
   ck('true_face_semicircle_Rouche_margin',min(abs(A(z)) for z in grid)>.25 and max(abs(A(z)-A(v[j])) for z in grid)<.125)
   # Secular root contraction/independent actual disk row on the forced case.
   z=v[j]-wj/A(v[j])
   for _ in range(8):z=v[j]-wj/A(z)
   ck('tiny_coupon_true_pole_depth_and_angle',abs(z-v[j])<rho and abs(z)<1 and -n*math.log(abs(z))<d and n*abs(np.angle(z/v[j]))<e/4)
   ck('circle_positive_row',abs(sum(w*(1-abs(z)**2)/abs(z-v)**2)-1)<2e-6)
# Robust marginal and circular wrap including small N and weak failure events.
for n in (2,3,6,31,101,1001):
 for u in (.000001,.01,.3,1):
  p=-math.expm1((n-1)*math.log1p(-u/n))
  ck('true_Beta_coupon_uniform_in_N',p>=.35*u)
 for eta in (.45,.01,1e-4):
  for eps in (.001,.02,.1,.4):
   L=math.log(2*n/(eps*eta));K=math.ceil(1e8*L**2/eps**2);B=4*math.log(4*n*K/eta);d=eps**2/(128*B);p=-math.expm1((n-1)*math.log1p(-d/(256*n)))
   ck('mark_envelope_coupon_joint_failure',n*K*math.exp(-B/2)+n*math.exp(-K*p)<eta)
print(json.dumps({'counts':cnt,'scope':'finite deterministic implication and genuine Beta coupons only'},indent=2,sort_keys=True))
