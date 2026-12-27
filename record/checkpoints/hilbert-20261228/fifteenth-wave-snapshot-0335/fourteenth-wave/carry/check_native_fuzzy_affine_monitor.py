#!/usr/bin/env python3
"""Exact rational hard-to-soft loss, chronological polynomial and invariant checks.
Finite fixtures; not a numerical replacement of the actual native gap."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from itertools import product, permutations
import random


def eye(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def mm(A,B): return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def tr(A): return sum(A[i][i] for i in range(len(A)))
def rot(n,a,b):
    A=eye(n);A[a][a]=A[b][b]=F(3,5);A[a][b]=F(-4,5);A[b][a]=F(4,5);return A

def mask(A,S): return [row if i in S else [F(0)]*len(row) for i,row in enumerate(A)]
def mv(A,x): return [sum(a*b for a,b in zip(row,x)) for row in A]
def norm(x): return sum(a*a+b*b for a,b in x)
def add(x,y): return [(a+c,b+d) for (a,b),(c,d) in zip(x,y)]
def sub(x,y): return [(a-c,b-d) for (a,b),(c,d) in zip(x,y)]
def vm(A,x): return list(zip(mv(A,[a for a,b in x]),mv(A,[b for a,b in x])))
def proj(x,S): return [a if i in S else (F(0),F(0)) for i,a in enumerate(x)]
def scale(z,x):
    r,s=z
    return [(r*a-s*b,s*a+r*b) for a,b in x]

def soft_losses():
    n=3;V=mm(rot(n,0,1),rot(n,1,2));rng=random.Random(1939);num=0
    for _ in range(120):
        P=[{rng.randrange(n)}]+[{j for j in range(n) if rng.getrandbits(1)} for i in range(2)]
        E=[{j for j in range(n) if rng.getrandbits(1)} for i in range(3)]
        H=eye(n)
        for p in P:H=mask(mm(V,H),p)
        hard_sq=sum(v*v for row in H for v in row) # rank <=1, exact operator norm squared
        g=(1-hard_sq)/2;assert 0<=g<=1
        for zz,r in [((F(0),F(0)),F(0)),((F(3,10),F(2,5)),F(1,2)),((F(3,5),F(4,5)),F(1)),((F(-1,2),F(0)),F(1,2))]:
            x=[(F(rng.randrange(-3,4)),F(rng.randrange(-3,4))) for j in range(n)]
            u=x;y=x;ells=[];bs=[]
            for p,e in zip(P,E):
                vu=vm(V,u);vy=vm(V,y);B=p&e
                l=norm(sub(vu,proj(vu,B)));b=norm(sub(vy,proj(vy,p)))
                ells.append(l);bs.append(b)
                un=add(proj(vu,B),scale(zz,proj(vu,e-p)))
                assert norm(u)-norm(un)>=(1-r*r)*l
                assert norm(sub(un,proj(vu,p)))<=l
                u=un;y=proj(vy,p)
            assert norm(x)-norm(y)==sum(bs)
            assert sum(bs)<=6*sum(ells)
            assert norm(x)-norm(u)>=(1-r*r)*g*norm(x)/6
            num+=1
    print(f"Exact complex triple losses: {num} rational vector/commuting-filter controls.")


def pm(A,d):
    B=eye(len(A))
    for _ in range(d):B=mm(A,B)
    return B

def kron_all(A):
    n=len(A[0]);labels=list(product(range(n),repeat=len(A)))
    def mul(xs):
        ans=F(1)
        for x in xs:ans*=x
        return ans
    return [[mul(M[i][j] for M,i,j in zip(A,x,y)) for y in labels] for x in labels]

def tensor_trace(A,n,r,seams,V):
    # C = cyclic closure with original free seam powers; C sends rows in
    # reversed chronological contraction. Independent direct monomial sum
    # below checks its exact orientation.
    labels=list(product(range(n),repeat=r));idx={a:i for i,a in enumerate(labels)}
    S=kron_all([pm(V,h) for h in seams]);B=mm(S,A)
    return sum(B[idx[x]][idx[x[1:]+x[:1]]] for x in labels)

def calendar_polynomials():
    n=2;V=rot(n,0,1);num=0
    for r,d in ((2,3),(3,2)):
        labels=list(product(range(n),repeat=r));VV=kron_all([V]*r);k=len(labels)
        words=list(product(range(n),repeat=d));B={}
        for w in words:
            W=eye(n)
            for x in w:W=mask(mm(V,W),{x})
            B[w]=W
        for residues in product(range(n),repeat=d):
            for seams in ((0,)*r,tuple(i%2 for i in range(r))):
                pol=[eye(k)]
                for a in residues:
                    P={i for i,c in enumerate(labels) if sum(c)%n==a};new=[[[F(0)]*k for _ in range(k)] for j in range(len(pol)+1)]
                    for j,mat in enumerate(pol):
                        T=mm(VV,mat)
                        for i,row in enumerate(T):
                            q=j+(i not in P)
                            for l,u in enumerate(row):new[q][i][l]+=u
                    pol=new
                actual=[tensor_trace(mat,n,r,seams,V) for mat in pol]
                oracle=[F(0)]*(d+1)
                for ws in product(words,repeat=r):
                    q=sum(sum(w[t] for w in ws)%n!=a for t,a in enumerate(residues));W=eye(n)
                    for w,h in zip(ws,seams):W=mm(mm(pm(V,h),B[w]),W)
                    oracle[q]+=tr(W)
                assert actual==oracle,(r,d,residues,seams,actual,oracle)
                num+=1
    print(f"Exact coherent cyclic calendar coefficients: {num} full polynomial identities, including free seams.")


def comp(a,b):return tuple(a[i] for i in b)
def inv(a):return tuple(a.index(i) for i in range(len(a)))
def cycles(a):
    seen=set();c=0
    for i in range(len(a)):
        if i not in seen:
            c+=1;j=i
            while j not in seen:seen.add(j);j=a[j]
    return c

def delete(a,i):
    if a[i]==i:return a,True
    b=list(a);b[a.index(i)]=a[i];b[i]=i;return tuple(b),False

def centered(a,N):
    coeff={a:F(1)}
    for i in range(len(a)):
        out=coeff.copy()
        for p,x in coeff.items():
            b,fixed=delete(p,i);out[b]=out.get(b,F(0))-x/(1 if fixed else N)
        coeff={p:x for p,x in out.items() if x}
    return coeff

def pairing(a,b,N):
    r=len(next(iter(a)));return sum(x*y*F(N)**(cycles(comp(inv(p),q))-r) for p,x in a.items() for q,y in b.items())

def invert(A):
    n=len(A);B=[list(row)+list(irow) for row,irow in zip(A,eye(n))]
    for i in range(n):
        j=next(j for j in range(i,n) if B[j][i]);B[i],B[j]=B[j],B[i];v=B[i][i];B[i]=[x/v for x in B[i]]
        for j in range(n):
            if i!=j:
                c=B[j][i];B[j]=[x-c*y for x,y in zip(B[j],B[i])]
    return [row[n:] for row in B]

def invariant_checks():
    num=0
    for r in range(1,5):
        for N in (max(2,r),r+2):
            ps=list(permutations(range(r)));ds=[p for p in ps if all(i!=j for i,j in enumerate(p))]
            C=tuple((i+1)%r for i in range(r));ci=inv(C)
            us={p:centered(p,N) for p in ps}
            assert all(not us[p] for p in ps if p not in ds)
            for p in ds:
                assert us[p][p]==1
                assert all(x==p or x not in ds for x in us[p])
                # Explicit commutation of centering with tensor-factor permutation.
                assert {comp(comp(C,q),ci):v for q,v in us[p].items()}==us[comp(comp(C,p),ci)]
            if ds:
                G=[[pairing(us[p],us[q],N) for q in ds] for p in ds]
                A=[[pairing(us[p],us[comp(comp(C,q),ci)],N) for q in ds] for p in ds]
                Gi=invert(G);assert mm(G,Gi)==eye(len(ds))
                assert tr(mm(Gi,A))==r-1
            else:assert r==1
            num+=1
    print(f"Exact permutation centering and invariant Gram trace: {num} cases through r=4, confirming centered r−1 and full r.")

if __name__=='__main__':
    soft_losses();calendar_polynomials();invariant_checks()
