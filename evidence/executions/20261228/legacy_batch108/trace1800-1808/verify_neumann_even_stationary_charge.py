"""Exact finite geometry, root-energy, pure-charge and matrix-frame guards.
No actual nonlinear holonomy matrix is approximated by this small rational test."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import sympy as S
from itertools import product
from fractions import Fraction as Q
B=S.Matrix([[3,2],[4,3]]);I2=S.eye(2);L=B.inv().T
assert (B-I2).det()==-4 and ((B-I2)/2).det()==-1
assert (B-I2)*S.Matrix([-1,2])==S.Matrix([2,0]) # 2v2-v1
assert (B-I2)*S.Matrix([1,-1])==S.Matrix([0,2]) # v1-v2
torsion=[S.Matrix(x)/2 for x in product((0,1),repeat=2)]
for s in torsion:
 assert all(x.q==1 for x in (L-I2)*s)
 assert (s==S.zeros(2,1)) or (-1 in [(-1)**int((2*s)[0]),(-1)**int((2*s)[1])])
assert Q(7,1000)+585*Q(1,10**80)<Q(1,100)<Q(1,4)
assert Q(8,20)<1
N=3
u=S.Matrix([1,2,3]);W=S.eye(N)-2*u*u.T/(u.T*u)[0]
assert W*W.T==S.eye(N)
P=W.applyfunc(lambda a:a*a); G=P.T*P
assert G==G.T and G*S.ones(N,1)==S.ones(N,1)
E={(a,b):S.eye(N)[:,a]*S.eye(N)[b,:] for a in range(N) for b in range(N)}
def norm2(A):return sum(x*S.conjugate(x) for x in A)
def comm(A,B):return A*B-B*A
def kron(xs):return S.kronecker_product(*xs) if len(xs)>1 else xs[0]
rec=0
for r in (1,2):
 d=N**r;tu=list(product(range(N),repeat=r));Wk=kron([W]*r)
 def J(H):return sum((kron([H if b==a else S.eye(N) for b in range(r)]) for a in range(r)),S.zeros(d))
 C={k:J(M) for k,M in E.items()}
 Cw=[J(W.T*E[a,a]*W)for a in range(N)]
 groups={}
 for i,a in enumerate(tu):
  for j,b in enumerate(tu):
   q=tuple(a.count(v)-b.count(v)for v in range(N));groups.setdefault(q,[]).append((i,j))
 for q,coords in groups.items():
  X=S.zeros(d)
  for k,(i,j) in enumerate(coords):X[i,j]=(-1)**k*(1+k%3)
  Y=Wk*X*Wk.T;Z=Y-X
  ra=sum(norm2(comm(Cw[a],X)-q[a]*X)for a in range(N))
  rb=sum(norm2(comm(C[a,a],Z)-q[a]*Z)for a in range(N))
  assert ra==rb and rb<=16*r*r*norm2(Z)
  energy=sum(G[a,b]*norm2(comm(C[a,b],X)) for a in range(N)for b in range(N)if a!=b)
  assert energy<=ra
  if not any(q):assert rb<=4*r*r*norm2(Z)
  if any(q):
   for a in range(N):
    for b in range(a+1,N):
     if q[a]!=q[b]:
      assert norm2(comm(C[a,b],X))+norm2(comm(C[b,a],X))>=Q(1,4)*norm2(X)
  # exact root orthogonality independent of arbitrary coherent coefficients
  roots=[comm(C[a,b],X)for a in range(N)for b in range(N)if a!=b]
  assert all((A.conjugate().T*BB).trace()==0 for i,A in enumerate(roots)for j,BB in enumerate(roots)if i!=j)
  rec+=1
# Exact scalar diagonal leakage and commutator rotation.
U=S.diag(1,S.I,-1)
f=S.diag(1,-2,1);Y=W*f*W.T
D=S.diag(*[Y[a,a] for a in range(N)])
assert norm2(U*Y*U.conjugate().T-Y)<=4*norm2(Y-D)
assert norm2(Y-D)==norm2(f)-norm2(D)
# Exact coherent exchange frame and cap tested on arbitrary rational array.
ws=[S.Matrix([W[a,i]*W[b,i] for i in range(N)])for a in range(N)for b in range(N)]
assert sum((v*v.T for v in ws),S.zeros(N))==S.eye(N)
F=S.Matrix([[1,2,-1],[-3,5,4],[1,1,7]])
sel=[v for a in range(N)for b in range(N)if a!=b for v in [ws[a*N+b]]]
assert sum((v.T*F*v)[0]**2 for v in sel)<=max(norm2(v)for v in sel)*norm2(F)
for H in range(1,30):
 assert sum(Q(H-abs(k),H*H)for k in range(-H+1,H))==1
print('PASS exact torsion geometry,',rec,'coherent pure-charge rational root records, graph symmetry, diagonal leakage, exchange Parseval and Fejer')
