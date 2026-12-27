"""Finite/recomputable controls for the purely neutral actual-matrix bound and four seed interpolation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from decimal import Decimal as D
from itertools import product
import numpy as np
from math import log,pi
for n in (46,47,48):
 N=41**n;b=F(N,10**80);a=2048*b; print('n',n,'P_G purely neutral?',2*a*a<1,'beta',float(b))
 assert (2*a*a<1)==(n<=47)
def ss(k,c):
 def R(h):return {0:4,1:2,7:-2,6:-1,8:-1}.get(abs(h),0)
 if c==0:return (2000*(abs(k)==7)+100*R(k)-400*(k==0),5*(R(k+1)-R(k-1)))
 s=1 if k%2==0 else -1
 return (-3*s*R(k),-4*c*s*R(k))
score={(k,c):ss(k,c) for k,c in product(range(-9,10),(-1,0,1)) if ss(k,c)!=(0,0)}
assert len(score)==32 and min(F(a*a+b*b,4000**2) for v,(a,b) in score.items() if abs(v[0])+abs(v[1])==1)==F(1,40000)
m2=sum(F((a*a+b*b)*k*k,4000**2) for (k,c),(a,b) in score.items())
print('exact weighted coordinate moment for upper constant',m2,'coefficient',16*pi*pi*float(m2))
for N in (3,5,7,9,15,41,101,1681):
 j=np.arange(N);d=np.cos(2*pi*j/N);v=d-np.roll(d,-1);q=np.sort(v)
 gap=np.diff(q).min();delta=16/N**3;assert gap>=delta*(1-1e-10)
 if N<=101:
  tau=8*(1+log(N))/delta
  A=q[None,:]-q[:,None];G=np.exp(1j*tau*A/2)*np.sinc(tau*A/(2*pi));Id=np.eye(N)
  I=np.linalg.inv(G);bc=max(abs(G-Id).sum(axis=1));ib=max(abs(I).sum(axis=1))
  assert bc<.5 and ib<2 and max(np.max(abs(I@G-Id)),np.max(abs(G-G.conj().T)))<1e-11
  print(f'N={N}: distinct adjacent gaps margin={gap/delta:.3f}, Fourier-Gram offdiag row sum={bc:.5f}, max reconstruction row={ib:.5f}')
 else:print(f'N={N}: adjacent difference minimum={gap:.4g} > {delta:.4g}')
