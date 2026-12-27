if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product,combinations
from math import prod,comb
# 1383 exact gauge metric identity in nontrivial rational 2x2 unitary.
M=((F(3,5),F(4,5)),(-F(4,5),F(3,5)));Mt=tuple(zip(*M))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))) for i in range(len(A)))
def add(A,B):return tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(A,B))
def scale(c,A):return tuple(tuple(c*x for x in a) for a in A)
def sq(A):return sum(x*x for a in A for x in a)/len(A)
for x,y in product(range(-3,4),repeat=2):
 B=((F(x),F(y)),(F(y),F(-x)))
 # centered P eigenvalue = (3/5)^2-(4/5)^2=-7/25
 h=F(x,1+F(7,25))
 Dh=((h,F(0)),(F(0),-h))
 C=mm(mm(Mt,B),M)
 G=add(add(B,scale(-1,Dh)),mm(mm(M,Dh),Mt))
 assert G[0][0]==G[1][1]==0
 assert sq(G)==sq(B)+2*C[0][0]*h
# 1385 graph alternating coefficient bound vs actual spanning tree count.
def connected(n,edges):
 parent=list(range(n))
 def root(x):
  while parent[x]!=x:x=parent[x]
  return x
 for x,y in edges:parent[root(x)]=root(y)
 return len(set(root(j) for j in range(n)))==1
graphs=0
for n1,n2 in product(range(1,4),repeat=2):
 E=list(product(range(n1),range(n1,n1+n2)));n=n1+n2
 for mask in range(1<<len(E)):
  edges=[e for j,e in enumerate(E) if mask>>j&1]
  if not connected(n,edges):continue
  c=t=0
  for h in range(n-1,len(edges)+1):
   for Fset in combinations(edges,h):
    if connected(n,Fset):
     c+=(-1)**h
     if h==n-1:t+=1
  assert abs(c)<=t<=n**(2*(n-1));graphs+=1
# 1385 exact union internal edges and exit variable count; all cyclic sets m<=10,L<m
intervals=0
for m in range(3,11):
 for L in range(2,m):
  for mask in range(1,1<<m):
   T=[j for j in range(m) if mask>>j&1];q=len(T)
   gaps=[(T[(j+1)%q]-T[j])%m or m for j in range(q)]
   edges={(s+j)%m for s in T for j in range(L-1)}
   covered={(s+j)%m for s in T for j in range(L)}
   exits={(s+L)%m for s in T}-covered
   assert len(edges)==sum(min(d,L-1) for d in gaps)
   assert len(exits)<=sum(d>=L-1 for d in gaps)
   intervals+=1
# 1387 multiset multiplicity squared counts.
for N in range(2,9):
 for k in (1,2,3):
  from collections import Counter
  cnt=Counter(tuple(sorted(w)) for w in product(range(N),repeat=k))
  lhs=sum(v*v for v in cnt.values())
  assert lhs==[0,N,2*N*N-N,6*N**3-9*N*N+4*N][k]
# 1388 exact angular Hessian rail values.
import sympy as sp
x=sp.symbols('x');r=(1-sp.cos(7*x))*(1+sp.cos(x))
A=sp.cos(7*x)+r/10+r*sp.sin(x)/100-sp.Rational(1,10)
B=(1+sp.cos(7*x))*(1-sp.cos(x))/100
assert tuple(sp.diff(z,x,2).subs(x,0) for z in (A,B))==(sp.Rational(-196,5),sp.Rational(1,50))
assert tuple(sp.diff(z,x,2).subs(x,sp.pi) for z in (A,B))==(sp.Rational(246,5),sp.Rational(49,50))
assert F(28,100)/(7*F(76,100))<F(6,100)
assert 49*F(76,100)*F(998,1000)-14*F(14,100)*F(6,100)-F(28,100)>36
# sinus/rank metrics
for N in range(2,50):
 for r in range(1,N//2+1):
  mu=F(r,N)
  assert (r*(1-mu)**2+(N-r)*mu*mu)/N==mu*(1-mu)
print('1383 exact tangent metric 49 cases; 1385 connected graph alternating sums',graphs)
print('1385 cyclic coverage/exit count',intervals)
print('1386 projection variance; 1387 exact multiplicities; 1388 rail Hessian bounds PASS')
