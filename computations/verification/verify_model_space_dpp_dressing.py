#!/usr/bin/env python3
"""Finite exact arc cross-pair and positive Fourier energy controls, plus
numeric Hardy-kernel averaged variance. Not a native microscopic limit."""
if not __debug__: raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import numpy as np,math,itertools,random
rgen=random.Random(652139)
arc=coeff=checks=0
for N in range(3,105,2):
 for L in range(1,N//2+1):
  I=set(range(L))
  for d in range(N):
   h=min(d,N-d)
   cross=sum((x+d)%N not in I for x in I)
   assert cross<=min(L,h)
   arc+=1
# Exact scalar moment/chord-style numerator control with rational phases.
for _ in range(400):
 p=Q(rgen.randint(0,100),100)
 # positive abstract degree distribution with known first moment via a tail point
 k=rgen.randint(1,20);prob=min(1-p,Q(1,k));dist={0:1-prob,k:prob}
 assert sum(x*v for x,v in dist.items())<=1
 for m in range(1,10):
  # root of unity frequency where all coefficients are ±1 exactly
  n=sum(v*(1-(-1)**(x*m)) for x,v in dist.items())
  assert 0<=n<=2*(1-dist[0])
  coeff+=1
# Numerical exact ordinary boundary B correlation, difference formula and
# averaged count variance via integration over the circular cross-pair geometry.
for N in (3,5,7,9,13):
 for case in range(3):
  theta=np.array([rgen.random() for _ in range(N)])
  if case==0:theta[1]=theta[0]
  elif case==1:theta[:3]=theta[0]+np.array([0,1e-5,2e-5])/N
  roots=np.exp(2j*np.pi*theta)
  for a in (.08,.2,.6):
   r=np.exp(-a/N)
   ngrid=32768
   z=np.exp(2j*np.pi*np.arange(ngrid)/ngrid)
   B=np.prod((z[:,None]-r*np.conj(roots)[None,:])/(1-r*z[:,None]*roots[None,:]),axis=1)
   spec=abs(np.fft.fft(B)/ngrid)**2
   assert abs(spec.sum()-1)<1e-10
   assert abs(spec[0]-np.exp(-2*a))<1e-8
   # negligible aliasing at this grid by analytic annulus, check mean
   assert abs(np.sum(np.arange(ngrid)*spec)/N-1)<2e-6
   corr=np.fft.ifft(spec).real*ngrid
   hs=N*np.arange(1,ngrid//2+1)/ngrid
   numer=np.maximum(0,2*(1-corr[1:ngrid//2+1]))
   assert np.all(numer<=min(8*a,4)+1e-7)
   assert np.all(numer<=4*np.pi*hs+1e-7)
   kern=numer/(N*N*4*np.sin(np.pi*hs/N)**2)
   for L in (.25,.5,1.):
    var=2*(N/ngrid)*np.sum(np.minimum(hs,L)*kern)
    assert var<=10*a*(1+math.log(1+L/a))+1e-8
    checks+=1
print(f"PASS: {arc} exact circular cross-arc counts, {coeff} rational positive frequency bounds, {checks} numeric Hardy Fourier mean/zero mass and averaged projection variances.")
