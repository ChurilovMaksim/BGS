#!/usr/bin/env python3
"""Finite diagnostics for the actual survivor/moving reduction proof.
Exact integer/rational trace/window identities; separate numerical finite Hilbert-space checks.
Not a simulation of native dynamics or a proof of the assumed zero-centered half-gap.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from itertools import product
import numpy as np

def ck(x,msg):
    if not x: raise AssertionError(msg)

def matmul(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
def mt(a): return list(map(list,zip(*a)))
def trace(a): return sum(a[i][i] for i in range(len(a)))
def kron(a,b):
    return [[a[i][j]*b[k][l] for j in range(len(a[0])) for l in range(len(b[0]))] for i in range(len(a)) for k in range(len(b))]
def sub(a,b):return [[x-y for x,y in zip(i,j)] for i,j in zip(a,b)]
def scale(s,a):return [[s*x for x in i] for i in a]
for n in range(2,7):
    I=[[int(i==j) for j in range(n*n)] for i in range(n*n)]
    S=[[int(i//n==j%n and i%n==j//n) for j in range(n*n)] for i in range(n*n)]
    W=[[(-1 if j==0 else 1)*int(i==(j+1)%n) for j in range(n)] for i in range(n)]
    V=kron(W,W)
    for sign in (-1,1):
        P=scale(Q(1,2),[[a+sign*b for a,b in zip(i,j)] for i,j in zip(I,S)])
        ck(trace(P)==Q(n*(n+sign),2),('SymAlt dim',n,sign))
        ck(trace(matmul(V,P))==Q(trace(W)**2+sign*trace(matmul(W,W)),2),('SymAlt trace',n,sign))
        ck(matmul(P,P)==P,('projector',n,sign))
        # deliberately arbitrary cross-block-capable X, not block diagonal
        X=[[Q((i*3+j*5)%9-4,7) for j in range(n*n)] for i in range(n*n)]
        lhs=trace(matmul(V,matmul(X,mt(X))))-sign*trace(matmul(V,matmul(mt(X),X)))
        rhs=trace(matmul(sub(matmul(V,X),scale(sign,matmul(X,V))),mt(X)))
        ck(lhs==rhs,('cyclic phase identity',n,sign))
# Integer padded central-window containment and greedy incidence accounting.
for T in range(1,40):
    M=2*T
    for t in range(M,2*M+1):
        a=t-M//2;b=t+M//2
        ck(0<=a<=t<=b<=3*M and b-a==M,('padded gate fits',T,t))
    for m in range(3*M,7*M+1):
        inds=[i for i in range(m+1) if i%3!=0 and M//2<=i<=m-M//2]
        keep=[]; left=inds[:]
        while left:
            t=left[0];keep.append(t);left=[j for j in left if abs(j-t)>M]
        ck(len(inds)<=(2*M+1)*len(keep),('greedy cover',T,m))
print('PASS exact Sym/Alt projector and trace identities, cross-block cyclic phases, padded integer windows')
# Numerical HS absolute-value and purification covariance diagnostics.
rng=np.random.default_rng(20261227)
def sqrt_density(A):
    U,s,V=np.linalg.svd(A,full_matrices=False)
    return (U*s)@U.conj().T
for n,m in [(2,3),(3,2),(4,9),(5,25),(7,7)]:
    for _ in range(12):
        A=rng.normal(size=(n,m))+1j*rng.normal(size=(n,m));B=rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
        R=sqrt_density(A);S=sqrt_density(B)
        ck(np.linalg.norm(R-S)<=np.sqrt(2)*np.linalg.norm(A-B)+1e-10,'rectangular modulus')
        U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        V=np.linalg.qr(rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)))[0]
        C=np.exp(.7j)*U@A@V.T
        ck(np.linalg.norm(sqrt_density(C)-U@R@U.conj().T)<1e-9,'phase ignored')
        p=np.linalg.norm(A)**2;g=R-np.trace(R).real/n*np.eye(n)
        diff=np.linalg.eigvalsh(A@A.conj().T-p/n*np.eye(n))
        ck(np.sum(abs(diff))<=2*np.sqrt(2*p)*np.linalg.norm(g)+1e-9,'trace-deficit conversion')
print('PASS 60 rectangular modulus, phase covariance and trace-deficit numerical conditions')
# Exact finite cyclic translation mechanism, tested numerically with actual Weyl matrices on an entangled state.
# For a unit reference psi, each pair coherent measurement distribution is N^-2 over ordered endpoints.
# All common shifts of each pair are summed independently; product cap not assumed.
n=3;half=pow(2,-1,n);labels=list(product(range(n),repeat=2));idx={v:i for i,v in enumerate(labels)};L=len(labels)
D=[]
for a,b in labels:
    w=np.zeros((n,n),complex)
    for x in range(n):w[x,(x+b)%n]=np.exp(2j*np.pi*(a*(x+half*b)%n)/n)
    D.append(w)
psi=rng.normal(size=n)+1j*rng.normal(size=n);psi/=np.linalg.norm(psi)
ps=[w@psi for w in D]
pi=np.array([abs(np.vdot(psi,w@psi))**2/n for w in D]);ck(abs(pi.sum()-1)<1e-12,'ambiguity mass')
M=np.empty((L,L,L),complex)
for i,d in enumerate(labels):
    for j,wprime in enumerate(labels):
        w=tuple((a+b)%n for a,b in zip(d,wprime))
        for k,v in enumerate(labels):M[i,j,k]=np.vdot(ps[idx[w]],D[k]@ps[j])/np.sqrt(n)
for _ in range(8):
    Y=rng.normal(size=(L,L))+1j*rng.normal(size=(L,L));Y/=np.linalg.norm(Y)
    # rho(d1,d2)=sum over independent within-pair translations; joint amplitude entangled via Y.
    P=np.empty((L,L))
    for i in range(L):
        for j in range(L):
            amps=M[i]@Y@M[j].T
            P[i,j]=np.sum(np.abs(amps)**2)/n**4
    conv=np.array([[pi[idx[tuple((a-b)%n for a,b in zip(d,v))]] for v in labels] for d in labels])
    rhs=conv@(abs(Y)**2)@conv.T
    ck(np.max(np.abs(P-rhs))<1e-12 and abs(P.sum()-1)<1e-12,'entangled pair marginal convolution')
print('PASS 8 entangled finite Weyl coherent-grid convolution diagnostics (not native dynamics)')
