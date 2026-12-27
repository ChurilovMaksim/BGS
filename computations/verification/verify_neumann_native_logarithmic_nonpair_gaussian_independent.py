#!/usr/bin/env python3
"""Independent exact finite complex Wick and flattening variance controls.
Discrete Gaussian-moment surrogate matches all moments through degree four.
Complex integer arithmetic is represented exactly by IEEE complex here: all
operations restricted to small integral real/imaginary parts (<2^53).
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product
import random
rng=random.Random(1817)
def inner(a,b): return sum(x.conjugate()*y for x,y in zip(a,b))
def adj(A):return [[x.conjugate() for x in col] for col in zip(*A)]
def mm(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def trace(A):return sum(A[i][i] for i in range(len(A)))
def proj(v):return [[x*y.conjugate() for y in v] for x in v]
def norm2(A):return sum(abs(x.real)**2+abs(x.imag)**2 for row in A for x in row)
def scale(A,a):return [[a*x for x in row] for row in A]
def sub(A,B):return [[x-y for x,y in zip(u,v)] for u,v in zip(A,B)]
def partial(A,d,e,first):
 return [[sum(A[i*e+k][j*e+k] for k in range(e)) for j in range(d)] for i in range(d)] if first else [[sum(A[k*e+i][k*e+j] for k in range(d)) for j in range(e)] for i in range(e)]
# η=0 with weight4, otherwise ±1,±i with weight1; γ=√2 η.
# Eγ=Eγ²=0, E|γ|²=1, E|γ|⁴=2; independent entries.
points=[(0j,4),(1+0j,1),(-1+0j,1),(1j,1),(-1j,1)]
cases=outcomes=0
for d,e,g in product((2,3),(2,3),(1,2,3)):
 for rep in range(3):
  n=d*e
  C=[[complex(rng.randrange(-2,3),rng.randrange(-2,3)) for _ in range(g)] for _ in range(n)]
  O=[[complex(rng.randrange(-2,3),rng.randrange(-2,3)) for _ in range(n)] for _ in range(n)]
  L=mm(C,adj(C)); RA,RC=partial(L,d,e,True),partial(L,d,e,False)
  EL=trace(L); EO=trace(mm(O,L)); target=trace(mm(mm(mm(O,L),adj(O)),L))
  vRA=vRC=vNorm=vQuad=0; checkA=[[0j]*d for _ in range(d)]; checkC=[[0j]*e for _ in range(e)]
  for atoms in product(points,repeat=g):
   eta=[a[0] for a in atoms]; wt=1
   for a in atoms:wt*=a[1]
   v=[sum(x*y for x,y in zip(row,eta)) for row in C]
   YY=scale(proj(v),2);a=partial(YY,d,e,True);c=partial(YY,d,e,False)
   vRA+=wt*norm2(sub(a,RA));vRC+=wt*norm2(sub(c,RC))
   dn=trace(YY)-EL;dq=trace(mm(O,YY))-EO
   vNorm+=wt*(dn.real**2+dn.imag**2);vQuad+=wt*(dq.real**2+dq.imag**2)
   for i,j in product(range(d),repeat=2):checkA[i][j]+=wt*a[i][j]
   for i,j in product(range(e),repeat=2):checkC[i][j]+=wt*c[i][j]
   outcomes+=1
  den=8**g
  assert checkA==scale(RA,den) and checkC==scale(RC,den)
  assert vRA==den*norm2(RC) and vRC==den*norm2(RA)
  assert vNorm==den*norm2(L) and vQuad==den*target
  # For actual proper complex coefficients the two real Hermitian dilations
  # share the variance diag(CC*, C*C), each half combined.
  for s in range(g):
   M=[[C[i*e+j][s] for j in range(e)] for i in range(d)]
   def dilation(M):
    return [[0j]*d+list(row) for row in M]+[list(row)+[0j]*e for row in adj(M)]
   D=dilation(M); Di=dilation(scale(M,1j)); D2=mm(D,D); Di2=mm(Di,Di)
   assert D2==Di2
   assert [row[:d] for row in D2[:d]]==mm(M,adj(M))
   assert [row[d:] for row in D2[d:]]==mm(adj(M),M)
  cases+=1
print('PASS',cases,'Gaussian covariance/partial Wick/complex dilation cases,',outcomes,'exact finite moment surrogate outcomes')
