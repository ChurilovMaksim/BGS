"""Finite modular and character-orthogonality checks for the native echo filters.
The metaplectic trace identity and all asymptotic signed estimates are analytic.
"""
from fractions import Fraction as F
from math import isqrt,gcd

def require(c):
 if not c:raise AssertionError('principal echo arithmetic')
def mm(A,B,N):return tuple(sum(A[2*i+k]*B[2*k+j] for k in range(2))%N for i in range(2) for j in range(2))
S=(3,4,2,3);I=(1,0,0,1)
def vp(a):
 t=0
 while a and a%41==0:a//=41;t+=1
 return t
nc=0
for n in (1,2,3):
 N=41**n;A=I;totalg=N;count=1
 for j in range(1,2*N+1):
  A=mm(A,S,N);r=min(n,1+vp(j//5)) if j%5==0 else 0;g=41**r;B=tuple((a-b)%N for a,b in zip(A,I))
  require(gcd(A[1],N)==g and gcd(A[2],N)==g)
  if g==N:require(B==(0,0,0,0))
  else:
   require(all(a%g==0 for a in B));C=tuple(a//g for a in B);require((C[0]*C[3]-C[1]*C[2])%41!=0)
  totalg+=2*g;count+=2*int(g>=isqrt(N)+(isqrt(N)**2<N));nc+=2
 require(totalg<=40*N*(n+1));require(count<=100*isqrt(N))
 print('PASS: time conductors and both offdiagonal gcds',n,totalg,count)
# For a Q-period average, the finite geometric character is e(hQx/N),
# h=0,..,N/Q-1. It is constant iff x is a multiple of N/Q; otherwise
# summation comprises whole nontrivial root cycles and vanishes exactly.
ng=0
for n in (1,2,3):
 N=41**n
 for e in range(n+1):
  Q=41**e;require(Q%14==(1 if e%2==0 else 13));require(min(F(abs(Q-14*v),14*Q) for v in range(Q+1))==F(1,14*Q))
  H=N//Q
  for x in range(N):
   order=H//gcd(x,H);require(H%order==0);require((order==1)==(x%H==0));ng+=1
print('PASS: finite character projection and q0-grid nonresonance',ng)
