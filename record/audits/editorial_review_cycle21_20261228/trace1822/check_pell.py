#!/usr/bin/env python3
"""Independent exact Pell-cycle and finite Schmidt-interface controls for TRACE1822."""
from fractions import Fraction as F
from random import Random
from itertools import product, permutations
def req(ok,msg):
 if not ok:raise ArithmeticError(msg)
L=((3,-4),(-2,3));Li=((3,4),(2,3));I=((1,0),(0,1))
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def mm(A,B):return tuple(mv(tuple(zip(*B)),row) for row in A)
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def inv(A):
 a,b=A[0];c,d=A[1];q=det(A);req(q!=0,'inverse')
 return ((F(d,q),F(-b,q)),(F(-c,q),F(a,q)))
def subtract(A,B):return tuple(tuple(a-b for a,b in zip(r,s)) for r,s in zip(A,B))
def center(x):
 return tuple(F(a)-((F(a)+F(1,2))//1) for a in x)
def form(v):return v[0]**2-2*v[1]**2
def sup(v):return max(map(abs,v))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def integral(x):return all(F(a).denominator==1 for a in x)
rng=Random(1822)
P=[I];M=[None]
for p in range(1,101):
 P.append(mm(L,P[-1]));M.append(subtract(P[-1],I))
req(mm(L,Li)==I,'unimodularity')
main=0;sample={}
for p in range(1,101):
 a,b=P[p][0][0],-P[p][1][0]
 req(a*a-2*b*b==1,'Pell unit norm')
 req(det(M[p])==2-2*a<0,'period determinant exact')
 A=inv(M[p]);sample[p]=[]
 for j in range(12):
  v=center(mv(A,(rng.randrange(-10**5,10**5),rng.randrange(-10**5,10**5))))
  sample[p].append(v)
  req(center(mv(P[p],v))==v,'periodic point')
  # check arbitrary lifts, not only centered.
  for dx,dy in [(0,0),(1,-2),(-3,1)]:
   x=(v[0]+dx,v[1]+dy)
   req(form(mv(M[p],x))==det(M[p])*form(x),'det multiplier any lift')
   main+=1
  if v!=(0,0):
   orbit=[center(mv(P[j],v)) for j in range(p)]
   req(max(map(sup,orbit))>F(1,20),'informative visit')
   req(center(mv(L,orbit[-1]))==v,'closure')
   for k in [0,p//2,p-1]:
    req(center(mv(Li,orbit[k]))==orbit[(k-1)%p],'predecessor assigned')
    x=center(sub(v,orbit[k]))
    if x==(0,0):continue
    n=mv(M[p],x)
    req(integral(n) and n!=(0,0) and abs(form(n))>=1,'same-cycle nonzero integer norm')
    req(3*abs(det(M[p]))*sup(x)**2>=1,'same-cycle separation')
    main+=1
cross=0
for p in range(1,51):
 for q in range(1,51):
  K=p+q
  R=mm(M[p],M[q]);req(det(R)==det(M[p])*det(M[q]),'product determinant')
  for v,w in zip(sample[p][:3],sample[q][6:9]):
   x=center(sub(center(mv(Li,v)),w))
   if x==(0,0):continue
   n=mv(R,x)
   req(integral(n) and n!=(0,0),'different cycles product')
   req(abs(form(n))>=1 and form(n)==det(R)*form(x),'product norm')
   req(3*abs(det(R))*sup(x)**2>=1 and K==p+q,'assigned-cycle separation')
   cross+=1
print('PASS exact same-cycle arbitrary-lift/integer norm checks',main,'cross-cycle checks',cross)
# Sharp exponential size in the abstract assigned-character space: even period
# 2r, choose v=(L^r-L^-r)^-1 e1, so L^(2r)v-v=L^r e1 in Z².
# Then v and its successor are distinct slots of a period-2r list (duplicate
# exact points allowed); zero can also be a separate one-slot cycle.
tight=0
for r in range(1,51):
 A=subtract(P[r],inv(P[r]));v=mv(inv(A),(1,0))
 req(v!=(0,0) and center(v)==v,'nonzero centered witness')
 req(mv(M[2*r],v)==mv(P[r],(1,0)),'exact even-period witness')
 w=center(mv(L,v))
 req(w!=v,'successor slot distinct')
 a,b=P[r][0][0],-P[r][1][0]
 req(v==(F(0),F(-1,4*b)),'explicit centered witness')
 # λ^r = a + sqrt(2)b <= 4b, since a<=2b and sqrt(2)<2.
 req(a<=2*b,'Pell unit size')
 req(sup(center(sub(w,v)))<=F(2,b),'same-cycle witness upper bound')
 req(sup(v)==F(1,4*b),'zero-v witness upper bound')
 # Thus distance <=8 λ^-r with K=2r, or <= λ^-r with K=2r+1.
 tight+=1
print('PASS abstract tight-size assigned-cycle witnesses',tight,'(not native operator realization)')
# Exact Schmidt spectral cutoff with rational squared norm from integer s.
sg=0;fr=0
for rank in range(1,101):
 for rep in range(40):
  s=sorted([rng.randrange(1,51) for _ in range(rank)],reverse=True)
  t=s[0];W=sum(a*a for a in s);K=(4*W+t*t-1)//(t*t)
  # All normalized eigenvalues >= t/(2 sqrt(W)) are no more than K.
  hi=[F(a) for a in s if 2*a>=t]
  req(len(hi)<=K,'cutoff rank')
  endpoints=sorted(set(hi+[F(t,2),F(t)]))
  g=max([b-a for a,b in zip(endpoints,endpoints[1:])],default=F(0))
  req(g>0 and g*g*4*(K**3)>=W,'spectral gap at least (2 K^1.5)^-1')
  sg+=1
  g2=max(a-b for a,b in zip(s,s[1:]+[0]))
  req(g2*g2*rank**3>=W,'exact rank gap at least r^-1.5')
  fr+=1
print('PASS exact effective-cutoff gaps',sg,'exact-rank threshold gaps',fr)
