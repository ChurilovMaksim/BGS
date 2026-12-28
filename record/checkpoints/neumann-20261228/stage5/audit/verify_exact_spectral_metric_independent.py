#!/usr/bin/env python3
"""Independent real HS metric: diagonal-unitary gauges, double-zero directions and a nonnormal sampled classical kernel."""
import math
import numpy as np
from scipy.linalg import helmert,null_space
def need(k,m):
 if not k:raise RuntimeError(m)
def test(n,U):
 Qd=[np.diag(x) for x in helmert(n)]; K=[]
 for j in range(n):
  for k in range(j):
   z=np.zeros((n,n),complex);z[j,k]=1/math.sqrt(2);K.append(z+z.T);K.append(1j*(z-z.T))
 basis=np.array(Qd+K);D=n-1;dim=n*n-1
 # Column action Q_ad by explicit conjugation; outgoing HS rate defined directly using the
 # scalar critical formula gamma=.5*norm(Dright)^2 + (Dright,x), not T*T.
 Q=np.einsum('iab,jab->ij',basis.conj(),U@basis@U.T.conj()).real; C=Q[:D,:D]
 need(np.linalg.norm(Q.T@Q-np.eye(dim),2)<5e-14,'not orthogonal')
 z=np.linalg.inv(np.eye(D)-C);F=np.zeros_like(Q);F[:D,:D]=z
 # Dright=Q^T b, x=F b: b^T Q F b is the corrector term.
 G=np.eye(dim)/2+(Q@F+F.T@Q.T)/2; ev=np.linalg.eigvalsh(G); h=(z+z.T)/2
 law=np.sort(np.r_[np.zeros(D),np.ones(D*D)*.5,np.linalg.eigvalsh(h)])
 need(max(abs(law-ev))<2e-13,'incorrect finite spectrum')
 injection=(np.eye(dim)-Q)[:,:D]
 need(np.linalg.norm(G@injection)<3e-13 and np.linalg.matrix_rank(injection)==D,'gauge not exactly injected')
 V=null_space(np.vstack((np.eye(dim)[:D,:],Q.T[:D,:])))
 need(V.shape[1]==D*D and np.linalg.norm(G@V-.5*V)<3e-13,'double-conditional null not half eigenspace')
 return float(np.linalg.norm(C.T@C-C@C.T,2))
def main():
 rng=np.random.default_rng(20261228);nn=0;z=0
 for n in (3,4,5,6):
  F=np.exp(2j*np.pi*np.arange(n)[:,None]*np.arange(n)[None,:]/n)/math.sqrt(n);test(n,F);z+=1
  for _ in range(5):
   U=np.linalg.qr(rng.standard_normal((n,n))+1j*rng.standard_normal((n,n)))[0]
   nn+=test(n,U)>1e-5;z+=1
 need(nn==20,'nonnormal sample not probative')
 for n in (5,7,16,23,41):
  x=np.arange(n)*2*np.pi/n;C=.2*np.outer(np.sin(x),np.cos(x))/n
  H=np.linalg.inv(np.eye(n)-C)-np.eye(n)
  ev=np.linalg.eigvalsh((H+H.T)/2)
  need(np.linalg.norm(ev-np.r_[-.05,np.zeros(n-2),.05])<1e-13,'sampled nonsymmetric integral kernel')
 print(f'PASS {z} genuinely unitary HS metrics; all {nn} required nonnormal, full multiplicities and double-conditional kernel, 5 nonsymmetric sampled classical kernel spectra.')
if __name__=='__main__':main()
