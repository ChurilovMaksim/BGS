#!/usr/bin/env python3
"""Finite diagnostics: exact Laguerre factorial coefficient norms, sequential
sphere block density telescoping and log comparison, positive product brackets
and explicit growing-cell/degree costs. No native large-N matrix simulation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import math, itertools
from fractions import Fraction as F
import numpy as np
rng=np.random.default_rng(20261227)

def lag(d): return [F((-1)**j*math.comb(d,j),math.factorial(j)) for j in range(d+1)]
def mul(a,b):
 c=[F(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return c
def add(a,b):return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]
def facnorm(a):return sum(abs(x)*math.factorial(j) for j,x in enumerate(a))
def integ(a):return sum(x*math.factorial(j) for j,x in enumerate(a))

# Exact rational product Laguerre coefficients, positive square Hardy and
# nonnegative factorial norm bound, including x times squared factors.
Ls=[lag(j) for j in range(13)]; checks=0
for i,j in itertools.product(range(13),repeat=2):
 a=mul(Ls[i],Ls[j]);assert facnorm(a)<=3**(i+j)
 assert facnorm([F(0)]+a)<=(i+j+1)*3**(i+j)
 checks+=2
for k in range(0,9):
 for draw in range(30):
  aa=[F(int(z)) for z in rng.integers(-4,5,k+1)];bb=[F(int(z)) for z in rng.integers(-4,5,k+1)]
  p=mul(aa,aa);q=mul(bb,bb);g=add(p,[F(0)]+q);n=len(g)-1
  while n and g[n]==0:n-=1
  g=g[:n+1];v=integ(g);assert v>=0 and facnorm(g)<=100**n*v
  # Hardy uses degree k of p polynomial, not degree of its square.
  assert integ(p)<=(k+1)*integ([F(0)]+p)
  checks+=2
print('PASS exact factorial norm / positive Hardy checks',checks)

# Exact prefactor telescoping for small p,q,N.
count=0
for N in range(8,41):
 for p in range(1,5):
  for q in range(1,5):
   if p+q>N//2:continue
   sequential=F(1);closed=F(1)
   for j in range(1,q+1):
    sequential*=F(math.factorial(N-j),math.factorial(N-p-j)*N**p)
    for i in range(1,p+1):closed*=F(N-i-j+1,N)
   assert sequential==closed<=1
   count+=1
print('PASS exact complex-sphere normalizing products',count)

# Numeric determinant telescoping and density/log comparison on arbitrary
# admissible small blocks. Includes near-boundary blocks; no probability model
# for the actual native spectrum used here.
maxerr=0.; cases=0
for N in [20,41,90]:
 for p,q in [(1,1),(2,3),(4,2),(4,4)]:
  if p+q>N//2:continue
  const=sum(math.log1p(-(i+j-1)/N) for i in range(1,p+1) for j in range(1,q+1))
  for _ in range(20):
   Y=(rng.normal(size=(p,q))+1j*rng.normal(size=(p,q)))/np.sqrt(2)
   v=np.linalg.norm(Y,2)**2
   if v>=.8*N or rng.random()<.25:Y*=np.sqrt((.1+.89*rng.random())*N/v)
   C=np.eye(p,dtype=complex);seq=0.
   for j in range(1,q+1):
    z=Y[:,j-1]/np.sqrt(N);c=np.linalg.slogdet(C)[1];zeta=float(np.vdot(z,np.linalg.solve(C,z)).real)
    assert zeta<1+1e-12 and zeta<1
    seq+=sum(math.log1p(-(i+j-1)/N) for i in range(1,p+1))-c+(N-p-j)*math.log1p(-zeta)+float(np.vdot(Y[:,j-1],Y[:,j-1]).real)
    C-=np.outer(z,z.conj())
   W=float(np.vdot(Y,Y).real);closed=const+W+(N-p-q)*np.linalg.slogdet(np.eye(q)-Y.conj().T@Y/N)[1]
   maxerr=max(maxerr,abs(seq-closed));assert abs(seq-closed)<1e-9
   assert closed<=q*(p+q)**2/(2*(N-p-q))+1e-9
   if W<=N/2:assert closed>=const-W**2/N-1e-9
   cases+=1
print('PASS complex-block density numeric telescoping cases',cases,'max residual',maxerr)

# Truncated shifted exponential conditional moments: exact-integration
# formulas at finite thresholds; continuous endpoint choices irrelevant.
tests=0
for a in [0.,.01,1.,10.,100.]:
 for width in [.001,.2,1.,4.,30.,math.inf]:
  if math.isinf(width):mu=1.;sec=2.
  else:
   den=-math.expm1(-width)
   mu=(1-(width+1)*math.exp(-width))/den
   sec=(2-(width*width+2*width+2)*math.exp(-width))/den
  assert 0<=mu<=1+1e-9 and 0<=sec<=2+1e-9
  assert a+mu<=a+1+1e-9 and a*a+2*a*mu+sec<=a*a+2*a+2+1e-9
  tests+=1
print('PASS truncated shifted Exp conditional moment diagnostics',tests)

# Pointwise tensor upper and lower positive-gap bracket, exact rationals.
rect=0
for l in range(1,9):
 for _ in range(100):
  i=[int(x) for x in rng.integers(0,2,l)];u=[F(a)+F(int(b),10) for a,b in zip(i,rng.integers(0,30,l))];g=[b-a+F(int(c),10) for a,b,c in zip(i,u,rng.integers(0,30,l))]
  U=math.prod(u);H=sum(g[j]*math.prod(u[k] for k in range(l) if k!=j) for j in range(l));I=math.prod(i)
  assert U-H<=I<=U and H>=0;rect+=1
print('PASS exact positive product brackets',rect)

# Exact degree example: gamma=u=1/9, delta=1/28 satisfy u+3gamma<1/2,
# and cell exponent 3delta<min(gamma,u).
g=u=F(1,9);d=F(1,28)
assert u+F(18,5)*g<F(3,5) and u+2*g<F(1,2) and u+3*g<F(1,2) and u+F(7,2)*g<F(5,8)
assert 3*d<min(g,u)
print('PASS all exact/finite joint entry tests; no native CDF simulation.')
