if not __debug__:raise RuntimeError('optimized interpreter forbidden')
from fractions import Fraction as Q
from pathlib import Path
import tempfile,os
import numpy as np
from flint import arb
from dom_anchored import stream_product,gram_norm
from rest_dyadic import norms,gamma,TINY
rng=np.random.default_rng(208)
def q(z):return (Q.from_float(float(z.real)),Q.from_float(float(z.imag)))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def ar(x):return arb(x.numerator)/arb(x.denominator)
n=0
with tempfile.TemporaryDirectory() as td:
 for d in (5,17,33,65):
  A=(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))/7
  B=(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))/13
  np.save(Path(td)/'a.npy',A);np.save(Path(td)/'b.npy',B)
  A=np.load(Path(td)/'a.npy',mmap_mode='r');B=np.load(Path(td)/'b.npy',mmap_mode='r')
  M=stream_product(A,B,str(Path(td)/'out.npy'),rows=8)
  fa,sa=norms(A);fb,sb=norms(B)
  gc=arb(2).sqrt()*gamma(2*d+2);tiny=64*d*d*TINY
  e=gc*fa*fb+tiny
  # Independent exact rational dots for every entry; full Frobenius error.
  err=Q(0)
  for i in range(d):
   for j in range(d):
    x=(Q(0),Q(0))
    for k in range(d):x=add(x,mul(q(A[i,k]),q(B[k,j])))
    y=q(M[i,j]);err+=(x[0]-y[0])**2+(x[1]-y[1])**2;n+=1
  assert ar(err)<=e*e
  f,s=norms(M);g=gram_norm(M,f,gc,tiny)
  # Exact rational random vector actions below computed Gram norm upper.
  for _ in range(5):
   v=[(Q(int(rng.integers(-5,6)),7),Q(int(rng.integers(-5,6)),7)) for _ in range(d)]
   z=Q(0)
   for i in range(d):
    a=(Q(0),Q(0))
    for k in range(d):a=add(a,mul(q(M[i,k]),v[k]))
    z+=a[0]*a[0]+a[1]*a[1]
   w=sum(a*a+b*b for a,b in v)
   assert ar(z)<=g*g*ar(w);n+=1
print(n,'exact rational streamed dot/vector guards passed')
