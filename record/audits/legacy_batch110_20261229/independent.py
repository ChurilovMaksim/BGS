#!/usr/bin/env python3
"""Exact constituent controls; no native asymptotic simulation or proof promotion."""
from fractions import Fraction as Q
from itertools import product,combinations
from math import comb,gcd
from collections import Counter
import json,random
R=random.Random(18811882);C=Counter()
def ck(ok,k):
 if not ok:raise ArithmeticError(k)
 C[k]+=1
def z(a,b=0):return (Q(a),Q(b))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def sc(x,a):return (a*x[0],a*x[1])
def norm(x):return x[0]**2+x[1]**2
def sm(xs):
 a=z(0)
 for x in xs:a=add(a,x)
 return a
root=[z(1),z(0,1),z(-1),z(0,-1)]
def ft(v):return [sc(sm(mul(x,root[(-k*j)%4]) for j,x in enumerate(v)),Q(1,4)) for k in range(4)]
for _ in range(1000):
 v=[z(R.randint(-8,8),R.randint(-8,8)) for _ in range(4)]
 f=ft(v)
 ck(sum(map(norm,f))==sum(map(norm,v))/4,'normalized full Plancherel')
 # Disjoint eligible labels use their common projected vector (not sum-of-cover).
 parts=[[],[]]
 for k in range(1,4):parts[R.randrange(2)].append(k)
 vv=[list(v),list(v)]
 for j in range(2):
  perturb=[z(R.randint(-3,3),R.randint(-3,3)) if k not in parts[j] else z(0) for k in range(4)]
  # Inverse transform reconstructs each independently, with equal selected coefficients.
  g=[add(x,y) for x,y in zip(f,perturb)]
  vv[j]=[sm(mul(x,root[(k*t)%4]) for k,x in enumerate(g)) for t in range(4)]
  h=ft(vv[j]);ck(all(h[k]==f[k] for k in parts[j]),'common projection coefficient equality')
  ck(sum(norm(h[k]) for k in parts[j])<=max(map(norm,vv[j])),'per-certificate L2')
 ck(sum(norm(f[k]) for k in range(1,4))<=sum(max(map(norm,w)) for w in vv),'disjoint grouped sum')
for m in range(2,11):
 for q in range(m//2+1):
  n=0
  for bits in product((0,1),repeat=m):
   j=sum(bits[i]!=bits[(i+1)%m] for i in range(m))//2
   if j<=q:n+=1
   ck(j<=m//2,'cyclic transition parity')
  ck(n==2*sum(comb(m,2*j) for j in range(q+1)),'exact calendar count')
for x in product(range(4),repeat=5):
 for T in (1,4,8,12):
  def f(v):return (sum((i+1)*v[i] for i in range(5))**2+3) if sum(v)>=T else 0
  total=0
  for mask in range(32):
   a=0;idx=[i for i in range(5) if mask>>i&1]
   for j in range(1<<len(idx)):
    v=[0]*5
    for ii,i in enumerate(idx):
     if j>>ii&1:v[i]=x[i]
    a+=(-1)**(len(idx)-j.bit_count())*f(v)
   if any(x[i]==0 for i in idx) or sum(x[i] for i in idx)<T:ck(a==0,'Boolean zero/length support')
   total+=a
  ck(total==f(x),'Boolean exact reconstruction')
for m in range(2,81):
 for g in range(1,m):
  if m%g:continue
  k=m//g
  for B in range(m+1):
   E=m-B;proj=(E+k-1)//k
   ck(g+E-proj-m<=-Q(k-1,k)*B,'folded rank same-orbit exponent')
# Directed elementary margins without floating arithmetic.
ck(Q(97,100)*Q(1763,1000)/2< Q(3,100)*Q(299,10),'full alphabet 97 percent entropy')
ck(Q(15,4)*Q(97,100)*Q(1763,1000)/2<Q(3225,1000),'full-character cutoff margin')
ck(Q(97,100)*Q(1763,1000)/2+Q(46,2000)< Q(3,100)*Q(299,10),'dispersed certificate margin')
ck(Q(3225,1000)-Q(21,100)*5>2,'pattern cutoff exponent')
# Measure-class mixture: positive equivalent conditional distributions need not be equal.
a=[Q(1,3),Q(2,3)];b=[Q(3,4),Q(1,4)];w=Q(2,5)
mix=[w*a[i]+(1-w)*b[i] for i in range(2)]
prod_mix=[[mix[i]*mix[j] for j in range(2)] for i in range(2)]
mix_prod=[[w*a[i]*a[j]+(1-w)*b[i]*b[j] for j in range(2)] for i in range(2)]
ck(all(x>0 for p in [prod_mix,mix_prod] for r in p for x in r) and prod_mix!=mix_prod,'real versus toral branch equivalence not equality')
for p in (3,5,7,11):
 for _ in range(50):
  a,b,c,d=[R.randrange(-p,p) for _ in range(4)]
  if (a*d-b*c)%p:
   cnt=Counter(((a*x+b*y)%p,(c*x+d*y)%p) for x,y in product(range(p),repeat=2))
   ck(len(cnt)==p*p and set(cnt.values())=={1},'finite surjective rank-two pullback')
  if a%p or b%p:
   cnt=Counter((a*x+b*y)%p for x,y in product(range(p),repeat=2))
   ck(len(cnt)==p and set(cnt.values())=={p},'finite rank-one pullback')
def mm(A,B):
 return tuple(tuple(sum(A[i][l]*B[l][j] for l in range(2)) for j in range(2)) for i in range(2))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
L=((3,-4),(-2,3));P={0:((1,0),(0,1))}
for k in range(1,25):P[k]=mm(P[k-1],L)
for i,j in combinations(range(25),2):
 D=tuple(tuple(P[i][r][c]-P[j][r][c] for c in range(2)) for r in range(2))
 ck(det(D)!=0,'noncommon clock nonsingularity')
for _ in range(1000):
 # diagonal covariance and any unit-vector rank-one contraction
 l=[Q(R.randrange(11),11) for i in range(2)]
 u=Q(R.randrange(1,10),10)
 variance=(u*l[0]+(1-u)*l[1])**2
 ck(variance<=max(l)*sum(l),'Gaussian uniform variance bound')
print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':dict(C),'negative_witness':'mixture-of-products differs from product-of-mixture while preserving support','scope':'finite exact normalized Fourier and measure-class arithmetic; not native spectral proof'},sort_keys=True))
