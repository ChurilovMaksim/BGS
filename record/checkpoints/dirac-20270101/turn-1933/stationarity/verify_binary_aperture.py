if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
from hashlib import sha256
from collections import Counter
from itertools import product
import json
import numpy as np
EXPECT='820e483d4375c31c4471bf0e619e12b1491d50c4e956da47958f3213c0e0cdcc'

def main():
 p=Path(__file__).parent/'native_single_binary_frame_growing_orthogonal_aperture_sine_mixture.md';assert sha256(p.read_bytes()).hexdigest()==EXPECT
 r=np.random.default_rng(20270101);c=Counter();errors=Counter()
 for n in (3,5,7,9,11):
  bits=np.array(list(product((-1,1),repeat=n)),dtype=float);F=np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n);fs=F[None,:,:]*bits[:,:,None];C=np.linalg.qr(r.normal(size=(n,n))+1j*r.normal(size=(n,n)))[0];z=C@fs
  for case in range(7):
   t=r.normal(size=n)+1j*r.normal(size=n)
   if case==3:t[:]=1
   if case==5:t[1:]=0
   B=C.conj().T@(t[:,None]*C);norm=np.sum(abs(t)**2);M=z.conj().transpose(0,2,1)@(t[None,:,None]*z);M0=fs.conj().transpose(0,2,1)@(B@fs);err=np.max(abs(M-M0));errors['matrix_quadratic']=max(errors['matrix_quadratic'],err);assert err<7e-13;c['physical_mark_matrices']+=len(bits)*n*n
   mean=M.mean(0);variance=np.mean(abs(M-mean[None,:,:])**2,axis=0);assert np.max(variance)<=2*np.sum(abs(B)**2)+1e-10;c['fixed_selected_pair_variance']+=n*n
   mu=F.conj().T@(np.diag(B)[:,None]*F);err=np.max(abs(mu-mean));errors['bias_formula']=max(errors['bias_formula'],err);assert err<7e-13;c['exact_conditional_bias']+=n*n
   center=M-np.trace(B)*np.eye(n)[None,:,:];av=np.mean(abs(center)**2,axis=0);assert np.mean(np.diag(av))<=2*norm+1e-10;assert av[~np.eye(n,dtype=bool)].mean()<=4*norm+1e-10;c['tail_variance_bound']+=2
   if case==0:assert np.max(abs(mean[~np.eye(n,dtype=bool)]))>.1;c['offdiag_fixed_bias_not_zero']+=1
   # Explicit adverse: a wrong claim that projected marks independently fluctuate at each column contradicts exact sum.
   assert np.max(abs(np.diagonal(M,axis1=1,axis2=2).sum(1)-n*np.trace(B)))<1e-10;c['frame_exact_completion']+=len(bits)
 # Actual simultaneous-rank aperture determinant comparison with a direct matrix gate, arbitrary multiplicities.
 for n in (5,9,15):
  for rk in range(1,5):
   phi=np.sort(r.uniform(0,2*np.pi,n));phi[1:min(n,3)]=phi[0];U=np.diag(np.exp(1j*phi));F=np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n)/np.sqrt(n);E=r.choice((-1,1),n)[:,None]*F[:,r.choice(n,rk,replace=False)];eta=np.exp(2.1j);V=(np.eye(n)+(eta-1)*E@E.conj().T)@U
   for w in (.1+.2j,-.25+.32j,.6-.5j):
    G=E.conj().T@np.linalg.solve(np.eye(n)-w*U.conj().T,E);actual=np.linalg.det(np.eye(n)-w*V.conj().T)/np.linalg.det(np.eye(n)-w*U.conj().T);pred=np.linalg.det(np.eye(rk)-(G-np.eye(rk))*(eta.conjugate()-1));err=abs(actual-pred);errors['aperture_det_err']=max(errors['aperture_det_err'],err);assert err<1e-12;c['actual_aperture_det']+=1
  # Vacuum limit rank count adverse via one single aperture and repeated cluster.
  for rk in range(1,5):
   U=np.eye(n);V=np.eye(n)+(eta-1)*E[:,:rk]@E[:,:rk].conj().T;assert np.sum(abs(np.linalg.eigvals(V)-1)>1e-9)<=rk;c['vacuum_rank_obstruction']+=1
 print(json.dumps({'status':'PASS','source':EXPECT,'counts':dict(c),'max_errors':dict(errors)},sort_keys=True))
if __name__=='__main__':main()
