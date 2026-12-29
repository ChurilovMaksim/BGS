#!/usr/bin/env python3
"""Independent 2-D rectangle and noncommuting moment tests on powers of one U."""
import itertools, json
from fractions import Fraction as F
from math import isqrt
if not __debug__:raise RuntimeError('Assertions required.')
Z=(F(0),)*4;I=(F(1),F(0),F(0),F(1))
def plus(A,B):return tuple(x+y for x,y in zip(A,B))
def sc(k,A):return tuple(k*x for x in A)
def mm(X,Y):a,b,c,d=X;e,f,g,h=Y;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def tr(X):a,b,c,d=X;return a,c,b,d
def sm(its):
 a=Z
 for x in its:a=plus(a,x)
 return a
def nrm(A):
 a,b,c,d=map(abs,A);return max(a+b,c+d,a+c,b+d)
def vec(x,y,sgn=1):return tuple(i+sgn*j for i,j in zip(x,y))
def per(x):u,v=x;return u+11*v
hs=list(itertools.product(range(-1,2),repeat=2));hs3=list(itertools.product(range(-3,4),repeat=2));N=89;zero=(0,0)
T=[Z]*N;T[0]=I;T[1]=sc(F(1,700),(F(2),F(1),F(-2),F(0)));T[11]=sc(F(1,1800),(F(0),F(-3),F(1),F(1)))
def moments(J,h):return sm(mm(tr(J[t]),J[(t-per(h))%N]) for t in range(N))
C={h:moments(T,h) for h in hs3}
gam=sum(nrm(plus(a,sc(-1,I if h==zero else Z))) for h,a in C.items())
assert gam<F(1,10)
quad=0;nc=0
for seed in range(1,5):
 A={zero:sc(F(1,77),I)}
 for h in hs:
  if h!=zero and h not in A:
   u,v=h;A[h]=sc(F(1,31*seed),(F(u),F(v+seed),F(u-v),F(1)))
   A[tuple(-x for x in h)]=tr(A[h])
 J1=[plus(T[t],sc(F(1,2),sm(mm(T[(t+per(u))%N],a) for u,a in A.items()))) for t in range(N)]
 for h in hs:
  lin=sc(F(1,2),sm(plus(mm(C[vec(h,u,-1)],a),mm(a,C[vec(h,u,-1)])) for u,a in A.items()))
  q=sc(F(1,4),sm(mm(mm(tr(a),C[vec(vec(h,u),v,-1)]),b) for u,a in A.items() for v,b in A.items()))
  assert moments(J1,h)==plus(C[h],plus(lin,q));quad+=1
  nc+=int(any(mm(C[vec(h,u,-1)],a)!=mm(a,C[vec(h,u,-1)]) for u,a in A.items()))
sumsq=0
for N0 in range(2,106):
 for n in range(1,N0):
  assert isqrt(N0*N0+n)==N0;sumsq+=1
# Exact aligned or nonaligned vertical + horizontal cuts, with cuts at boundaries flagged on both sides.
rect=0
for K in (4,7,10,19):
 for v,h in itertools.product(range(1,6),repeat=2):
  for sh in (F(0),F(1,47)):
   xc={((F(i,v)+sh)%1) for i in range(v)};yc={((F(i,h)+sh)%1) for i in range(h)}
   def flag(b,c):return any(F(b,K)<=z<=F(b+1,K) or (b==K-1 and z==0) for z in c)
   cells=sum(flag(a,xc) or flag(b,yc) for a,b in itertools.product(range(K),repeat=2))
   assert cells<=2*(v+h)*K<=4*v*h*K;rect+=1
print(json.dumps(dict(rectangular_closed_boundary_grids=rect,direct_multivariate_NC_response_identities=quad,cases_detecting_noncommutation=nc,integer_floor_square_controls=sumsq),indent=2,sort_keys=True))
