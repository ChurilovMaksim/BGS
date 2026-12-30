#!/usr/bin/env python3
"""Finite exact modular aperture controls and toy actual odd-dimensional norms.
Not a quantitative gap at fixed tau or an asymptotic trace/point law.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from collections import Counter
from math import gcd, pi
import random
import numpy as np

S=((3,4),(2,3)); I=((1,0),(0,1))
def mul(A,B,n=None):
    z=tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    return z if n is None else tuple(tuple(x%n for x in row) for row in z)
def power(m,n=None):
    A=S; R=I
    while m:
        if m&1:R=mul(R,A,n)
        A=mul(A,A,n);m//=2
    return R
def vec(A,v,n):return tuple(sum(A[i][j]*v[j] for j in range(2))%n for i in range(2))
def perms(n):
    seen=bytearray(n*n); reps=[]; sizes=Counter(); longest=0
    for a in range(n):
        for b in range(n):
            v=a*n+b
            if seen[v]:continue
            reps.append(v); x,y=a,b; count=0
            while not seen[x*n+y]:
                seen[x*n+y]=1; count+=1
                x,y=(3*x+4*y)%n,(2*x+3*y)%n
            assert (x,y)==(a,b)
            sizes[count]+=1;longest=max(longest,count)
    assert sum(seen)==n*n
    return reps,sizes,longest

def native(n,t):
    # Literal ordinary-midpoint generator; phases in radians; time t=N*tau.
    x=np.arange(n,dtype=float); q=x/n
    r=lambda q:(1-np.cos(14*pi*q))*(1+np.cos(2*pi*q))
    V=np.cos(14*pi*q)-.1+r(q)*(.1+np.sin(2*pi*q)/100)
    A=np.diag(V.astype(complex)); hopping=(-3-4j)/5*r(.5+(x+.5)/n)/200
    for j in range(n):
        A[j,(j+1)%n]+=hopping[j]; A[(j+1)%n,j]+=hopping[j].conjugate()
    v,H=np.linalg.eigh(A); K=(H*np.exp(1j*t*v))@H.conj().T
    a=np.arange(n,dtype=np.int64); inv8=pow(8,-1,n); inv2=pow(2,-1,n)
    M=np.exp(2j*pi*((-inv8*(3*a[:,None]**2-2*a[:,None]*a[None,:]+3*a[None,:]**2))%n)/n)/np.sqrt(n)
    U=K@M; W=np.zeros((n*n,n*n),complex)
    for i in range(n):
        for j in range(n):
            Z=np.zeros((n,n),complex); Z[a,(a+i)%n]=np.exp(2j*pi*((j*(a+inv2*i))%n)/n)
            W[:,i*n+j]=Z.flatten()/np.sqrt(n)
    assert np.linalg.norm(W.conj().T@W-np.eye(n*n),ord='fro')<1e-9
    Q=W.conj().T@np.kron(U,U.conj())@W
    return Q

def main():
    assert power(5)==((3363,4756),(2378,3363))
    J=((82,116),(58,82)); assert (82*82-116*58)%41!=0
    assert power(5,41)==I and all(power(j,41)!=I for j in range(1,5))
    orbitpoints=0
    for k in (1,2):
        n=41**k;R,count,T=perms(n)
        assert T==5*41**(k-1) and len(R)==(42*n-37)//5
        assert count[1]==1 and all(count[5*41**(j-1)]==336*41**(j-1) for j in range(1,k+1))
        orbitpoints+=n*n
    rng=random.Random(310403)
    primitive=phase=0
    for k in range(1,8):
        n=41**k; m=5*41**(k-1)
        for _ in range(160):
            v=(rng.randrange(n),rng.randrange(n))
            if v[0]%41==v[1]%41==0: continue
            assert vec(power(m,n),v,n)==v
            assert vec(power(m//5,n),v,n)!=v
            if k>1:assert vec(power(m//41,n),v,n)!=v
            primitive+=1
    # Raw metaplectic phase exact polynomial equality over odd residue rings.
    for n in (3,5,7,9,13,41,81,1681):
        i8=pow(8,-1,n); i2=pow(2,-1,n)
        for _ in range(1000):
            x,y,a,b=[rng.randrange(n) for _ in range(4)]
            A,B=vec(S,(a,b),n)
            L=-i8*(3*x*x-2*x*(y-a)+3*(y-a)**2)+b*(y-i2*a)
            R=-i8*(3*(x+A)**2-2*(x+A)*y+3*y*y)+B*(x+i2*A)
            assert (L-R)%n==0;phase+=1
    norms=[]
    for n in (3,5,7,9,11):
        reps,_,T=perms(n)
        for t in (0.,.05,.17):
            Q=native(n,t); P=np.zeros(n*n); P[reps]=1
            assert np.linalg.norm(Q.conj().T@Q-np.eye(n*n),ord='fro')<1e-8
            if t==0:
                for a in range(n):
                    for b in range(n):
                        A,B=vec(S,(a,b),n)
                        assert abs(Q[A*n+B,a*n+b]-1)<1e-9
            B=(1-P[:,None])*Q; BT=np.linalg.matrix_power(B,T)
            g=np.linalg.svd(BT,compute_uv=False)[0]
            assert g < (1e-8 if t==0 else .999999)
            norms.append((n,t,g))
    print(f"PASS: {orbitpoints} all bare orbit labels, {primitive} exact primitive period tests, {phase} modular raw kernel checks, {len(norms)} numerical toy actual odd-dimensional hard aperture norms (not asymptotic gap).")
    print('toy monitored norms:',norms)
if __name__=='__main__':main()
