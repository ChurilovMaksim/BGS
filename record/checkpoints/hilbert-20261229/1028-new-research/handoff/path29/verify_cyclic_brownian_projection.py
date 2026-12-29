"""Finite discrete reroot and overlap control; this does not verify any infinite-dimensional CLT."""
if not __debug__: raise RuntimeError('optimized Python prohibited')
import json,sys
from itertools import product,combinations
from fractions import Fraction as Q
from math import comb,prod
from collections import Counter
import sympy as sp
C=Counter()
def check(k,t):
 if not t: raise ArithmeticError(k)
 C[k]+=1
def rot(x,t):return x[t:]+x[:t]
def pref(x):
 v=[0]
 for y in x:v.append(v[-1]+y)
 return v
for m in range(2,9):
 paths=list(product((-1,1),repeat=m))
 def value(x):return Q((x[0]+2*x[1])**2+(3 if m>2 and x[2]>0 else 0),8)
 def proj(x):return sum(value(rot(x,t)) for t in range(m))/m
 for x in paths:
  w=pref(x);P=proj(x)
  for t in range(m):
   lhs=pref(rot(x,t));rhs=[w[(t+j)%m]+((t+j)//m)*w[-1]-w[t] for j in range(m+1)]
   check('exact rerooting with nonzero additive seam',lhs==rhs)
   check('averaging fixes full orbit average',proj(rot(x,t))==P)
  if m%2==0:
   a=Q(sum(x[:m//2]))-Q(sum(x),2);z=rot(x,m//2);b=Q(sum(z[:m//2]))-Q(sum(z),2)
   check('half-rotation kills antisymmetric bridge test',b==-a)
 for n in range(1,m+1):
  A=set(range(n))
  for t in range(m):
   J=len(A & {(t+i)%m for i in A});check('cyclic overlap including double overlap',J==max(n-t,0)+max(n+t-m,0))
   for j in range(1,n+1):
    if m>6 or j>2:continue
    def f(x,s):return sum(prod(x[(s+i)%m] for i in S) for S in combinations(range(n),j))
    cc=Q(sum(f(x,0)*f(x,t) for x in paths),len(paths)*comb(n,j))
    check('Rademacher chaos normalized exact overlap',cc==Q(comb(J,j),comb(n,j)))
for m in range(2,32):
 for n in range(1,m+1):
  s=Q(n,m);a=max(Q(0),(2*s-1)/s)
  for j in range(1,7):
   v=sum((Q(max(n-t,0)+max(n+t-m,0),n))**j for t in range(m))/m
   limit=2*s*(1-a**(j+1))/(j+1)+max(2*s-1,0)*a**j
   check('continuum integral vs discrete cyclic Riemann sum',abs(v-limit)<=Q(2,m))
   if n==m:check('endpoint not bridge all degrees survive',v==1==limit)
z=sp.Symbol('z')
for m in range(2,12):
 poly=sp.Poly(sp.cyclotomic_poly(m,z),z)
 for w in range(-2*m,2*m+1):
  SUM=sp.Poly(sum(z**((w*t)%m) for t in range(m)),z).rem(poly)
  check('zero-charge exact projector on cyclic Fourier monomials',SUM==sp.Poly(m if w%m==0 else 0,z))
if '--negative-control' in sys.argv: check('contradict false bridge conditioning',False)
print(json.dumps(dict(C),sort_keys=True))
