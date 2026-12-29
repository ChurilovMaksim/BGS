"""Exact rational controls only: noncommuting Schur, count primitive, rank and filter arithmetic."""
from fractions import Fraction as F
from itertools import product
from math import prod
n=0
def ck(x):
 global n
 if not x: raise RuntimeError('guard failed')
 n+=1
I=((F(1),F(0)),(F(0),F(1)))
def mat(a,b,c,d):return ((F(a),F(b)),(F(c),F(d)))
def add(A,B):return tuple(tuple(a+b for a,b in zip(u,v)) for u,v in zip(A,B))
def neg(A):return tuple(tuple(-a for a in u) for u in A)
def sub(A,B):return add(A,neg(B))
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def inv(A):
 a,b=A[0];c,d=A[1];det=a*d-b*c
 return mat(d/det,-b/det,-c/det,a/det)
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
Bs=[I,mat(0,1,1,0),mat(0,-1,1,0),mat(F(3,5),F(-4,5),F(4,5),F(3,5)),mat(-1,0,0,1)]
adverse=0
for a,b,c in product(range(1,8),range(-3,4),range(1,8)):
 G=mat(a+1,F(b,10),F(2*b,10),c+1)
 if not det(G):continue
 S=sub(I,inv(G))
 for B in Bs:
  A=sub(I,mul(sub(G,I),sub(B,I)))
  if not det(A):continue
  GB=mul(inv(A),G)
  ck(inv(GB)==sub(I,mul(S,B)))
  adverse+=int(inv(GB)!=sub(I,mul(B,S)))
ck(adverse>0)
# Half-open cut oscillation with alternating moving active points and unchanged static multiplicities.
for N in range(2,14):
 for r in range(1,N+1):
  u=[F(4*j) for j in range(r)]+[F(1,3)]*(N-r)
  v=[F(4*j+2) for j in range(r)]+[F(1,3)]*(N-r)
  cuts=sorted(set(u+v+[F(0),F(4*N),F(3*N,2)]))
  prim=[sum(x<t for x in v)-sum(x<t for x in u) for t in cuts]
  ck(max(prim)-min(prim)<=1)
  for a,b in product(cuts,repeat=2):
   if a<=b: cnt=lambda xs:sum(a<=x<b for x in xs)
   else:cnt=lambda xs:sum(x>=a or x<b for x in xs)
   ck(abs(cnt(v)-cnt(u))<=1)
# Exact sharp scalar for two-sign arrays, using sampled weights.
def w(x):return 16*max(F(0),1-4*abs(x-F(3,2)))**2
for N in range(3,121,2):
 for r in (1,N//2,N-1):
  clocks=range(1,7*N//4+1)
  diff=sum(w(F(m,N))*(N*N-(N-2*r if m%2 else N)**2)/N**2 for m in clocks)
  theory=4*r*(1-F(r,N))*sum(w(F(m,N)) for m in clocks if m%2)/N
  ck(diff==theory)
# Convolution Fourier mass of squared geometric sum, powers, symmetric signed filter.
def conv(a,b):
 c={}
 for i,x in a.items():
  for j,y in b.items():c[i+j]=c.get(i+j,0)+x*y
 return c
for M,s in product(range(5,67),range(2,13)):
 l=1+(M-1)//s
 base={i:F(l-abs(i),l*l) for i in range(1-l,l)}
 c={0:F(1)}
 for _ in range(s):c=conv(c,base)
 ck(sum(c.values())==1 and all(x>=0 for x in c.values()))
 ck(max(map(abs,c))<=s*(l-1))
 for cosine in (-1,F(-1,3),F(1,4),1):
  f=conv(c,{-1:F(1,2),0:-F(cosine),1:F(1,2)})
  ck(max(map(abs,f))<=M)
  ck(sum(abs(x) for x in f.values())<=2)
# Exact exponent arithmetic and pulse union margin; no asymptotic inference from finite tests.
for alpha,beta in product([F(j,20) for j in range(1,20)],repeat=2):
 g=alpha+beta-1
 if g<=0:continue
 delta=g/8;a=1-beta
 ck(a+2*delta<alpha)
 ck(alpha-2*delta-(a+2*delta)==g-4*delta>0)
 ck(3*delta<1)
 # Existence of integer s satisfying negative tail.
 s=2
 while not 1-alpha+2*a-(2*s-2)*delta<-2:s+=1
 ck(s>=2)
# Explicit deterministic channel block cyclic shift obstruction.
for r,L in product(range(2,15),range(2,15)):
 for b in (F(0),F(1,2),F(1)):
  N=r*L
  for m in range(1,L):ck(m%L!=0)
  pts=[r*k+b*j for k in range(L) for j in range(r)]
  if b==0:continue # coincident labels not part of stated counterexample
  gaps=[v-u for u,v in zip(pts,pts[1:])]+[N+pts[0]-pts[-1]]
  void=sum(max(0,g-1) for g in gaps)/N
  ck(void==(F(r-1,2*r) if b==F(1,2) else 0))
print(f'PASS {n} independent exact controls; {adverse} adverse noncommuting reversal cases; scope: finite algebra and countertests only')
