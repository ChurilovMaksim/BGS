#!/usr/bin/env python3
"""Verify archived old directions only from authenticated original NPZ.
No full historical replay. The prior independent RA_old<28 and chain
stability theorem remain separately required. No generated substitute."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import argparse, pathlib, hashlib, json, importlib.util, sys
OLD_SHA='a4b36f30c1e75ffce8435c15190f2eebbe5faca49371b5af71e46987e3c10fe3'
N6_SHA='1b2195981c87dab7be5b40e0bef194e2487bab0a0ac2db0cf2caccd22064b7e2'
SOLD=complex(1.357239924265973,-1.3516424762972736)
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  while b:=f.read(1<<20):h.update(b)
 return h.hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--old-npz',required=True,type=pathlib.Path);p.add_argument('--repo',required=True,type=pathlib.Path);a=p.parse_args()
 # Fail closed before numerical imports or matrix build.
 if a.old_npz.stat().st_size!=15699622 or sha(a.old_npz)!=OLD_SHA:
  raise RuntimeError('old vector archive not authenticated by historical size and SHA256; refuse substitute')
 source=a.repo/'computations/verification/lineN6/code/cert_core.py'
 if sha(source)!=N6_SHA:raise RuntimeError('exact N6 core source changed')
 import numpy as np
 from flint import arb,acb,acb_mat,ctx
 ctx.prec=128
 with np.load(a.old_npz,allow_pickle=False) as z:
  Phi=z['Phi'];psi=z['psi'];s=z['s']
 assert Phi.shape==psi.shape==(495,) and Phi.dtype==psi.dtype==np.complex128
 assert np.isfinite(Phi).all() and np.isfinite(psi).all()
 assert s.shape==() and s.dtype==np.complex128 and complex(s)==SOLD
 spec=importlib.util.spec_from_file_location('pinned_n6_cert_core',source)
 C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C)
 assert C.D==495 and C.K==55 and C.typ=='V' and C.eta=='2.0'
 A=acb_mat(C.D,C.D)
 for (i,n),(j,B) in C.blocks.items():
  w=C.wa(4,n);i0=C.idx[i]*C.K;j0=C.idx[j]*C.K
  for aa in range(C.K):
   for bb in range(C.K):
    A[i0+aa,j0+bb]+=w*B[aa,bb]
 ac=lambda x:acb(float(x.real),float(x.imag))
 pv=acb_mat(495,1,[ac(x) for x in Phi]);ps=acb_mat(1,495,[ac(x) for x in psi])
 sn=ac(SOLD)
 def norm(X):return sum((abs(e)**2 for row in X.tolist() for e in row),arb(0)).sqrt()
 nv=norm(pv);nw=norm(ps);assert nv>0 and nw>0
 right=norm(A*pv-pv*sn)/nv
 left=norm(ps*A-ps*sn)/nw
 overlap=abs((ps*pv)[0,0])/(nv*nw)
 # exact interval comparisons; no float decision
 assert arb(28)*right<arb('1e-9') and arb(28)*left<arb('1e-9')
 assert overlap>arb('.153')
 assert sha(a.old_npz)==OLD_SHA and sha(source)==N6_SHA
 print(json.dumps(dict(status='authenticated old directions satisfy prior robust-class conditions',old_sha256=OLD_SHA,core_source_sha256=N6_SHA,sold=[SOLD.real,SOLD.imag],normalized_right_residual_upper=str(right.upper()),normalized_left_residual_upper=str(left.upper()),overlap_lower=str(overlap.lower()),RA_old_premise='prior independently certified <28; not replayed here',scope='old directions only; not full chain replay'),indent=2))
if __name__=='__main__':main()
