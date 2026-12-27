"""Exact dyadic cat permutation/cycle and geometric margin checks;
numerical unitary DFT and spectator identities only supplementary."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
import numpy as np
from random import Random
def L(c,M):a,b=c;return ((3*a-4*b)%M,(-2*a+3*b)%M)
def Li(c,M):a,b=c;return ((3*a+4*b)%M,(2*a+3*b)%M)
def B(c,M):a,b=c;return ((3*a+2*b)%M,(4*a+3*b)%M)
cy=0;pts=0
for M in (2,4,8,16,32,64,128):
 S={(a,b)for a in range(M)for b in range(M)}
 for c in S:
  assert Li(L(c,M),M)==c and L(Li(c,M),M)==c
  assert c==(0,0) or (7*c[0])%M!=0 or c[1]%M!=0
 rem=set(S)
 while rem:
  c=rem.pop();q=L(c,M);t=1
  while q!=c:
   assert q in rem;rem.remove(q);q=L(q,M);t+=1
  assert t<=M*M
  cy+=1;pts+=t
 assert Q(7,100*M)+585*Q(1,10**80)<Q(1,4*M)
 assert 200*Q(1,10**80)<Q(1,400*M)
# Numerical DFT paired with exact full cycle index arithmetic.
rng=np.random.default_rng(26)
for t in (1,2,3,4,5,8,16,30,64):
 X=rng.normal(size=(t,5))+1j*rng.normal(size=(t,5))
 Z=rng.normal(size=(5,5))+1j*rng.normal(size=(5,5))
 Qm,_=np.linalg.qr(Z)
 Y=np.fft.fft(X,axis=0,norm='ortho')
 phases=np.exp(2j*np.pi*np.arange(t)/t)
 A=X@Qm.T-np.roll(X,-1,axis=0)
 B0=Y@Qm.T-phases[:,None]*Y
 assert np.max(np.abs(np.fft.fft(A,axis=0,norm='ortho')-B0))<1e-10
 assert abs(np.linalg.norm(A)**2-np.linalg.norm(B0)**2)<1e-8
 # Spectator diagonal phase decomposition
 C=rng.normal(size=(5,t))+1j*rng.normal(size=(5,t))
 V=np.diag(phases);z=np.exp(.37j)
 assert abs(np.linalg.norm(Qm@C@V-z*C)**2-
            sum(np.linalg.norm((Qm-z*np.conjugate(nu)*np.eye(5))@C[:,j])**2 for j,nu in enumerate(phases)))<1e-10
print('PASS exact dyadic torsion permutations',pts,'points',cy,'cycles; cyclic DFT and spectator Parseval diagnostics')
