#!/usr/bin/env python3
if not __debug__:
 raise SystemExit('Refuse optimized mode')
import numpy as np
import math
R=np.array([[3,2],[4,3]],dtype=object); Ri=np.array([[3,-2],[-4,3]],dtype=object)
S=R.T; lam=3+2*math.sqrt(2)
def Rpow(t):return np.linalg.matrix_power(R if t>=0 else Ri,abs(t))
def balanced(k):
 best=(sum(int(x)**2 for x in k),0,k)
 for j in range(-50,51):
  v=Rpow(j)@k; L=sum(int(x)**2 for x in v)
  if L<best[0]:best=(L,j,v)
 return best[1],best[2]
def check():
 rng=np.random.default_rng(42); err=0; ratio=0
 for _ in range(500):
  t=rng.integers(-7,8,7); n=rng.integers(-9,10,(7,2))
  k=sum((Rpow(int(s))@v for s,v in zip(t,n)),np.array([0,0],dtype=object))
  if not any(k):continue
  j,kap=balanced(k); span=int(max(t)-min(t))
  ratio=max(ratio,math.sqrt(sum(int(x)**2 for x in kap))/(len(t)*lam**(span/2)))
  assert np.all(Rpow(-j)@kap==k)
  x=rng.random(2); n_j=-j
  def e(v,x):return np.exp(2j*np.pi*float(v@x))
  def u(x):
    if n_j>=0:return sum(e(Rpow(i)@kap,x) for i in range(n_j))
    return -sum(e(Rpow(i)@kap,x) for i in range(n_j,0))
  diff=e(k,x)-e(kap,x); err=max(err,abs(diff-(u(np.asarray(S,dtype=float)@x)-u(x))))
  # Floating high frequencies cause mild roundoff, exact identity algebraic.
 assert err<1e-4
 return ratio,err
if __name__=='__main__':
 print('balanced half-span maximum scaled and finite coboundary error',check())
 print('PASS finite balanced Fourier and telescoping checks (not analytic convergence proof)')
