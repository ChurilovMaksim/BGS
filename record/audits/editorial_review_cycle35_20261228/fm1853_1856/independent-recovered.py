#!/usr/bin/env python3
"""Recovered independent finite checks after executor loss; not original script."""
from fractions import Fraction as F
from collections import Counter
from itertools import product, permutations
from random import Random
import json
rng=Random(20261228);C=Counter()
def ck(k,x):
 if not x:raise RuntimeError(k)
 C[k]+=1
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def eye(n):return [[F(i==j) for j in range(n)]for i in range(n)]
def T(A):return list(map(list,zip(*A)))
def mul(A,B):return [[dot(a,b) for b in T(B)]for a in A]
def sub(A,B):return [[a-b for a,b in zip(x,y)]for x,y in zip(A,B)]
def add(A,B):return [[a+b for a,b in zip(x,y)]for x,y in zip(A,B)]
def scale(A,t):return [[t*a for a in x]for x in A]
def norm(A):return sum(a*a for row in A for a in row)
def power(A,p):
 v=eye(len(A))
 for _ in range(p):v=mul(v,A)
 return v
def ortho(n):
 x=[F(rng.randrange(1,9)) for _ in range(n)];d=dot(x,x);return [[F(i==j)-2*x[i]*x[j]/d for j in range(n)]for i in range(n)]
for n in range(3,8):
 for _ in range(20):
  W=ortho(n);ck('orthogonal',mul(T(W),W)==eye(n))
  for j in range(n):
   P=[[F(i==j==k)for i in range(n)]for k in range(n)]
   ck('row deficit',norm(sub(mul(W,P),mul(P,W)))==2*(1-W[j][j]**2))
  for _ in range(8):
   c=[F(rng.randrange(-4,5)) for _ in range(n)]
   d=max(1-W[i][i]**2 for i in range(n) if c[i]) if any(c) else 0
   A=[[c[i]*int(i==j)for j in range(n)]for i in range(n)]
   left=norm(sub(mul(W,A),mul(A,W)))
   ck('diagonal commutator',left==sum(W[i][j]**2*(c[i]-c[j])**2 for i,j in product(range(n),repeat=2)))
   ck('whole diagonal bound',left<=4*d*sum(x*x for x in c))
  vals=[F(rng.randrange(0,20),20)for _ in range(n)];A=mul(mul(W,[[vals[i]*int(i==j)for j in range(n)]for i in range(n)]),T(W));V=ortho(n)
  E=sub(V,eye(n));H=mul(T(E),E)
  ck('mixed cell positive bound',norm(mul(E,A))<=sum(mul(A,H)[i][i]for i in range(n)))
for k in range(2,7):
 n=2*k; diag=[[int(j==2*i)-int(j==2*i+1)for j in range(n)]for i in range(k)]
 for p in permutations(range(k)):
  rem=set(range(k));v=1
  while rem:
   j=min(rem);cy=[]
   while j not in cy:cy.append(j);rem.remove(j);j=p[j]
   v*=sum(__import__('math').prod(diag[x][z]for x in cy)for z in range(n))
  ck('disjoint color Haar trace',v==0)
for _ in range(10):
 U,V=ortho(2),ortho(2)
 S=[[F(3,5),0],[0,F(5,13)]];K=[[F(4,5),0],[0,F(12,13)]]
 B=mul(mul(U,S),T(V));F1=mul(mul(V,K),T(V));F2=mul(mul(U,K),T(U))
 ck('nonnormal defect',mul(B,F1)==mul(F2,B))
 for p in range(1,5):
  W=[[F(0)]*(2*p+2)for _ in range(2*p+2)]
  def put(r,c,A):
   for i,j in product(range(2),repeat=2):W[2*r+i][2*c+j]=A[i][j]
  put(0,0,B);put(0,p,F2);put(1,0,F1);put(1,p,scale(T(B),-1))
  for j in range(1,p):put(j+1,j,eye(2))
  ck('delay unitary',mul(T(W),W)==eye(2*p+2))
  Z=[x[:2]for x in eye(2*p+2)];H=[mul(power(W,j),Z)for j in range(p+1)]
  for i,j in product(range(p+1),repeat=2):
   ck('unequal time Gram',mul(T(H[i]),H[j])==(power(B,j-i) if j>=i else T(power(B,i-j))))
  C0=[sub(H[j],mul(H[j-1],B))for j in range(1,p+1)]
  for i,j in product(range(p),repeat=2):ck('outgoing Gram',mul(T(C0[i]),C0[j])==(mul(F1,F1) if i==j else [[F(0)]*2 for _ in range(2)]))
  ell=2*p+3
  for s in range(p+1):
   A=[[F(0)]*2 for _ in range(2)]
   for j in range(ell-s):A=add(A,mul(mul(T(power(B,j)),mul(F1,F1)),power(B,j+s)))
   ck('unfiltered nonnormal defect telescope',A==sub(power(B,s),mul(T(power(B,ell-s)),power(B,ell))))
for ell in range(40,181):
 a,b=ell//4,3*ell//4
 for r in [1-F(20,ell),1-F(10,ell),F(3,4)]:
  w=lambda s:F(1) if abs(s)<=a else F(0) if abs(s)>=b else F(b-abs(s),b-a)
  K=lambda s:w(s)*r**abs(s)
  ck('Poisson constant',(1+r*r)*K(0)-r*(K(1)+K(-1))==1-r*r)
  for s in range(1,ell):
   actual=(1+r*r)*K(s)-r*(K(s-1)+K(s+1))
   ex=r**(a+2)/F(b-a) if s==a else -(1-r*r)*r**s/F(b-a) if a<s<b else -r**b/F(b-a) if s==b else 0
   ck('three-term taper coefficient',actual==ex)
for m in range(128,5000,17):
 for ratio in [F(11,10),F(6,5),F(7,5),F(149,100)]:
  s=2*int(ratio*m/32);ck('radial even clock',1<=s<=m//8 and 16*s%2==0)
print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':dict(sorted(C.items())),'historical_script_recovered':False,'native_asymptotic_simulated':False},sort_keys=True))
