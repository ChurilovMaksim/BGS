#!/usr/bin/env python3
"""Independent CP Weyl twirl, positive pair probability and exact short Fourier/localization controls."""
import numpy as np
from itertools import product
from verify_positive_weyl_frame_independent import weyl
def need(k,m):
 if not k:raise RuntimeError(m)
def controls():
 rng=np.random.default_rng(128);cases=0;mom=0;arc=0
 for n,Q,L in [(9,3,3),(27,1,3),(27,3,3),(27,9,3)]:
  labels=list(product(range(n),repeat=2));K=[s for s in labels if ((Q*s[0])%n==0 and (Q*s[1])%n==0)]
  H=[(a,b) for a,b in labels if not a%Q and not b%Q]
  Ws=np.array([weyl(n,*s) for s in K]);Hs=np.array([weyl(n,*t) for t in H])
  S=np.linalg.qr(rng.standard_normal((n,n))+1j*rng.standard_normal((n,n)))[0];th=rng.uniform(-np.pi,np.pi,size=n);Es=S.T[:,:,None]*S.T.conj()[:,None,:]
  coeff=np.einsum('sab,jab->js',Ws.conj(),Es)
  D=coeff.conj()@coeff.T/n
  Dt=np.zeros_like(D)
  for W in Hs:Dt+=abs(S.conj().T@W@S)**2/len(Hs)
  need(np.max(abs(D-Dt))<4e-13 and np.max(abs(D-D.T))<1e-13 and np.max(abs(D.sum(0)-1))<2e-13 and D.real.min()>-1e-13,'non-CP noncommuting Weyl twirl')
  beta=1+n/Q**2*(np.eye(n)-D);need(beta.real.min()>-1e-13 and np.linalg.norm(beta.sum(0)-n)<1e-12,'incorrect positive spectral weight')
  Eall=n**-1*D.real;need(abs(Eall.sum()-1)<1e-13,'weighted pair probability mass')
  for h in range(-10,11):
   U=S@np.diag(np.exp(1j*h*th))@S.conj().T
   f=(Eall*np.exp(1j*h*(th[:,None]-th[None,:]))).sum();p=sum(abs(np.einsum('sij,ij->s',Ws.conj(),U)/n)**2)
   need(f.real>=-1e-12 and abs(f-p)<4e-13,'wrong positive pair Fourier sign or N factor')
   mom+=1
  cases+=1
 # Fejer squared Jackson normalization and moving intervals; law with all frequencies <=H zero.
 for h in [8,17,51]:
  t=np.arange(128*h)/(128*h)-.5
  kernel=(abs(sum(np.exp(2j*np.pi*j*t) for j in range(h))/h)**2*h)**2
  J=kernel/kernel.mean()
  need((abs(t)*J).mean()<2/h,'Jackson moment bound')
  x=np.arange(h+1)/(h+1)
  for a in range(63):
   p=a/63
   for width in [0.001,.03,.13,.5,.92]:
    err=abs(np.mean((x-p)%1<width)-width);need(err<=2/h,'moving interval endpoint discrepancy');arc+=1
 return cases,mom,arc
if __name__=='__main__':print('PASS independent CP and spectral pair-measure cases (including noncommuting Q>L), Fourier moments and moving arc checks',controls())
