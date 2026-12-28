#!/usr/bin/env python3
"""Finite constituent checks: rank-free quotient sums, exact cyclotomic
orthogonality, native visible-isolate localization and fused quotient kernels.
No native W6 phase asymptotics simulated here."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product,combinations
from collections import Counter
from functools import lru_cache
from math import gcd,lcm,prod
import random

# Integer cyclotomic polynomial arithmetic; coefficients in increasing order.
def trim(p):
    p=list(p)
    while len(p)>1 and not p[-1]:p.pop()
    return p
def divide(p,d):
    p=trim(p);d=trim(d);assert d[-1]==1
    q=[0]*max(1,len(p)-len(d)+1)
    while len(p)>=len(d) and any(p):
        i=len(p)-len(d);a=p[-1];q[i]=a
        for j,c in enumerate(d):p[i+j]-=a*c
        p=trim(p)
    return trim(q),trim(p)
@lru_cache(None)
def phi(n):
    p=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:
            p,r=divide(p,phi(d));assert r==[0]
    return tuple(p)
def polyprod_mod(a,b,n):
    c=[0]*n
    for i,x in enumerate(a):
      if x:
        for j,y in enumerate(b):
          if y:c[(i+j)%n]+=x*y
    return c

def plus(x,y,n):return tuple((a+b)%n for a,b in zip(x,y))
def scale(c,x,n):return tuple(c*a%n for a in x)
def dot(x,y,n):return sum(a*b for a,b in zip(x,y))%n

def quotient_scores():
    tested=rankdef=hidden=0
    fixtures=[(4,[(1,0),(2,0),(1,0)],[4,2,2],[0]),
              (6,[(2,0),(1,0),(3,0),(1,0)],[2,3,2,3],[1]),
              (8,[(2,2),(4,4),(1,1)],[2,4,8],[0]),
              (9,[(3,0),(1,0),(2,0)],[3,3,9],[0]),
              (12,[(1,2),(2,4),(3,6),(1,2)],[2,3,4,2],[0,2]),
              (8,[(1,0),(0,1),(2,3)],[2,2,4],[0]),
              (6,[(2,0),(2,0),(1,0)],[3,2,3],[])]
    rng=random.Random(437)
    for n,C,ds,F in fixtures:
        s=len(C);G=list(product(range(n),repeat=2));zero=(0,0)
        K={zero}
        for j in F:K={plus(y,scale((n//ds[j])*x,C[j],n),n) for y in K for x in range(ds[j])}
        dual=[g for g in G if all(dot(g,k,n)==0 for k in K)]
        assert len(dual)*len(K)==n*n
        # exact subgroup orthogonality for all possible offsets as cyclotomic residues
        for z in G:
            p=[0]*n
            for g in dual:p[dot(g,z,n)]+=1
            p[0]-=len(dual)*int(z in K)
            assert divide(p,phi(n))[1]==[0]
        for _ in range(3):
            arrays=[[rng.randint(-3,4) for x in range(d)] for d in ds]
            # Exact direct, signed integer weights grouped by offsets.
            scores=Counter()
            for xs in product(*(range(d) for d in ds)):
                z=tuple(sum(C[j][i]*(n//ds[j])*xs[j] for j in range(s))%n for i in range(2))
                scores[z]+=prod(arrays[j][xs[j]] for j in range(s))
            # Polynomial in a formal primitive n-th root; all calculations exact.
            products={}
            for g in dual:
                p=[1]+[0]*(n-1)
                for j in range(s):
                    h=[0]*n
                    for x,w in enumerate(arrays[j]):h[(-dot(g,C[j],n)*(n//ds[j])*x)%n]+=w
                    if j in F:assert h[0]==sum(arrays[j]) and not any(h[1:])
                    p=polyprod_mod(p,h,n)
                products[g]=p
            for eta in [zero,(1,0),(0,1),(n//2,n//2),tuple(rng.randrange(n) for _ in range(2))]:
                direct=sum(scores[plus(eta,k,n)] for k in K)
                p=[0]*n
                for g in dual:
                    phase=dot(g,eta,n)
                    for i,x in enumerate(products[g]):p[(i+phase)%n]+=x
                p[0]-=len(dual)*direct
                assert divide(p,phi(n))[1]==[0]
                tested+=1;hidden+=bool(F)
                rankdef+=all(a[0]*b[1]==a[1]*b[0] for a,b in combinations(C,2))
    return tested,rankdef,hidden

# Actual bare cat groups on an exact common rational grid.
I=((1,0),(0,1));L=((3,-4),(-2,3));Linv=((3,4),(2,3))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
@lru_cache(None)
def powL(m):
    z=I
    for _ in range(abs(m)):z=mm(z,L if m>=0 else Linv)
    return z
def minusI(A):return tuple(tuple(A[i][j]-(i==j) for j in range(2)) for i in range(2))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def mv(A,x,q):return tuple(sum(A[i][j]*x[j] for j in range(2))%q for i in range(2))
@lru_cache(None)
def roots(m,q):
    A=minusI(powL(m));D=det(A);d=abs(D);assert q%d==0
    adj=((A[1][1],-A[0][1]),(-A[1][0],A[0][0]));t=q//D
    gens=[(t*adj[0][i]%q,t*adj[1][i]%q) for i in range(2)]
    Z={(0,0)};todo=[(0,0)]
    while todo:
        x=todo.pop()
        for g in gens:
            y=plus(x,g,q)
            if y not in Z:Z.add(y);todo.append(y)
    assert len(Z)==d
    return frozenset(Z)
def prim(m,q):
    Z=set(roots(m,q))
    for d in range(1,m):
        if m%d==0:Z-=roots(d,q)
    return Z
def image(c,t,x,q):return scale(c,mv(powL(t),x,q),q)
def annihilator(ms):
    D=I
    for m in ms:D=mm(D,minusI(powL(m)))
    return D

def native_isolate():
    checked=accessible=0;rng=random.Random(188)
    for ms in [(2,3,5),(2,3,4),(3,4,5),(2,3,3),(3,5,5)]:
      q=lcm(*(abs(det(minusI(powL(m)))) for m in ms));R=[tuple(sorted(prim(m,q))) for m in ms]
      for T in (1,2):
        if min(ms)<=T:continue
        iso=[j for j,m in enumerate(ms) if all(gcd(m,v)<=T for i,v in enumerate(ms) if i!=j)]
        for j in iso:
          for F in [(),tuple(i for i in iso if i!=j)]:
            assert all(i!=j and ms[i]!=ms[j] for i in F)
            assert all(ms[i]!=ms[l] for i in iso for l in range(len(ms)) if l!=i)
            for cs,ts in [((1,-2,3),(3,-1,4)),((2,2,-1),(-4,1,0))]:
              P=annihilator([m for i,m in enumerate(ms) if i!=j]);Q=annihilator([gcd(ms[j],m) for i,m in enumerate(ms) if i!=j]);D=abs(det(Q))*cs[j]**2
              for _ in range(50):
                xs=[rng.choice(a) for a in R];eta=(0,0)
                for i,x in enumerate(xs):eta=plus(eta,image(cs[i],ts[i],x,q),q)
                k=(0,0)
                for f in F:k=plus(k,image(cs[f],ts[f],rng.choice(R[f]),q),q)
                eta=plus(eta,k,q)
                # Multiplication kills all other original roots and quotient slack.
                assert mv(P,eta,q)==mv(P,image(cs[j],ts[j],xs[j],q),q)
                y=xs[j];target=mv(Q,image(cs[j],ts[j],y,q),q)
                # Same P-fibre implies same Q-fibre by integer polynomial gcd identity.
                for z in R[j][:min(35,len(R[j]))]:
                    if mv(P,image(cs[j],ts[j],z,q),q)==mv(P,eta,q):
                        assert mv(Q,image(cs[j],ts[j],z,q),q)==target
                        assert scale(D,plus(z,scale(-1,y,q),q),q)==(0,0)
                        checked+=1
                checked+=1
                if F:
                    h=F[0];vals={image(cs[h],ts[h],x,q) for x in R[h]};assert len(vals)*cs[h]**2>=len(R[h]);accessible+=len(vals)
    return checked,accessible

def quotient_pair_kernel():
    count=intersect=zero=0
    for m,h in [(2,3),(3,2),(4,3),(3,4),(2,5),(5,2)]:
      q=lcm(abs(det(minusI(powL(m)))),abs(det(minusI(powL(h)))))
      G=roots(m,q);R=roots(h,q);P=annihilator([gcd(m,h)])
      for c,t in [(1,0),(2,1),(-3,-2)]:
        K={image(c,t,x,q) for x in R}
        for a,b,d in [(1,-1,0),(1,1,0),(1,-1,1),(2,3,-1),(-2,2,2),(3,0,0)]:
          vals=[plus(scale(a,x,q),image(b,d,x,q),q) for x in G];A=set(vals);ker=vals.count((0,0));H=A&K;pre=sum(v in K for v in vals)
          assert pre==ker*len(H)
          bound=c*c*abs(det(P));assert len(H)<=bound
          assert all(mv(P,scale(c,x,q),q)==(0,0) for x in R if image(c,t,x,q) in H)
          count+=1;intersect+=len(H)>1;zero+=len(A)==1
    return count,intersect,zero

if __name__=='__main__':
    print('Exact cyclotomic quotient scores / rank deficient / hidden:',quotient_scores())
    print('Native visible isolate localization / primitive accessible offset samples:',native_isolate())
    print('Actual toral quotient fused kernel / nontrivial intersection / zero columns:',quotient_pair_kernel())
    print('PASS; finite constituents only, no W6 asymptotic simulation.')
