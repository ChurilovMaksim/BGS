if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import combinations,product
from math import comb,factorial
from random import Random
# 1539 combinatorial degree bounds and exact coefficients of residual F/(i epsilon^2).
assert sum(comb(31+j,j)*len(range(j%2,3*j+1,2)) for j in range(1,5))==398616
assert 2*398616+31<10**6
jcases=0
for j in range(1,6):
 for l in range(1,j+1):
  for a in range(j-l+1):
   for k in range((j-l)%2,3*(j-l)+1,2):
    assert a+1<=j and k+l+2<=3*j and (k+l)%2==j%2;jcases+=1
for j in range(10):
 n=j+2;assert Q(1,factorial(n))-Q(1,factorial(n-1))==-Q(j+1,factorial(j+2))
for N in [41**n for n in range(1,8)]:assert N*N*Q(1,N)**3==Q(1,N)
# 1540 determinant supertrace across finite vertical tangent, graph numerator lambda>1.
def det(A):
 A=[list(map(Q,row)) for row in A]; d=Q(1); n=len(A)
 for i in range(n):
  j=next((j for j in range(i,n) if A[j][i]),None)
  if j is None:return Q(0)
  if j!=i:A[j],A[i]=A[i],A[j];d=-d
  a=A[i][i];d*=a
  for j in range(i+1,n):
   v=A[j][i]/a
   for k in range(i+1,n):A[j][k]-=v*A[i][k]
 return d
rng=Random(7651540); ncases=0
for n in range(0,7):
 for _ in range(40):
  M=[[Q(rng.randint(-8,8),50) for j in range(n)] for i in range(n)]
  alt=sum((-1)**k*sum((det([[M[i][j] for j in s] for i in s]) for s in combinations(range(n),k)),Q(0)) for k in range(n+1))
  assert alt==det([[int(i==j)-M[i][j] for j in range(n)] for i in range(n)]);ncases+=1
  t=Q(rng.randint(2,20)); lam=t*t; horiz=lam*(1-1/lam)**2
  assert horiz==lam+1/lam-2
  if alt: assert t/horiz/alt*alt*(1-1/lam)==1/(t-1/t)
# 1541 J^T D_A symmetric in sigma pairing, phase drift cancellation, exact chart rebase.
I=(Q(1),Q(0),Q(0),Q(1));L=(Q(3),Q(4),Q(2),Q(3))
def mul(a,b):return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def inv(a):D=a[0]*a[3]-a[1]*a[2];return tuple(x/D for x in (a[3],-a[1],-a[2],a[0]))
def mv(a,v):return (a[0]*v[0]+a[1]*v[1],a[2]*v[0]+a[3]*v[1])
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scl(c,a):return tuple(c*x for x in a)
def sig(a,b):return a[0]*b[1]-a[1]*b[0]
A={};p=I
for i in range(1,21):p=mul(p,L);A[i]=inv(sub(p,I))
pairs=0
for d,r in combinations(range(1,21),2):
 D=sub(A[d],A[r]);V=tuple(Q(rng.randint(-5,5),7) for _ in range(2));y=tuple(Q(rng.randint(-5,5),11) for _ in range(2));u=(Q(2,7),Q(-4,17));s=(Q(4,3),Q(5,19));S=Q(1,123)
 assert sig(mv(D,V),y)==sig(mv(D,y),V)
 old=scl(1/S,mv(D,V));z=sub(s,old);t=add(u,scl(S,s))
 assert add(add(u,mv(D,V)),scl(S,z))==t
 assert sig(u,y)+sig(mv(D,V),y)+S*sig(z,y)==sig(t,y)
 n0=(Q(1),Q(-2));u2=sub(u,mv(D,n0));s2=add(s,scl(1/S,mv(D,n0)));assert add(u2,scl(S,s2))==t
 pairs+=1
# CI algebraic adaptiveGramCap finite tests with arbitrary mu (negative allowed).
gram=0
for ell,s,mu in product([Q(1,3),Q(1),Q(2),Q(7)],[Q(1,13),Q(1),Q(5,2)],map(Q,range(-4,5))):
 if (ell*s)**2<=ell*s*(1+(ell-1)*mu): assert s<=(1+(ell-1)*mu)/ell;gram+=1
print('PASS 1539 degree cases',jcases,'1540 exterior determinant cases',ncases,'1541 exact phase/rebase cases',pairs,'CI Gram implications',gram)
