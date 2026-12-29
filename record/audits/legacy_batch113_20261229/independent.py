#!/usr/bin/env python3
"""Independent rational/algebra controls; no native asymptotic or Lean proof."""
from fractions import Fraction as Q
from itertools import product,combinations,permutations
from math import factorial,comb,prod
from collections import Counter,deque
import sys,random
flag=sys.argv[1] if len(sys.argv)>1 else ''
counts=Counter()
def ck(b,label):
    if not b: raise ArithmeticError(label)
    counts[label]+=1

def det(a):
    a=[list(map(Q,v)) for v in a]; d=Q(1)
    for i in range(len(a)):
        j=next((j for j in range(i,len(a)) if a[j][i]),None)
        if j is None:return Q(0)
        if j!=i:a[i],a[j]=a[j],a[i];d=-d
        s=a[i][i];d*=s
        for j in range(i+1,len(a)):
            f=a[j][i]/s
            for k in range(i+1,len(a)):a[j][k]-=f*a[i][k]
    return d
# A. Hilbert Gram (shifted Legendre), polynomial divided difference simplex identity.
for k in range(1,15):
    a=[[Q(1,i+j+1) for j in range(k)] for i in range(k)]
    h=prod(Q(1,(2*j+1)*comb(2*j,j)**2) for j in range(k))
    ck(det(a)==h,'Jacobi Gram')
    tr=sum(Q(j*j,4*j*j-1)+Q((j+1)**2,4*(j+1)**2-1) for j in range(k))/k
    ck(tr==Q(1,2)-Q(1,2*(4*k*k-1)),'Legendre variance trace')
for k in range(1,7):
  for nodes in combinations(range(-5,7),k+1):
    xs=list(map(Q,nodes))
    for d in range(k,k+4):
      dd=sum(xs[i]**d/prod(xs[i]-xs[j] for j in range(k+1) if j!=i) for i in range(k+1))
      # complete homogeneous polynomial equals integrated derivative over simplex via multinomial.
      def h(n,l):
        if not l:return int(n==0)
        return sum(l[0]**j*h(n-j,l[1:]) for j in range(n+1))
      ck(dd==h(d-k,xs)*(-1 if flag=='--bad-remainder' else 1),'simplex divided difference')
# exponential kernel rational base r=exp(-beta), determinant of covariance AR(1) at integer nodes.
for k in range(1,7):
  for xs in combinations(range(9),k):
    r=Q(2,3); z=xs[-1]+2
    G=[[r**abs(x-y) for y in xs] for x in xs]
    d=det(G); H=[[r**abs(x-y) for y in xs+(z,)] for x in xs+(z,)]
    ck(d>0 and det(H)/d==1-r**(2*(z-xs[-1])),'nonbandlimited Palm')
# Hamming bound using exact Bernoulli word mass; simplex beta integrals exact.
for n in range(2,61):
  for r in range(1,n//2+1):
    p=Q(r,n); B=sum(comb(n,j) for j in range(r+1)); least=p**r*(1-p)**(n-r)
    ck(B*least<=1,'normalized Hamming ball')
for r in range(1,31):
  for kp in (1,2,7,60,997):
    for M in (Q(1,17),Q(1,3),Q(1)):
      K=Q(2); beta=Q(1,r)-Q(2,r+1)+Q(1,r+2)
      exact=Q(2**r,factorial(r-1))*M**(r+2)*beta/(K**r*kp)
      wanted=Q(2**(r+1),factorial(r+2))*M**(r+2)/(K**r*kp)
      ck(exact==wanted*(2 if flag=='--bad-tent' else 1),'weighted simplex full tent')
      half=M**(r+2)/(4*K**r*factorial(r)*kp)
      ck(exact>=half,'weighted simplex half height')
# independent exact Gaussian rational complex via pairs
Z=(Q(0),Q(0)); I=(Q(0),Q(1)); E=(Q(1),Q(0)); roots=(E,I,(-Q(1),Q(0)),(Q(0),-Q(1)))
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def minus(a,b):return tuple(x-y for x,y in zip(a,b))
def times(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def co(a):return(a[0],-a[1])
def scl(a,c):return(a[0]*c,a[1]*c)
def mag(a):return a[0]**2+a[1]**2
def S(a):
    s=Z
    for x in a:s=plus(s,x)
    return s
G=list(product(range(4),repeat=2)); D=len(G); P=G[3:]
def χ(a,b):return roots[(a[0]*b[0]+a[1]*b[1])%4]
def shift(a,b):return tuple((x+y)%4 for x,y in zip(a,b))
def ft(b,k):return S(times(b[x],co(χ(x,k))) for x in G)
def cov(b,a):return S(times(b[shift(x,a)],co(b[x])) for x in G)
rng=random.Random(1835)
for t in range(30):
    b={x:(Q(rng.choice([-5,-2,1,3,9]),7),Q(rng.randrange(-5,6),11)) for x in G}
    z=(Q(t+1,13),Q(1,5)); u={x:scl(z,Q(1,D)) for x in G}; p=ft(b,(0,0)); b0={x:plus(b[x],u[x]) for x in G}; delta=mag(plus(p,z))-mag(p)
    for k in G:
      ck(ft(b0,k)==plus(ft(b,k),z if k==(0,0) else Z),'exact off-pin steering')
      ck(cov(b0,k)==plus(cov(b,k),(delta/D*(2 if flag=='--bad-pin' else 1),Q(0))),'constant correlation surgery')
    v={x:minus(scl(z,Q(1,len(P))) if x in P else Z,u[x]) for x in G}
    ck(S(v.values())==Z,'primitive balancing')
    ck(sum(mag(w) for w in v.values())==mag(z)*Q(D-len(P),D*len(P)),'primitive l2 cost')
    s=(Q(1,3),Q(t,17)); deriv=Z; B=Z
    for x in P:
      f=2*times(s,co(b[x]))[1]/(len(P)*mag(b[x])); deriv=plus(deriv,scl(times(I,b[x]),f)); B=plus(B,scl(times(b[x],b[x]),Q(1,len(P))/mag(b[x])))
    ck(deriv==minus(s,times(B,co(s))),'exact phase derivative')
    # Exact normalized Fourier factorization on masked phase pairs.
    phase={x:roots[(x[0]+t*x[1]+x[1]**2)%4] for x in G}
    mask={x:Q((x[0]*x[1]+t)%5,5) for x in G}; weight={x:Q(1+((x[0]+x[1])%3),D) for x in G}; a={x:scl(phase[x],weight[x]) for x in G}
    for h in (1,2,3):
      a={x:scl(roots[((x[0]+t*x[1]+x[1]**2)*h)%4],weight[x]) for x in G}
      lhs=S(scl(times(a[y],co(a[x])),mask[shift(y,tuple(-z for z in x))]) for x in G for y in G)
      rhs=S(scl(ft({x:(mask[x],Q(0)) for x in G},k),mag(ft(a,k if flag=='--bad-mask' else tuple(-j%4 for j in k)))/D) for k in G)
      ck(lhs==rhs,'relative phase mask Fourier identity')
# Actual L periodic roots as rational grid, no physical kick. Centered recurrence and bridge.
L=((3,-4),(-2,3))
def mv(x):return tuple(sum(a*b for a,b in zip(row,x)) for row in L)
def mm(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mod(x,D):return tuple(a%D for a in x)
def center(x,D):return tuple((a+D//2)%D-D//2 for a in x)
M=((1,0),(0,1))
for m in range(1,8):
 M=mm(L,M); A=((M[0][0]-1,M[0][1]),(M[1][0],M[1][1]-1)); d=A[0][0]*A[1][1]-A[0][1]*A[1][0]; D=abs(d)
 if m>6:break
 # enumerate root group via adjugate generators
 s=1 if d>0 else -1; gens=(mod((s*A[1][1],-s*A[1][0]),D),mod((-s*A[0][1],s*A[0][0]),D)); pts={(0,0)}; pending=deque(pts)
 while pending:
    p=pending.popleft()
    for g in gens:
      q=mod(tuple(a+b for a,b in zip(p,g)),D)
      if q not in pts:pts.add(q);pending.append(q)
 ck(len(pts)==D,'native root group cardinality')
 for x in sorted(pts):
    p=x; carry=[]
    for j in range(m):
      q=mod(mv(p),D); u=center(p,D); v=center(q,D); z=mv(u); digit=tuple((a-b)//D for a,b in zip(z,v)); ck(tuple(a-b for a,b in zip(z,v))==tuple(D*a for a in digit),'centered carry integrality');carry.append(digit);p=q
    ck(p==x,'native root period')
    if all(a==(0,0) for a in carry):ck(x==(0,0),'full zero-run only identity')
    if x==(0,0):ck(all(a==(0,0) for a in carry) != (flag=='--bad-zero'),'identity all-zero control')
print(dict(sorted(counts.items())), 'total',sum(counts.values()))
