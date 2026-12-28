#!/usr/bin/env python3
"""Exact finite rational scattering, endpoint slice, singleton partition and signed
calendar controls. Flat Hadamard is a finite algebra fixture, not a native gap test."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product,combinations
from math import prod
import random


def mm(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def tr(A):return list(map(list,zip(*A)))
def eye(n):return [[F(int(i==j)) for j in range(n)] for i in range(n)]
def add(A,B):return [[a+b for a,b in zip(x,y)] for x,y in zip(A,B)]
def sub(A,B):return [[a-b for a,b in zip(x,y)] for x,y in zip(A,B)]
def kron(A,B):return [[A[i][j]*B[k][l] for j,l in product(range(len(A[0])),range(len(B[0])))] for i,k in product(range(len(A)),range(len(B)))]
def mv(A,x):return [sum(a*b for a,b in zip(r,x)) for r in A]
def norm(x):return sum(a*a for a in x)

def det(A):
    n=len(A)
    if n==0:return F(1)
    if n==1:return A[0][0]
    return sum((-1)**j*A[0][j]*det([[a[k] for k in range(n) if k!=j] for a in A[1:]]) for j in range(n))

def psd_small(A):
    # all principal minors characterize finite real symmetric PSD matrices
    n=len(A);assert A==tr(A)
    return all(det([[A[i][j] for j in I] for i in I])>=0 for k in range(1,n+1) for I in combinations(range(n),k))


def fixture():
    n=4;U=[[F((-1)**((i&j).bit_count()),2) for j in range(n)] for i in range(n)];assert mm(U,tr(U))==eye(n)
    R=[(i,j) for i in range(n) for j in range(n) if i!=j]
    C=[[U[i][a]*U[j][a] for a in range(n)] for i,j in R];B=tr(C)
    D=[[U[i][k]*U[j][l] for k,l in R] for i,j in R]
    # In the flat case P=J, A centered is zero; C kills scalar diagonal.
    assert all(sum(r)==0 for r in C)
    delta=mm(C,B);S=add(D,delta);assert mm(S,tr(S))==eye(len(R))
    return n,U,R,C,B,D,delta,S


def endpoint():
    n,U,R,C,B,D,delta,S=fixture();p=F(1,4);ct=0
    for a,i in product(range(2),range(n)):
        idx=[j for j,x in enumerate(R) if x[a]==i]
        # smaller row Gram for F_i C, smaller column Gram for ΔF_i
        X=[C[j] for j in idx];G=mm(X,tr(X));assert psd_small(sub([[p*x for x in row] for row in eye(len(idx))],G))
        Y=[[delta[j][k] for j in range(len(R))] for k in idx];H=mm(Y,tr(Y));assert psd_small(sub([[p*x for x in row] for row in eye(len(idx))],H))
        assert all(sum(S[q][j]**2 for j in idx)<=4*p for q in range(len(R)))
        ct+=3
    print(f"Endpoint slices: {ct} exact PSD principal-minor and row-marginal bounds in exact unitary static scattering fixture.")


def partitions(n):
    if n==0:yield ()
    else:
        for p in partitions(n-1):
            yield p+((n-1,),)
            for k in range(len(p)):yield p[:k]+(p[k]+(n-1,),)+p[k+1:]

def valid(p):return all(not ({0,1}<=set(C) or {2,3}<=set(C)) for C in p)
def equal(x,p):return all(len({x[i] for i in C})==1 for C in p)
def exact(x,p):return equal(x,p) and len({x[C[0]] for C in p})==len(p)
def touch(p,q,a):return any(len(C)>1 and any(i//2==a for i in C) for pp in (p,q) for C in pp)
def hard(p,q):return any(len(C)>=2 and len(D)>=2 and C!=D and set(C)&set(D) for C in p for D in q)


def local_telescope():
    n,U,R,C,B,D,delta,S=fixture();pmax=F(1,4);L=len(R);coords=[a+b for a,b in product(R,repeat=2)];rng=random.Random(1915);fibres=checks=0
    ps=[p for p in partitions(4) if valid(p)]
    for pp,qq in product(ps,repeat=2):
        act=[a for a in range(2) if touch(pp,qq,a)]
        # Bare mixed transfer uses D only on touched tapes.
        W=kron(D if 0 in act else S,D if 1 in act else S);V=kron(S,S)
        X=[i for i,x in enumerate(coords) if exact(x,pp)];Y=[i for i,x in enumerate(coords) if exact(x,qq)]
        if not X or not Y:continue
        # Direct exact telescope on either endpoint tying the other tape.
        for a in act:
            side=pp if any(len(C)>1 and any(i//2==a for i in C) for C in pp) else qq
            cls=next(C for C in side if len(C)>1 and any(i//2==a for i in C));i=next(i for i in cls if i//2==a);j=next(j for j in cls if j//2!=a)
            vv=[F(rng.randrange(-2,3)) if exact(x,side) else F(0) for x in coords]
            E=kron(delta if a==0 else eye(L),delta if a==1 else eye(L));uv=mv(E,vv)
            chunks=[]
            for k in range(n):
                vk=[v if coords[t][j]==k else F(0) for t,v in enumerate(vv)]
                assert all(not v or coords[t][i]==k for t,v in enumerate(vk))
                uk=mv(E,vk)
                assert all(not u or coords[t][j]==k for t,u in enumerate(uk))
                assert norm(uk)<=pmax*norm(vk)
                chunks.append(uk);fibres+=1
            assert [sum(a) for a in zip(*chunks)]==uv and sum(norm(x) for x in chunks)==norm(uv)
            assert norm(uv)<=pmax*norm(vv)
        xx=[F(rng.randrange(-2,3)) if t in X else F(0) for t in range(L*L)]
        dif=mv(sub(V,W),xx);dif=[v if i in Y else F(0) for i,v in enumerate(dif)]
        assert norm(dif)<=len(act)**2*pmax*norm(xx);checks+=1
    print(f"Singleton endpoint-local telescope: {fibres} exact other-tape orthogonal fiber bounds, {checks} exact mixed S/D rectangular transfer controls.")


def bare_povm():
    n,U,*_=fixture();ct=0;p=F(1,4)
    for s,k in ((1,2),(2,1),(2,2),(3,1)):
        # W_C^*P_i W_C for s>=2 diagonal P_ij, for singleton ordinary rank-one.
        def M(i,s):return [[U[i][j]**2 if j==l else F(0) for l in range(n)] for j in range(n)] if s>=2 else [[U[i][j]*U[i][l] for l in range(n)] for j in range(n)]
        G=[[F(0)]*(n*n) for _ in range(n*n)]
        for i in range(n):G=add(G,kron(M(i,s),M(i,k)))
        # For this flat fixture any nonsingleton diagonal is exactly pI,
        # each other POVM sums to I; hence G=pI exact, even with singleton.
        assert G==[[p*x for x in row] for row in eye(n*n)];ct+=1
    print(f"Hard switch with singleton: {ct} exact pullback-POVM operator equalities (one or both classes nonsingleton).")


def soft_probabilities():
    rng=random.Random(1916);ct=0
    for n in range(2,8):
        P=[[F(1,n) for _ in range(n)] for _ in range(n)]
        # Exact non-flat rational bistochastic mixtures for probability step.
        for trial in range(4):
            perm=list(range(n));rng.shuffle(perm);a=F(trial+1,5)
            Q=[[a*P[i][j]+(1-a)*int(perm[i]==j) for j in range(n)] for i in range(n)]
            assert all(sum(row)==1 for row in Q) and all(sum(col)==1 for col in zip(*Q));p=max(map(max,Q))
            for A in (Q,tr(Q)):
                for s in (2,3):
                    law={x:sum(F(1,n)*prod(A[i][j] for i in x) for j in range(n)) for x in product(range(n),repeat=s)}
                    assert sum(law.values())==1
                    for t in range(s):
                        assert all(sum(v for x,v in law.items() if x[t]==i)==F(1,n) for i in range(n))
                    for i,j in combinations(range(s),2):assert sum(v for x,v in law.items() if x[i]==x[j])<=p
                    ct+=1
    print(f"Soft-switch phase-witness averaged collision laws: {ct} exact forward/backward stochastic mixture controls (witness only).")


def cyclic_masks():
    n,U,R,C,B,D,delta,S=fixture();L=len(R);coords=[a+b for a,b in product(R,repeat=2)];lookup={x:j for j,x in enumerate(coords)};V=kron(S,S);ct=0
    ps=[p for p in partitions(4) if valid(p)]
    for pp,qq in product(ps,repeat=2):
        X=[i for i,x in enumerate(coords) if exact(x,pp)];Y=[i for i,x in enumerate(coords) if exact(x,qq)]
        # d=2 two consecutive static blocks. Cyclic tensor closing imposes
        # swap on block factors, not swapping endpoints within a replica.
        direct=F(0);tensor=F(0)
        for j in Y:
            # first/last coordinates in the actual one-copy cyclic path
            b0,b1=coords[j][:2],coords[j][2:];t0,t1=R.index(b0),R.index(b1)
            i_swap=lookup[b1+b0]
            for k in X:
                a0,a1=coords[k][:2],coords[k][2:];u0,u1=R.index(a0),R.index(a1)
                direct+=S[t0][u0]*S[u1][t0]*S[t1][u1]*S[u0][t1]
                # Tr[R P_qq V P_pp V]: index j in last projected range;
                # k is first column state. R maps j to swapped(j).
                tensor+=V[j][k]*V[k][i_swap]
        assert direct==tensor;ct+=1
    print(f"Exact singleton-containing one-copy signed calendar contraction: {ct} rational partition-pair controls incl exact distinctness.")

if __name__=='__main__':endpoint();local_telescope();bare_povm();soft_probabilities();cyclic_masks()
