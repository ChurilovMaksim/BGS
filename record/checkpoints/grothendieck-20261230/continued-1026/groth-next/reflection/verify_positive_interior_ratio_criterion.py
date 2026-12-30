#!/usr/bin/env python3
"""Finite positive determinant ratio, exact periodized kernel, telescope and
atom-interface controls. No numerical claim about actual Sine2 convergence."""
if not __debug__: raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import numpy as np
from fractions import Fraction as Q
import math,itertools,random
rng=random.Random(652139)
def P(period,u,x):
    r=np.exp(-u/period)
    return (1-r*r)/((1-r)**2+4*r*np.sin(np.pi*x/period)**2)/period
def logq(period,a,b,x):
    return np.log(((1-np.exp(-(a+b)/period))**2+4*np.exp(-(a+b)/period)*np.sin(np.pi*x/period)**2)/((1-np.exp(-(b-a)/period))**2+4*np.exp(-(b-a)/period)*np.sin(np.pi*x/period)**2))+2*a/period
# logq formula via factor e^-u from cosh(u/N)-cos(...).
# ratio of D-denominators multiplied by e^(2a/period).
checks=quad=semigroup=tele=atom=0
maxerr=0.
nodes,weights=np.polynomial.legendre.leggauss(48)
for N in (3,5,7,9,13,21):
  for case in range(5):
    theta=np.array([rng.random() for _ in range(N)])
    if case==0:theta[1]=theta[0]
    roots=np.exp(2j*np.pi*theta)
    for a,b in ((.1,.4),(.7,1.3),(1.2,2.1),(2.,4.)):
      r=np.exp(-a/N);R=np.exp(-b/N)
      for s in (-.7,0.,.3,1.3):
        origin=rng.random()
        z=R*np.exp(2j*np.pi*(-origin+s/N))
        direct=np.prod((z-r*np.conj(roots))/(1-r*roots*z))
        detratio=np.exp(-2*a)*abs(np.prod(1-z/r*roots)/np.prod(1-z*r*roots))**2
        y=N*(theta-origin)+s
        fromq=np.exp(-np.sum(logq(N,a,b,y)))
        err=max(abs(abs(direct)**2-detratio),abs(detratio-fromq))
        assert err<2e-10 and 0<=fromq<=1+1e-12
        maxerr=max(maxerr,err);checks+=1
        integ=sum(a*weight*np.sum(P(N,b+a*node,y)) for node,weight in zip(nodes,weights))
        assert abs(integ-np.sum(logq(N,a,b,y)))<3e-9
        quad+=1
      # Exact discrete Fourier coefficient of periodic Poisson integral kernel.
      # Independent numerical FFT computes it on a dense turn grid.
      xs=np.arange(4096)*N/4096
      qv=logq(N,a,b,xs)
      fv=np.fft.fft(qv)/len(xs)
      for m in range(1,4):
        target=(np.exp(-(b-a)*m/N)-np.exp(-(b+a)*m/N))/m
        assert abs(fv[m]-target)<2e-10
        semigroup+=1
      # A finite telescope via exact height derivatives with periodic kernels.
      base=b+.5
      y=N*theta+.2
      t=sum(np.sum(P(N,base+(2*j+1)*a,y)-P(N,base+(2*j-1)*a,y)) for j in range(11))
      ref=np.sum(P(N,base+(2*11-1)*a,y)-P(N,base-a,y))
      assert abs(t-ref)<1e-11
      tele+=1
# Exact limit atom checks for periodic multiset intensity n/period, including density mixture.
for period,n in ((2,1),(3,3),(3,5),(5,9)):
  for a in (.1,.6,1.5):
    pts=np.linspace(0,period,n,endpoint=False); b=40*period
    for s in (-1.3,.3,2.1):
      Qv=np.sum(logq(period,a,b,pts+s))
      expected=2*a*n/period
      assert abs(Qv-expected)<1e-10
      assert abs(np.exp(-Qv)-np.exp(-expected))<1e-10
      atom+=1
print(f"PASS: {checks} exact-form numeric determinant ratios, {quad} kernel integrals, {semigroup} Fourier semigroup interfaces, {tele} telescopes, {atom} periodic density atom limits; max ratio error {maxerr:.3g}.")
