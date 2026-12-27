#!/usr/bin/env python3
"""Independent finite block-power, normalized-HS Haar entry and Wg tail
checks for strong growing-genus. These do not simulate the giant native
transfer or verify asymptotic arithmetic by numerics."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import numpy as np
from itertools import permutations, product
from fractions import Fraction as Q
import math
rng=np.random.default_rng(41301730)
for d,p in ((5,2),(7,3),(10,4)):
    # Nonnormal contractive bare nonconstant block with general crossings.
    T=(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))/20
    T[:p,:p]+=np.eye(p)*.75
    A=T[:p,:p];B=T[:p,p:];C=T[p:,:p];F=T[p:,p:]
    for j in range(0,20):
        powj=[np.linalg.matrix_power(T,k) for k in range(j+1)]
        x=[M[:p,:p] for M in powj];Z=powj[j]
        QP=sum((np.linalg.matrix_power(F,k)@C@x[j-1-k] for k in range(j)),np.zeros((d-p,p),complex))
        PQ=sum((x[j-1-k]@B@np.linalg.matrix_power(F,k) for k in range(j)),np.zeros((p,d-p),complex))
        QQ=np.linalg.matrix_power(F,j)+sum((powj[j-1-k][p:,:p]@B@np.linalg.matrix_power(F,k) for k in range(j)),np.zeros((d-p,d-p),complex))
        assert np.linalg.norm(QP-Z[p:,:p])+np.linalg.norm(PQ-Z[:p,p:])+np.linalg.norm(QQ-Z[p:,p:])<1e-10
    print("first-P visit and Q/P exact block powers",d,p)
for a in range(2,30):
    for j in range(1000):
        k,l=divmod(j,a)
        assert k*a+l==j and 0<=l<a
        assert Q(k+1)>=Q(j,a)

def compose(a,b):return tuple(a[i] for i in b)
def inverse(a):return tuple(a.index(i) for i in range(len(a)))
def cycles(p):
    z=set();c=0
    for i in range(len(p)):
        if i in z:continue
        c+=1;j=i
        while j not in z:z.add(j);j=p[j]
    return c
def plen(p):return len(p)-cycles(p)
def inverseQ(A):
    D=len(A);B=[[Q(v) for v in x]+[Q(int(i==j)) for j in range(D)] for i,x in enumerate(A)]
    for i in range(D):
        k=next(k for k in range(i,D) if B[k][i])
        B[i],B[k]=B[k],B[i];v=B[i][i];B[i]=[x/v for x in B[i]]
        for k in range(D):
            if k!=i:
                v=B[k][i];B[k]=[x-v*y for x,y in zip(B[k],B[i])]
    return [x[D:] for x in B]
for N,r in ((3,2),(3,3),(4,3)):
    P=list(permutations(range(r)));D=N**r
    I=list(product(range(N),repeat=r))
    S=[]
    for p in P:
        A=np.zeros((D,D))
        for i,k in enumerate(I):A[I.index(tuple(k[j] for j in p)),i]=1
        S.append(A)
    V=np.column_stack([A.flatten(order='F')/math.sqrt(D) for A in S])
    G=[[Q(1,N**plen(compose(inverse(p),q))) for q in P] for p in P]
    Gi=inverseQ(G)
    assert np.linalg.norm(V.T@V-np.array(G,float))<1e-12
    H=V@np.array(Gi,float)@V.T
    assert np.linalg.norm(H@H-H)<1e-10
    for k in range(len(P)):
        p=P[k];i=tuple(range(r));j=tuple(i[t] for t in p)
        y=I.index(i)+D*I.index(j);x=I.index(i)+D*I.index(i)
        entry=H[x,y]
        expected=float(Gi[0][k])/D
        assert abs(entry-expected)<1e-10
    U=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));q,R=np.linalg.qr(U)
    q=q@np.diag(np.exp(-1j*np.angle(np.diag(R))))
    Ut=np.ones((1,1))
    for _ in range(r):Ut=np.kron(Ut,q)
    Ad=np.kron(Ut.conj(),Ut)
    for i,j,k,l in ((0,1,1,2),(2,0,3,1)):
        cf=Ad[i+D*j,k+D*l]
        assert abs(cf-Ut[i,k]*Ut[j,l].conjugate())<1e-12
    assert abs(np.trace(Ad)-abs(np.trace(q))**(2*r))<1e-9
    print("actual normalized HS entry and permutation Wg Gram",N,r,len(P))
print("All independent strong growing-genus finite controls passed.")

