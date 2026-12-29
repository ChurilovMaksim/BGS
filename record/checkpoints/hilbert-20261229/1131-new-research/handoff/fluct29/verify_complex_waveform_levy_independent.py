"""Exact Gaussian-integer PSD localization controls, independent Wick cumulants and positive jumps."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
from fractions import Fraction as Q
from math import comb,factorial,prod
from itertools import product
from collections import Counter
import json,numpy as np
rng=np.random.default_rng(62529);c=Counter()
def ck(v,k):
 if not v:raise AssertionError(k)
 c[k]+=1
# Exact integral Gram from Fourier atoms on eight quarter-turn sites,
# localize with arbitrary integer cutoffs and test even off-site complex argument.
for n in range(3,14):
 for trial in range(32):
  idx=rng.integers(0,4,n);wt=rng.integers(0,7,6);wt[1]=max(wt[1],1);h=rng.integers(-2,4,n);atoms=np.array([[1j**int(k*x%4) for k in range(6)] for x in idx])
  K=(atoms*wt)@atoms.conj().T;Kr=K.real.astype('int64');rh=Kr.sum(1);E=h@Kr@h;ims=sum(h*h*rh)-sum(((h[:,None]-h[None,:])**2*Kr).ravel())//2
  ck(ims==E>=0,'exact-real-IMS-complex-PSD')
  for x in range(4):
   a=np.array([1j**int(k*x%4) for k in range(6)]);z=(a*wt)@atoms.conj().T@h
   ck(int(z.real)**2+int(z.imag)**2<=int(sum(wt)*E),'complex-offsite-augmented-gram')
# Uniform actual positive canonical band includes empty sections and full cluster, waveform tested without relying on equality of imaginary and real signals.
for n in (33,41,57,79,103):
 m=np.arange(n,2*n);w=16*np.maximum(0,1-4*np.abs(m/n-1.5))**2;T=w.sum()
 for trial in range(12):
  th=rng.random(n);c0=(trial%7)/8;th[:trial%8+1]=c0;query=(trial+.25)/12;X=np.exp(2j*np.pi*th[:,None]*m);K=(X*w)@X.conj().T/T;phase=np.exp(2j*np.pi*m*query);row=(phase*w)@X.conj().T/T
  xx=((th-query+.5)%1-.5)*n;R=2+(n%19)/5;hs=np.minimum(1,np.maximum(0,2-2*np.abs(xx)/R))
  en=(hs@K@hs).real;cost=.5*np.sum((hs[:,None]-hs[None,:])**2*K.real)
  ck(abs(en-sum(hs**2*K.real.sum(1))+cost)<2e-10 and abs(row@hs)**2<en+2e-10,'canonical-offsite-IMS-Cauchy')
  for k in (0,1,2,3):
   sh=(np.abs(((th[:,None]-th[None,:]+.5)%1-.5)*n)>=k)&(np.abs(((th[:,None]-th[None,:]+.5)%1-.5)*n)<k+1);B=np.sum(np.abs(((th[:,None]-th[None,:]+.5)%1-.5)*n)<=1)
   ck(sh.sum()<=6*B,'actual-shell-pair-Cauchy')
# Gaussian moments of (lambda*(G^2-1)+aG) from binomial expansion and standard even moments.
def gauss(n):return 0 if n%2 else prod(range(1,n,2))
for la in (Q(1,7),Q(1,2),Q(2,3),Q(2),Q(4)):
 for a in map(Q,[-3,-1,0,1,3]):
  moments=[Q(1)];cum=[Q(0)]
  for k in range(1,10):
   v=sum(comb(k,b)*la**b*a**(k-b)*sum(comb(b,j)*(-1)**(b-j)*gauss(k-b+2*j) for j in range(b+1)) for b in range(k+1));moments.append(v);kap=v-sum(comb(k-1,j-1)*cum[j]*moments[k-j] for j in range(1,k));cum.append(kap)
   if k>=2:
    # independent shape: integrate x^k against the two positive densities.
    levy=Q(1,2)*factorial(k-1)*(2*la)**k+a*a/(16*la**3)*factorial(k)*(2*la)**(k+1)
    ck(levy==kap and kap>0,'exact-Wick-versus-Levy-cumulants')
   if k==3:ck(kap==8*la**3+6*la*a*a,'exact-positive-third-skew')
# Upper tail asymptotic lower witness and unmatched one-sided Laplace shape.
import math
for la in (.1,.3,1.3,4):
 for a in (-2,.3,1.7):
  for t in (.1,1,2,8,30):
   logm=t*la-.5*math.log1p(2*t*la)+a*a*t*t/(2*(1+2*la*t));ck(logm<=(2*la**2+a*a)*t*t/2+1e-14,'negative-Laplace-subgaussian')
print(json.dumps(dict(sorted(c.items())),indent=2))
