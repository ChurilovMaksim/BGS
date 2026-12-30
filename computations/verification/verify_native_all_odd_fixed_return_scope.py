#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import itertools
import json
from collections import Counter
import numpy as np
rng=np.random.default_rng(20261230)
prod=trace=bare=hom=0
# Exact doubled-exponent Weyl product, including wrapped labels and odd composites.
for N in range(3,202,2):
 for _ in range(60):
  a,b,c,d,j=(int(x) for x in rng.integers(-4*N,4*N+1,size=5))
  lhs=(b*(2*j+a)+d*(2*((j+a)%N)+c))%(2*N)
  rhs=((b+d)*(2*j+a+c)+a*d-b*c)%(2*N)
  assert lhs==rhs
  prod+=1
 for b in range(-N,N+1):
  if b%N==0: continue
  g=Counter((b*(2*j))%(2*N) for j in range(N))
  # Full repeated geometric orbit, exact exponent multiplicities.
  assert len(g)>1 and len(set(g.values()))==1
  assert {(x+2*b)%(2*N) for x in g}==set(g)
  trace+=1
# Exact chirp+Fourier factorization of bare covariance on small non-tower odd N.
for N in [3,5,7,9,15,21,25,27,35,41,45,63,77,81]:
 j=np.arange(N)
 F=np.exp(-2j*np.pi*np.outer(j,j)/N)/np.sqrt(N)
 def D(c): return np.diag(np.exp(-1j*np.pi*c*(j*j+N*j)/N))
 B=F.conj().T@D(-1)@F
 M=B@D(2)@B
 def W(a,b):
  out=np.zeros((N,N),complex)
  out[j,(j+a)%N]=np.exp(1j*np.pi*b*(2*j+a)/N)
  return out
 for a,b in itertools.product(range(-3,4),repeat=2):
  assert np.max(abs(M@W(a,b)@M.conj().T-W(3*a+4*b,2*a+3*b)))<2e-10
  bare+=1
# Hyperbolic integer cat acts nonvertically in both directions at every tested fixed date.
def mul(A,B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
for L in [((3,-4),(-2,3)),((3,4),(2,3))]:
 P=((1,0),(0,1))
 for d in range(1,151):
  P=mul(P,L)
  assert P[0][1]!=0 and P[0][0]*P[1][1]-P[0][1]*P[1][0]==1
  hom+=1
print(json.dumps(dict(exact_weyl_product=prod,exact_trace_geometric_orbit=trace,numeric_odd_bare_covariance=bare,integer_nonvertical_homology=hom),sort_keys=True))
