#!/usr/bin/env python3
"""Finite arithmetic/Poisson/metric controls only; no elliptic or native theorem certification."""
import sys
if sys.flags.optimize:
    raise RuntimeError("Assertions must be enabled")
import itertools, math, json, cmath
from collections import Counter
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad

exact = 0; wrong = 0; max_dft = 0.; metric_ctl = 0; max_metric=0.; max_det=0.; max_int=0.
# Enumerate all compositions up to length 5, and explicitly evaluate one-coordinate
# group homomorphism fibres; two-coordinate tensor product is exact.
for N in (2,3,4,5,7,9,11,41):
  for m in range(1,7):
    for c in range(1,min(4,m)+1):
      for cuts in itertools.combinations(range(1,m),c-1):
        ls=tuple(y-x for x,y in zip((0,)+cuts,cuts+(m,)))
        # repeated convolutions over exact integer cyclic arrays, independent of gcd prediction
        arr=[0]*N;arr[0]=1
        for ell in ls:
          nxt=[0]*N
          for a in range(N):
            for b in range(N):
              nxt[(a+ell*b)%N]+=arr[a]
          arr=nxt
        g=math.gcd(N,*ls)
        expect=N**(c-1)*g
        assert all(v==(expect if i%g==0 else 0) for i,v in enumerate(arr))
        assert sum(arr)==N**c
        # exact two-dimensional coefficient from product of one-dimensional fibres
        assert arr[0]**2==N**(2*(c-1))*g*g
        for b in range(N):
          z=sum(v*cmath.exp(2j*math.pi*b*j/N) for j,v in enumerate(arr))/N**c
          want=1 if all((ell*b)%N==0 for ell in ls) else 0
          max_dft=max(max_dft,abs(z-want)); assert abs(z-want)<2e-12
          if want != (b==0): wrong+=1
        exact+=1
# direct fixed-point counting under genuine tensor-factor permutation, not independent samples
pc=0
for N in (2,3,5):
  G=list(itertools.product(range(N),repeat=2))
  for m in (1,2,3):
    for p in itertools.permutations(range(m)):
      count=Counter()
      for a in itertools.product(G,repeat=m):
        if all(a[i]==a[p[i]] for i in range(m)):
          count[(sum(x[0] for x in a)%N,sum(x[1] for x in a)%N)]+=1
      remaining=set(range(m));ls=[]
      while remaining:
        i=min(remaining);j=i;l=0
        while j in remaining:
          remaining.remove(j);l+=1;j=p[j]
        ls.append(l)
      g=math.gcd(N,*ls); c=len(ls)
      assert len(count)==(N//g)**2
      assert set(count.values())=={N**(2*(c-1))*g*g}
      assert all(x%g==y%g==0 for x,y in count)
      pc+=1
# scalar winding Gaussian integral; scaling q cancels
for A, q, rr in itertools.product((.7,1.,2.3),(.13,1.,3.1),(.2,1.3,9.,31.)):
  v,err=quad(lambda u:A/(4*math.pi*q)*u**(-2)*math.exp(-rr/(4*q*u)),0,np.inf,epsabs=1e-10)
  target=A/(math.pi*rr)
  max_int=max(max_int,abs(v-target));assert abs(v-target)<3e-10
# finite-dimensional varying-metric identity in acyclic complexes and
# determinant ratios, including noncommuting metrics/insertion.
rng=np.random.default_rng(20270101)
def herm(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return (z+z.conj().T)/2
def pos(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return z.conj().T@z/n+np.eye(n)
def trace(a):return np.trace(a)
for n in (2,3,5,7):
  for _ in range(12):
    h0,h1=pos(n),pos(n);dh0,dh1=herm(n),herm(n)
    B0=np.linalg.solve(h0,dh0); B1=np.linalg.solve(h1,dh1)
    ds=[rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)) for _ in range(2)]
    diffs=[]
    for D in ds:
      adj=np.linalg.solve(h0,D.conj().T@h1);L0=adj@D;L1=D@adj
      dotL=-B0@L0+adj@B1@D
      for t in (.03,.2,.9):
        E0,E1=expm(-t*L0),expm(-t*L1)
        lhs=trace(dotL@E0)
        rhs=-trace(B0@L0@E0)+trace(B1@L1@E1)
        max_metric=max(max_metric,abs(lhs-rhs));assert abs(lhs-rhs)<1e-8
        metric_ctl+=1
      diffs.append(trace(np.linalg.solve(L0,dotL)))
    max_det=max(max_det,abs(diffs[0]-diffs[1]));assert abs(diffs[0]-diffs[1])<1e-8
# Nonacyclic countercontrol: prime det of rank-one D does depend on metric ratios.
D=np.diag([1.,0.]); H0=np.eye(2); H1=np.diag([2.,3.]); L0=np.linalg.solve(H0,D.T@H1)@D
assert np.linalg.eigvalsh(L0)[-1]==2 and np.linalg.eigvalsh(D.T@D)[-1]==1
print(json.dumps(dict(status='PASS',scope='finite cyclic arithmetic, flat Poisson coefficient integral, finite metric derivative only; no native BGS proof',
  exact_compositions=exact, permutation_fixed_tuple_checks=pc, non_coprime_adverse_fourier_support_controls=wrong,
  max_dft_normalized_error=max_dft, scalar_gaussian_integrals=36, max_integral_absolute_error=max_int,
  metric_matrix_controls=metric_ctl, max_metric_derivative_error=max_metric, max_acyclic_relative_logdet_derivative_error=max_det,
  nonacyclic_countercontrol=True),sort_keys=True,indent=2))
