if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from itertools import product, combinations
from fractions import Fraction as Q
from collections import Counter
from math import gcd, comb
import random
rng=random.Random(466472)
# Verify Möbius maximal-sector witness exactly for arbitrary integer coefficients.
witness=0
for n in range(3,10):
 for m in range(1,n//2+1):
  a={S:rng.randrange(-3,4) for S in combinations(range(n),m)}
  dis=sum(a[S]*a[T] for S,T in product(a,repeat=2) if not set(S)&set(T))
  power=sum(a[S]**2*a[T]**2 for S,T in product(a,repeat=2) if not set(S)&set(T))
  r=w=0
  for j in range(m+1):
   for J in combinations(range(n),j):
    r+=(-1)**j*sum(v for S,v in a.items() if set(J)<=set(S))**2
    w+=(-1)**j*sum(v*v for S,v in a.items() if set(J)<=set(S))**2
  assert (dis,power)==(r,w);witness+=1
# Pell factorization and independently count fibers via recurrence states.
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def sub(A,B):return tuple(tuple(x-y for x,y in zip(a,b)) for a,b in zip(A,B))
I=((1,0),(0,1)); B=((6,-1),(1,0)); BI=((0,1),(-1,6))
P=[I]
for m in range(1,61):P.append(mul(P[-1],B))
u=[0,1]
for i in range(1,31):u.append(6*u[-1]-u[-2])
pell=0
for m in range(1,61):
 if m%2==0:k=m//2;t=u[k];R=mul(P[k],sub(B,BI))
 else:k=m//2;t=1+sum(P[i][0][0]+P[i][1][1] for i in range(1,k+1));R=mul(P[k],sub(B,I))
 assert sub(P[m],I)==tuple(tuple(t*x for x in row) for row in R)
 for N in (3,5,7,9,11,15,21,25,27,35,41):
  G=gcd(N,t); A=sub(P[m],I)
  H=Counter(((A[0][0]*x+A[0][1]*y)%N,(A[1][0]*x+A[1][1]*y)%N) for x,y in product(range(N),repeat=2))
  assert set(H)==set(product(range(0,N,G),repeat=2)) and set(H.values())=={G*G};pell+=1
# exact double-word shift identity including m=1,2 using arbitrary insertion forces.
shift=0
for N in (3,5,7,9,15):
 i8=pow(8,-1,N);i4=pow(4,-1,N)
 for m in range(1,8):
  def L(x):return [(x[i-1]-6*x[i]+x[(i+1)%m])%N for i in range(m)]
  def phase(x,h):return (i8*sum(a*b for a,b in zip(x,L(x)))+i4*sum(a*b for a,b in zip(h,x)))%N
  for _ in range(40):
   x,y,p,q,s=([rng.randrange(N) for i in range(m)] for z in range(5))
   d=[a-b for a,b in zip(x,y)]
   xx=[a+4*b for a,b in zip(x,s)];yy=[a+4*b for a,b in zip(y,s)]
   assert (phase(xx,p)-phase(yy,q)-phase(x,p)+phase(y,q))%N==sum((a+b-c)*z for a,b,c,z in zip(L(d),p,q,s))%N
   shift+=1
# Exact periodic inverse row sums and open Dirichlet inverse.
def inverse(A):
 n=len(A); M=[list(map(Q,row))+[Q(i==j) for j in range(n)] for i,row in enumerate(A)]
 for i in range(n):
  j=next(j for j in range(i,n) if M[j][i]);M[i],M[j]=M[j],M[i]
  v=M[i][i];M[i]=[z/v for z in M[i]]
  for j in range(n):
   if j!=i:
    v=M[j][i];M[j]=[x-v*y for x,y in zip(M[j],M[i])]
 return [r[n:] for r in M]
shadow=0
for m in range(1,14):
 for cyclic in [False,True]:
  A=[[Q(6*(i==j)-((i-1)%m==j if cyclic else i-1==j)-((i+1)%m==j if cyclic else i+1==j)) for j in range(m)] for i in range(m)]
  R=inverse(A)
  assert all(x>=0 for r in R for x in r) and max(map(sum,R))<=Q(1,4)
  if cyclic:assert all(sum(r)==Q(1,4) for r in R)
  shadow+=1
# Degree budgets, symbol constants and scalar force margins exactly rational.
assert Q(1)+Q(4,10)+Q(4,100)+Q(4,100)+Q(1,10)==Q(79,50)
assert Q(1,36)-4*Q(1,100000)*52*3>Q(1,50)
budget=0
for E in range(1,12):
 for p in range(E+1):
  for D in range(2*E,3*E-p+1):
   for nu in range(20):
    I0=max(E,E-p+nu)
    for d in range(D//2+12*nu+1):
     assert D+d<=15*I0;budget+=1
print(dict(disjoint_mobius_witnesses=witness,exact_pell_fibers=pell,common_shift_checks=shift,exact_shadow_inverses=shadow,rank_budget=budget))
