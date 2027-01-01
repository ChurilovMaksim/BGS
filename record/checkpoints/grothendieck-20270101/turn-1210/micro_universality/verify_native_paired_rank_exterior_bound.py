#!/usr/bin/env python3
"""Finite exterior singular-value product controls. Not actual paired rank premise."""
if not __debug__: raise SystemExit('fail closed: run without -O/-OO')
import json, math, numpy as np
rng=np.random.default_rng(907338)
def U(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q
checks=0; max_violation=0.; traces=0; severe=0
for n in (3,7,13,31):
  for trial in range(75):
    nstep=int(rng.integers(1,10)); product=np.eye(n,dtype=complex); total=np.zeros(n); rr=[];gg=[]
    for _ in range(nstep):
      rank=int(rng.integers(0,n+1));gamma=float(rng.uniform(.03,.9));
      # Both independent and aligned singular directions; every local cap exact.
      s=np.concatenate([np.ones(rank),rng.uniform(0,1-gamma,n-rank)])
      X=U(n)@np.diag(s)@U(n) if trial%3 else np.diag(s)
      product=X@product; rr.append(rank);gg.append(gamma)
      total+=gamma*np.maximum(0,np.arange(1,n+1)-rank)
    sp=np.linalg.svd(product,compute_uv=False)
    for k in range(1,n+1):
      bound=math.exp(-total[k-1]/k);err=float(sp[k-1]-bound);max_violation=max(max_violation,err);assert err<2e-12;checks+=1
    rm=max(rr);gm=min(gg); bound=2*rm+n*math.exp(-gm*nstep/2)
    assert sum(sp)<=bound+1e-12; traces+=1
# Adverse: a product of contractions may preserve all common top directions.
# Full gap cannot be inferred merely from a rank cap. Bound (2) retains rank.
for n in (5,11,30):
  for r in range(1,n):
    A=np.diag(np.r_[np.ones(r),.2*np.ones(n-r)])
    P=np.linalg.matrix_power(A,9);assert np.count_nonzero(np.diag(P)>.99)==r;severe+=1
print(json.dumps({'singular_value_checks':checks,'trace_norm_checks':traces,'aligned_invariant_rank_adverse':severe,'max_numerical_violation':max_violation,'scope':'finite exterior product bound only; no native paired rank assertion'},sort_keys=True,indent=2))
