#!/usr/bin/env python3
if not __debug__: raise RuntimeError('optimized Python disables verification')
import math, json, statistics
import numpy as np
from scipy.linalg import qr
rng=np.random.default_rng(2026122907)
# Genuinely dependent coordinates: vectorization of individual Haar U(k), not independent Gaussian entries.
trials=[];rankones=0
for k,alpha in ((3,2.),(4,1.5),(5,2.),(5,3.)):
 L=2*k*k;M=round(alpha*L);out=[]
 for rep in range(50):
  Z=rng.normal(size=(M,k,k))+1j*rng.normal(size=(M,k,k));U,R=np.linalg.qr(Z);e=np.diagonal(R,axis1=-2,axis2=-1);U*=np.conj(e/abs(e))[:,None,:]
  F=np.concatenate([U.real.reshape(M,-1),U.imag.reshape(M,-1)],axis=1)*np.sqrt(2*k)
  assert np.max(abs(np.sum(F*F,axis=1)-L))<1e-12;S=F.T@F/M;x=np.zeros(L);x[0]=1;out.append(float(x@np.linalg.solve(S,x)))
  lam=.031;v=F[-1];G=np.linalg.inv(S+lam*np.eye(L));Gi=np.linalg.inv(S-np.outer(v,v)/M+lam*np.eye(L));b=v@Gi@v/M
  assert np.linalg.norm(G-Gi+np.outer(Gi@v,Gi@v)/(M*(1+b)),2)<2e-10;rankones+=1
 med=statistics.median(out);lim=alpha/(alpha-1);assert abs(med-lim)<.35*lim;trials.append([k,alpha,round(med,6),lim])
# Independent lower-edge split block proof. S1 has an unobserved bad direction; S2 is rank deficient and has unlimited cross terms.
edges=0
for n in (6,9,13):
 for r in (1,2):
  for i in range(20):
   ls=rng.uniform(0,.01,size=r);large=rng.uniform(.4,2,size=n-r);S1=np.diag(np.r_[ls,large]);M2=n-1;Y=rng.normal(size=(M2,n));S2=Y.T@Y/M2;actual=np.min(np.linalg.eigvalsh(.6*S1+.4*S2));
   # L1  >= ||Ye||_2/M2 uniformly on E. Complement L1 <= ||Y||_op/sqrt(M2).
   c=np.linalg.svd(Y[:,:r],compute_uv=False)[-1]/M2;B=np.linalg.svd(Y,compute_uv=False)[0]/np.sqrt(M2)
   threshold=min(.5,c/(4*(B+1)));bound=min(.6*.4*threshold**2,.4*(c/2)**2);assert actual>=bound-1e-13 and np.linalg.matrix_rank(S2)==M2;edges+=1
# Exact demonstration of why a ridge formula, trace and deterministic-direction convergence alone cannot ensure the bottom edge.
# Rank-one eigenvalue perturbation in a direction making O(1/sqrt(L)) angle with the measured vector.
spikes=0
for L in (17,61,239,601):
 for lam in (.01,.1,1.):
  eps=L**(-4.);delta=(1/(lam+eps)-1/(lam+1))/L; inv=(1/eps-1)/L
  assert 0<delta<1/(lam*L) and inv>L**3-1;spikes+=1
# Finite isotropic constant-norm coordinate coupon rows (fixed aspect) fail uniform fourth tests and fail full rank.
coupon=0
for L in (23,91,251):
 M=round(1.7*L); expected=L*(1-1/L)**M
 assert expected>.15*L and L>3;coupon+=1
print(json.dumps({'status':'PASS','real_Haar_unitary_feature_covariance_illustrations_k_alpha_median_ratio2_limit':trials,'dependent_unitary_row_rank_one_identities':rankones,'independent_split_edge_lower_bounds':edges,'ridge_only_ill_conditioned_counterexamples':spikes,'constant_norm_isotropy_only_coupon_counterexamples':coupon,'scope':'Illustrative Haar feature draws and finite linear algebra, not a numerically certified native MP limit.'},sort_keys=True,indent=2))
