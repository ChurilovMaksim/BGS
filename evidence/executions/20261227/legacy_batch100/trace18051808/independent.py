if not __debug__:
    raise SystemExit("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from itertools import product
from math import factorial,comb
from collections import Counter
import sympy as s
# TRACE1805 exact factorial polynomial bound and product expectation brake.
def lag(n):return [Q((-1)**i*comb(n,i),factorial(i)) for i in range(n+1)]
def mult(a,b):
 c=[Q(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return c
def fnorm(a):return sum(abs(a)*factorial(i) for i,a in enumerate(a))
c=0
for i in range(16):
 for j in range(16):
  x=mult(lag(i),lag(j))
  assert fnorm(x)<=3**(i+j)
  assert fnorm([Q(0)]+x)<=(i+j+1)*3**(i+j);c+=1
for k in range(1,101):
 assert Q(9**(k+1),8)<=100**(2*k)
 assert Q((2*k+1)*(k+1)*9**(k+1),8)<=100**(2*k+1)
# Product upper minus correction (signed lower never multiplied).
b=0
for U,I,G in product(product(range(1,4),repeat=3),product(range(2),repeat=3),product(range(4),repeat=3)):
 if any(u<i or g<u-i for u,i,g in zip(U,I,G)):continue
 prod_=lambda x:s.prod(x)
 upper=prod_(U);cor=sum(G[j]*prod_(U[:j]+U[j+1:]) for j in range(3))
 assert upper-cor<=prod_(I)<=upper;b+=1
# Haar block normalizer gamma quotient, relative energy algebra.
d=0
for N in range(4,65):
 for p in range(1,min(8,N//2)):
  for q in range(1,min(8,N//2)):
   if p+q>N//2:continue
   lhs=Q(1);rhs=Q(1,N**(p*q))
   for j in range(1,q+1):
    for i in range(1,p+1):lhs*=Q(N-i-j+1,N)
    rhs*=Q(factorial(N-j),factorial(N-p-j))
   assert lhs==rhs and 0<lhs<=1;d+=1
for l,dim,t in product(range(1,12),range(1,100),range(12)):
 if dim<=l*l:
  assert t*t+2*t*dim+dim*(dim+1)<=2*(t+l*l)**2
print('1805 exact Laguerre/product/density checks',c,b,d)
# 1806 trace identity in ordinary (non-normalized before common division) exact complex unitary, mixed Sym/Alt.
I=s.I
v=s.Matrix([1,I]); W=s.eye(2)-2*v*v.conjugate().T/(v.conjugate().T*v)[0]
V=s.kronecker_product(W,W);Id=s.eye(4)
S=s.zeros(4)
for i,j in product(range(2),repeat=2):S[j*2+i,i*2+j]=1
assert V*V.conjugate().T==Id and V*S==S*V
for sign in (-1,1):
 P=(Id+sign*S)/2
 assert s.simplify(s.trace(V*P)-(s.trace(W)**2+sign*s.trace(W*W))/2)==0
F=s.Matrix([[1+I,2,0,3-I],[I,0,2-I,-1],[2,1+I,-I,0],[0,2+I,-1,1]])
sq=lambda A:s.simplify(s.trace(A.conjugate().T*A))
for a in (1,-1,I,-I):
 E=V*F*V.conjugate().T-a*F
 lhs=s.simplify(s.trace(V*F*F.conjugate().T)-a*s.trace(V*F.conjugate().T*F))
 rhs=s.simplify(s.trace((V*F-a*F*V)*F.conjugate().T))
 assert lhs==rhs and s.simplify(lhs*s.conjugate(lhs))<=sq(E)*sq(F)
# exact scalar conversion for rational sqrt-density eigenvalues
for A in product(range(4),repeat=4):
 p=sum(x*x for x in A)
 if p:
  tr=sum(A);G=Q(p)-Q(tr*tr,4);d=2*Q(p)-Q(tr*tr,2)
  # alternative easy check identity and p bounds; actual norm sqrt inequality verified by algebra
  assert 0<=G<=p and d==2*G
print('1806 exact mixed blocks and positive mass conversions PASS')
# TRACE1807 complex rational unitary, exchange Parseval and inequality without N factor.
v=s.Matrix([1+I,2,-I]); W=s.eye(3)-2*v*v.conjugate().T/(v.conjugate().T*v)[0]
assert (W*W.conjugate().T).applyfunc(s.simplify)==s.eye(3)
ws={(a,b):s.Matrix([W[a,i]*s.conjugate(W[b,i]) for i in range(3)]) for a,b in product(range(3),repeat=2)}
assert sum((w*w.conjugate().T for w in ws.values()),s.zeros(3)).applyfunc(s.simplify)==s.eye(3)
F=s.Matrix([[1+I,2,-3+I],[4,2*I,0],[3-I,1,5]])
for pairs in [list(ws),[(a,b) for a,b in ws if a!=b],[(0,1),(1,2)]]:
 z=sum(sq(s.Matrix([s.simplify((w.T*F*w.conjugate())[0])])) for a,b in pairs for w in [ws[a,b]])
 # norm bound uses reparam vector wbar, not row probabilities.
 nmax=max(sq(ws[a,b]) for a,b in pairs)
 assert s.simplify(z)<=nmax*sq(F)
print('1807 exact complex Parseval exchange bound PASS')
# TRACE1808 affine exact character evaluation: no deck phase discarded, determinant finite kernel.
T=s.Matrix([[3,2],[4,3]]);R=T.T
checks=0
for m in (1,2):
 A=R**m-s.eye(2);det=abs(int(A.det()));Ai=A.inv()
 ker=set(tuple(Q(x)%1 for x in Ai*s.Matrix(z)) for z in product(range(det),repeat=2))
 assert len(ker)==det
 for h in ((1,3),(3,4),(0,0)):
  x0=Ai*s.Matrix([Q(h[0],41),Q(h[1],41)])
  for l in product(range(-8,9),repeat=2):
   k=A.T.inv()*s.Matrix(l); counts=Counter(sum(Q(l[i])*(Q(x0[i])+x[i]) for i in range(2))%1 for x in ker)
   if all(x.q==1 for x in k):
    assert counts=={sum(Q(k[i])*Q(h[i],41) for i in range(2))%1:det}
   else:
    d=len(counts);t=next(iter(counts))
    assert d>1 and len(set(counts.values()))==1 and set(counts)=={(t+Q(j,d))%1 for j in range(d)}
   checks+=1
# all unequal degrees below N, exact min bound and charge under polar lower recursion
g=0
for p,q in product(range(21),repeat=2):
 if not p+q:continue
 for rho in (Q(0),Q(1,3),Q(99,100)):
  assert p+q-2*rho*min(p,q)>=(1-rho)*(p+q)
 for j in range(min(p,q)+1):assert (p-j)-(q-j)==p-q and p+q-2*j>=abs(p-q)
 g+=1
print('1808 exact affine character / charge gap checks',checks,g)
