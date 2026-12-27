#!/usr/bin/env python3
"""Independent finite structural guard for shared-Bell Gram and Casimir.
Not a simulation of the large-N native dynamics or full highest-weight proof."""
from itertools import combinations_with_replacement, combinations, product
from fractions import Fraction as Q
import numpy as np
import math
for N in range(2,9):
    lo=10**100;minw=None;tot=0
    for s in combinations_with_replacement(range(-4,5),N):
        if sum(s)!=0 or not any(s):continue
        a=s[::-1];p=[sum(a[:k]) for k in range(1,N)]
        assert all(x>=1 for x in p)
        e=sum(x*x for x in a)+sum(a[i]-a[j] for i,j in combinations(range(N),2))
        assert e==sum(x*x for x in a)+2*sum(p)
        assert e>=2*N;tot+=1
        if e<lo:lo=e;minw=a
    assert lo==2*N
    print("Balanced integer highest weights",N,tot,"minimum",minw,"eigenvalue",Q(lo,N))

def Weyl(N,a,b):
    X=np.zeros((N,N),complex);w=np.exp(2j*np.pi/N)
    for k in range(N):X[(k+a)%N,k]=w**(b*k)
    return X
def eye(N):return np.eye(N)
def swapSlots(N,r,i,j):
    # Dense small fixture only.
    order=list(range(4*r));order[i],order[j]=order[j],order[i]
    return np.eye(N**(2*r)).reshape((N,)*(4*r)).transpose(order).reshape(N**(2*r),N**(2*r))
def insertion(N,r,i,j,v):
    # Vectorization with left/conjugate-right slots explicitly ordered:
    # residual tensor coordinates are the natural increasing order.
    pair={i,j};others=[k for k in range(2*r) if k not in pair]
    E=np.zeros((N**(2*r),N**(2*r-2)),complex)
    Z=Weyl(N,*v)/math.sqrt(N)
    for idx in product(range(N),repeat=2*r):
        a,b=idx[i],idx[j];t=tuple(idx[k] for k in others)
        E[np.ravel_multi_index(idx,(N,)*(2*r)),np.ravel_multi_index(t,(N,)*(2*r-2))]=Z[a,b]
    return E
for N,r in ((2,2),(3,2),(2,3)):
    d=N**(2*r)
    W=list(product(range(N),repeat=2))
    Bell={}
    for i in range(r):
      for j in range(r,2*r):
        Bell[i,j]=[insertion(N,r,i,j,v) for v in W[:min(3,N*N)]]
    e0=Bell[0,r][0];e1=Bell[0,r+1][0]
    assert np.linalg.norm(e0.conj().T@e0-np.eye(N**(2*r-2)))<1e-10
    for u,v in product(range(min(3,N*N)),repeat=2):
        z=Bell[0,r][u].conj().T@Bell[0,r+1][v]
        assert np.linalg.norm(z.conj().T@z-np.eye(N**(2*r-2))/N**2)<1e-10
    for k in range(1,min(3,N*N)+1):
        pp=[]
        for j in range(r,2*r):
            E=np.column_stack(Bell[0,j][:k]);pp.append(E@E.conj().T)
        assert np.linalg.norm(pp[0]@pp[1],ord=2)<=k/N+1e-10
        assert np.linalg.norm(sum(pp),ord=2)<=1+(r-1)*k/N+1e-10

    # Direct full Weyl Casimir on left and conjugate-right vectorized legs.
    def slot(w,k):
        A=np.ones((1,1))
        for i in range(2*r):A=np.kron(A,w if i==k else eye(N))
        return A
    HH=np.zeros((d,d),complex)
    for v in W:
        U=Weyl(N,*v)
        C=sum(slot(U,i) for i in range(r))-sum(slot(U.T,j) for j in range(r,2*r))
        HH+=C.conj().T@C/N**2
    exact=2*r*np.eye(d)
    for i,j in combinations(range(r),2):exact+=2*swapSlots(N,r,i,j)/N
    for i,j in combinations(range(r,2*r),2):exact+=2*swapSlots(N,r,i,j)/N
    exact=exact.astype(complex)
    for i in range(r):
        for j in range(r,2*r):
            E=Bell[i,j][0];exact-=2*(E@E.conj().T)
    assert np.linalg.norm(HH-exact)<1e-9
    eig=np.linalg.eigvalsh(HH);pos=eig[eig>1e-9]
    assert len(pos)>0 and abs(min(pos)-2)<1e-8
    print("Shared Bell spectator and exact Casimir",N,r,d,
          "operator Frobenius residual",np.linalg.norm(HH-exact),
          "gap",min(pos))
print("All independent growing-degree sharp-gap controls passed.")
