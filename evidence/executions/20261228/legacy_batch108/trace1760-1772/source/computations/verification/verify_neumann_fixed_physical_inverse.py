#!/usr/bin/env python3
"""Finite constants and independent illustrative Weyl-probe inverse tests.
Large-beta example is a synthetic diagonal score, not a spectral BGS experiment.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
import argparse

def guards():
 L,s,M=10,32,Q(10);C=7*L*L;tau=Q(1,10**80)
 assert 4*(s+1)*C*C*M*tau<=1
 assert C*M*tau<=Q(1,2)
 # Both the series bound and one-step-factor guard at exact rational witnesses.
 for j in range(501):
  x=Q(j,1000)
  assert (2-x)/(1-x)**2<=8
 for l in range(1,11):
  for r in range(1,51):assert l*(1+(r-1)*l)<=l*l*r
 return C

def diagonal():
 import numpy as np
 tau=1e-3;gap=.3;d=np.sqrt(2)*gap/2;out=[]
 for N in [41,10001,1000001]:
  # A'-A=gap cos(2πx/N); scaled one-shift phase difference without subtractive cancellation.
  x=np.arange(N,dtype=float)
  diff=2*N*tau*gap*np.sin(2*np.pi*(x+.5)/N)*np.sin(np.pi/N)
  hs=np.sqrt(np.mean(np.abs(np.expm1(1j*diff))**2))
  assert hs>=2*tau*d
  out.append((N,N*tau,hs/(tau*d)))
 return out

def dense():
 import numpy as np
 tau=5e-4;out=[]
 g=[.13+.06j,.11-.02j];g2=[.16+.03j,.08+.035j]
 d=np.sqrt(2*sum(abs(a-b)**2 for a,b in zip(g,g2)))
 for N in [41,83,127]:
  x=np.arange(N);Wq=np.diag(np.exp(2j*np.pi*x/N));Wp=np.zeros((N,N),complex);Wp[x,(x+1)%N]=1
  def herm(coeff): return sum(c*w+c.conjugate()*w.conj().T for c,w in zip(coeff,[Wq,Wp]))
  A,Ap=herm(g),herm(g2)
  def expi(A):
   a,V=np.linalg.eigh(A);return (V*np.exp(1j*N*tau*a))@V.conj().T
  U,Up=expi(A),expi(Ap)
  def hs(B):return np.linalg.norm(B,'fro')/np.sqrt(N)
  lead=np.sqrt(sum(hs(1j*N*((Ap-A)@w-w@(Ap-A)))**2 for w in [Wq,Wp]))
  obs=np.sqrt(sum(hs(Up@w@Up.conj().T-U@w@U.conj().T)**2 for w in [Wq,Wp]))
  assert lead>=4*d-1e-12 and obs>=2*tau*d
  out.append((N,lead/d,obs/(tau*d)))
 return out
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--numerical',action='store_true');opt=p.parse_args()
 print('native exact physical-tau and scalar constants PASS, C=',guards())
 if opt.numerical:
  print('synthetic diagonal score, N / Nτ / normalized inverse ratio:',diagonal())
  print('synthetic dense noncommuting scores, combined leading / evolved inverse ratios:',dense())
