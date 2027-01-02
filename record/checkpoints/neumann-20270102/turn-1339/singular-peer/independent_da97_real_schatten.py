#!/usr/bin/env python3
"""Independent finite falsifier for da97 real Schatten and reconstruction. Positive finite matrices, exact conjugation and directed masks, not physical asymptotic evidence."""
import numpy as np
import math,json
from collections import defaultdict
ct=defaultdict(int)
def ck(v,k):
 if not v:raise RuntimeError(k)
 ct[k]+=1
rng=np.random.default_rng(4137);worst=-1;wrong_sym=0
for n in (2,3,5,8,12,23):
 for rep in range(75):
  p=rng.dirichlet(rng.uniform(.15,2,n));k=(rng.random((n,n))<rng.uniform(.1,.8)).astype(float); np.fill_diagonal(k,0)
  b=np.maximum(k,k.T);d=b@p
  # exact same unitary phase-conjugate physical-like root chart (nonnormal direction allowed)
  beta=np.sqrt(p)*np.exp(1j*rng.uniform(-np.pi,np.pi,n));A=(beta[:,None]*beta[None,:].conj())*k
  ss=np.linalg.svd(A,compute_uv=False)
  w=np.sqrt(p);C=w[:,None]*k*w[None,:];rr=np.linalg.svd(C,compute_uv=False)
  ck(np.max(np.abs(ss-rr))<1e-12,'phase_conjugation_singular_values')
  for t in (2,2.1,2.7,3,3.8,5.25,8,11):
   actual=np.sum(ss**t);bound=np.sum(p*d**(t-1));worst=max(worst,actual-bound);ck(actual<=bound+1e-10,'real_schatten_direct_degree')
   r=max(1,n//3);partial=np.sum(ss[:r]**2);ck(partial<=r**(1-2/t)*actual**(2/t)+1e-10,'rank_capture_holder')
   if np.any(k!=k.T) and actual>np.sum(p*(k@p)**(t-1))+1e-8:wrong_sym+=1
  # independent orthogonal diagonal rayleigh witness, arbitrary basis and complex phases.
  X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));Q,_=np.linalg.qr(X);diag=np.abs(np.diag(Q.conj().T@A@Q));
  for t in (2,2.3,4,7.7):ck(np.sum(diag**t)<=np.sum(ss**t)+1e-10,'rayleigh_majorized_by_true_singular')
ck(wrong_sym>0,'wrong_one_direction_degree_negative')
# Disjoint weighted cliques minus arbitrary exact same-geometry classes; diagonal packets lower.
for clusters in (2,3,5):
 for size in (3,7,11):
  n=clusters*size
  for rep in range(30):
   p=rng.dirichlet(np.ones(n));cl=np.repeat(np.arange(clusters),size);orb=np.tile(np.arange(size)//2,clusters);A=np.equal.outer(cl,cl)&~np.equal.outer(orb,orb)
   w=np.sqrt(p);C=A*w[:,None]*w[None,:];s=np.linalg.svd(C,compute_uv=False);diag=[]
   for j in range(clusters):
    inds=np.where(cl==j)[0];mass=p[inds].sum();v=np.zeros(n);v[inds]=w[inds]/np.sqrt(mass)
    groups=[p[inds[orb[inds]==o]].sum() for o in np.unique(orb[inds])];r=v@C@v;ck(r>=mass-max(groups)-1e-12,'true_packet_same_orbit_delete_lower');diag.append(r)
   for t in (2,2.5,4.2,9):ck(sum(x**t for x in diag)<=np.sum(s**t)+1e-10,'disjoint_packet_schatten_lower')
# Explicit diagonal tensor-product toy (NOT original dynamics): nonuniform word pressure, exact tilt and reconstructed count shell.
p=np.array([.56,.31,.13]);
for m in (3,5,7,9):
 vals=np.array([1.])
 for _ in range(m):vals=np.multiply.outer(vals,p).reshape(-1)
 for t in (2,2.5,3.2,5.1):
  Z=np.sum(vals**t);P=math.log(sum(p**t));mu=p**t/sum(p**t);a=-sum(mu*np.log(p));H=P+t*a
  ck(abs(math.log(Z)/m-P)<1e-12,'toy_exact_real_pressure')
  xx=-np.log(vals)/m;q=vals**t/Z;ck(abs(q@xx-a)<1e-12,'toy_exact_tilt_mean')
  # exponent bound for true cumulative thresholds, no smoothing of actual singular values.
  tail=vals[xx<=a];ck(len(tail)<=math.exp(t*a*m)*Z+1e-7,'exact_cumulative_count_upper');ck(np.sum(tail**2)<=math.exp((t-2)*a*m)*Z+1e-10,'exact_cumulative_energy_upper')
print(json.dumps({'status':'PASS','checks':dict(ct),'total':sum(ct.values()),'maximum_direct_degree_residual':worst,'wrong_single_direction_degree_witnesses':wrong_sym,'scope':'independent weighted directed matrices, packet deletion, real-order SVD and explicit diagonal toy tests; not numerical proof of true pressure exponent'},sort_keys=True,indent=2))
