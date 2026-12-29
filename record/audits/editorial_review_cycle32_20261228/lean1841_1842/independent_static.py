#!/usr/bin/env python3
"""Exact rational static graph/resolvent, Gram, and incidence controls."""
from fractions import Fraction as Q
from itertools import product, permutations
def req(b,msg):
    if not b: raise RuntimeError(msg)
def eyes(n):return [[Q(i==j) for j in range(n)] for i in range(n)]
def zero(n,m):return [[Q(0) for _ in range(m)] for _ in range(n)]
def tr(a):return list(map(list,zip(*a)))
def add(a,b):return [[x+y for x,y in zip(u,v)] for u,v in zip(a,b)]
def scale(a,s):return [[s*x for x in r] for r in a]
def sub(a,b):return add(a,scale(b,-1))
def mm(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def hs(a):return sum(x*x for r in a for x in r)
def inv(a):
    n=len(a);M=[list(row)+idrow for row,idrow in zip(a,eyes(n))]
    for j in range(n):
        k=next((k for k in range(j,n) if M[k][j]),None)
        if k is None:return None
        M[j],M[k]=M[k],M[j];q=M[j][j];M[j]=[x/q for x in M[j]]
        for k in range(n):
            if k!=j:
                q=M[k][j];M[k]=[x-q*y for x,y in zip(M[k],M[j])]
    return [r[n:] for r in M]
def rank(a):
    M=[list(r) for r in a];n=len(M);m=len(M[0]);j0=0
    for j in range(m):
        k=next((k for k in range(j0,n) if M[k][j]),None)
        if k is None:continue
        M[j0],M[k]=M[k],M[j0];p=M[j0][j]
        for k in range(j0+1,n):
            q=M[k][j]/p
            M[k]=[x-q*y for x,y in zip(M[k],M[j0])]
        j0+=1
        if j0==n:break
    return j0
def rot(n,i,j,c,s):
    A=eyes(n);A[i][i]=c;A[j][j]=c;A[i][j]=-s;A[j][i]=s
    return A
def paste(X):
    d=len(X);m=len(X[0]);return X+eyes(m)
graphs=radials=coercive=0
for n in range(2,6):
 for c,s in [(Q(3,5),Q(4,5)),(Q(5,13),Q(12,13)),(Q(0),Q(1)),(Q(-3,5),Q(4,5))]:
  for orientation in (1,-1):
   V=eyes(n)
   for j in range(n-1):V=mm(V,rot(n,j,j+1,c,orientation*s))
   for j in range(n-2):V=mm(V,rot(n,j,j+2,Q(5,13),Q(12,13)))
   req(mm(tr(V),V)==eyes(n),'exact ambient orthogonality')
   for d in range(1,n):
    m=n-d
    A=[r[:d] for r in V[:d]];B=[r[d:] for r in V[:d]]
    C=[r[:d] for r in V[d:]];D=[r[d:] for r in V[d:]]
    L=inv(sub(eyes(d),A))
    if L is None:continue
    X=mm(L,B);W=add(D,mm(C,X));Z=paste(X)
    J=zero(d,m)+eyes(m)
    i=eyes(d)+zero(m,d)
    req(mm(tr(W),W)==eyes(m),'static exterior orthogonal')
    req(mm(V,Z)==add(mm(i,X),mm(J,W)),'static graph')
    graphs+=2
    for r in (Q(1,2),Q(3,4),Q(9,10),Q(99,100)):
      h=1-r
      BR=inv(sub(eyes(n),scale(V,r)));WR=inv(sub(eyes(m),scale(W,r)))
      HV=scale(BR,h);HW=scale(WR,h)
      L=sub(mm(HV,J),mm(J,HW));RHS=mm(mm(sub(eyes(n),HV),i),mm(X,HW))
      req(L==RHS,'radial graph')
      diff=sub(HV,mm(mm(J,HW),tr(J)))
      req(rank(diff)<=2*d,'rank')
      req(hs(diff)==hs(mm(diff,i))+hs(mm(diff,J)),'HS split')
      radials+=3
      if d==1:
        rho=abs(A[0][0]);delta=(1-rho)/3
        k=sub(eyes(d),mm(mm(tr(i),HV),i))
        req(k[0][0]>=delta,'actual compressed accretive')
        pin=hs(mm(tr(i),HV))
        if delta:
          req(hs(diff)<=(1+(2/delta)**2)*pin,'actual full HS comparison')
        coercive+=2
# Complex scalar radial identity, exact rational unit-circle parameters.
scalar=0
for a in (Q(0),Q(1,3),Q(1,2),Q(1),Q(2),Q(3)):
    c=(1-a*a)/(1+a*a);s=2*a/(1+a*a)
    req(c*c+s*s==1,'unit circle')
    for r in (Q(1,2),Q(3,4),Q(99,100)):
        denom=(1-r*c)**2+(r*s)**2
        real=r*((1-c)*(1-r*c)+r*s*s)/denom
        exact=r*(1+r)*(2-2*c)/(2*denom)
        req(real==exact,'radial scalar identity')
        req(real>=r*(2-2*c)/(2*(1+r)),'radial scalar lower')
        scalar+=2
gram=0
for n in range(2,6):
 for m in range(1,n):
  for q in range(1,5):
   S=[[Q(i==j)+Q((i+1)*(j+1),q*11) for j in range(m)] for i in range(n)]
   G=mm(tr(S),S);B=inv(G)
   req(B is not None,'gram inverse')
   P=mm(mm(S,B),tr(S))
   req(mm(P,P)==P and tr(P)==P,'gram projection')
   req(mm(P,S)==S,'gram fixed range')
   req(mm(tr(S),sub(eyes(n),P))==zero(m,n),'orthogonal residual')
   gram+=3
# Exact stationary matching and overlap row/column caps for cyclic blends.
def mul(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def conj(z):return (z[0],-z[1])
matching=0
for n in range(2,8):
  lam=[((1-Q(j)**2)/(1+Q(j)**2),2*Q(j)/(1+Q(j)**2)) for j in range(n)]
  matches={}
  for a,b in product(range(n),repeat=2):matches.setdefault(mul(lam[a],conj(lam[b])),[]).append((a,b))
  for pairs in matches.values():
    req(len({a for a,b in pairs})==len({b for a,b in pairs})==len(pairs),'partial injection')
    for t in (Q(0),Q(1,4),Q(1,2),Q(1)):
      H=[[t*(i==j)+(1-t)*(i==(j+1)%n) for j in range(n)] for i in range(n)]
      eps=max(x for row in H for x in row)
      req(all(sum(H[i][a]*H[i][b] for a,b in pairs)<=eps for i in range(n)),'row cap')
      req(all(sum(H[i][a]*H[i][b] for i in range(n))<=eps for a,b in pairs),'column cap')
      matching+=2
req(rank([[Q(1),Q(1)],[Q(2),Q(2)]])==1,'rank deficient')
req(inv([[Q(1),Q(1)],[Q(1),Q(1)]]) is None,'singular inverse')
req(len({0,0})<2,'duplicate target invalid')
print(f'PASS {graphs} graph/isometry, {radials} radial/rank/HS, {coercive} compressed estimates, {scalar} scalar complex, {gram} Gram projector and {matching} incidence exact rational controls; 3 negative controls')
