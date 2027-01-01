#!/usr/bin/env python3
"""Finite Weyl-deck/return/anti-pulse controls. Not an asymptotic paired gap proof."""
if not __debug__: raise SystemExit('fail closed: run without -O/-OO')
import math, json, cmath, numpy as np
from fractions import Fraction as F
from collections import deque
from pathlib import Path
rng=np.random.default_rng(1088751)
S=((3,4),(2,3)); R=((3,2),(4,3)); B=((3,-2),(-4,3)); I=((1,0),(0,1)); lam=3+2*math.sqrt(2)
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def powm(A,h):
    C=I
    while h:
        if h&1:C=mul(C,A)
        A=mul(A,A); h//=2
    return C
def mv(A,x): return tuple(sum(A[i][j]*x[j] for j in range(2)) for i in range(2))
def inv(A):
    d=A[0][0]*A[1][1]-A[0][1]*A[1][0]
    return ((F(A[1][1],d),F(-A[0][1],d)),(F(-A[1][0],d),F(A[0][0],d)))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def neg(x):return tuple(-a for a in x)
def sub(x,y):return add(x,neg(y))
def mo(x):return tuple(a-round(a) for a in x)
def key(x):return tuple(a%1 for a in x)
def pwr(h):return powm(B,h) if h>=0 else powm(R,-h)
def ant(h,d):
    A=powm(B,h)
    return mv(inv(tuple(tuple(A[i][j]+I[i][j] for j in range(2)) for i in range(2))),d)
def op(U):return np.linalg.norm(U,ord=2)
def projerr(U,V):
    # phase by HS overlap (sufficient upper bound on optimized projective op error)
    z=np.trace(V.conj().T@U); c=z/abs(z) if abs(z)>1e-12 else 1
    return op(U-c*V)
def adj(U):return np.kron(U.conj(),U)

def make(N,tau):
    ij=np.arange(N); inv2=pow(2,-1,N); In=np.eye(N)
    def T(d):
        a,b=map(lambda x:int(x)%N,d)
        X=np.zeros((N,N),complex); X[ij,(ij+a)%N]=np.exp(2j*np.pi*(b*(ij+inv2*a)%N)/N);return X
    def J(n):return T((n[1],-n[0]))
    eq=[]
    for d in ((1,0),(0,1)):
        eq.append(np.kron(T(d).T,In)-np.kron(In,T(mv(S,d))))
    _,s,Vh=np.linalg.svd(np.vstack(eq),full_matrices=False)
    M=Vh[-1].conj().reshape((N,N),order='F'); U,_,V=np.linalg.svd(M);M=U@V
    assert max(op(M@T(d)@M.conj().T-T(mv(S,d))) for d in ((1,0),(0,1)))<1e-12
    coeff=[((1,0),.37+.11j),((0,1),.23-.13j),((1,1),.09+.07j),((2,-1),.04-.08j)]
    def U(alpha):
        A=np.zeros((N,N),complex)
        for d,c in coeff:
            phase=cmath.exp(2j*np.pi*float(sum(a*b for a,b in zip(alpha,d))/N)); H=c*phase*T(d); A+=H+H.conj().T
        vals,vec=np.linalg.eigh(A)
        kick=(vec*np.exp(1j*tau*N*vals))@vec.conj().T
        return kick@M
    def chartmap(start,end,k):
        x=mo(start); n=sub(start,x); acc=J(n).conj().T
        for _ in range(k):
            bx=mv(B,x); xn=mo(bx); nn=sub(bx,xn)
            acc=J(nn).conj().T@U(bx)@acc;x=xn
        nn=sub(end,x); assert all(a.denominator==1 for a in nn)
        return J(nn)@acc
    def realmap(start,k):
        end=mv(powm(B,k),start)
        return chartmap(start,end,k)
    # Orthogonal traceless HS coordinate isometry
    e=In.reshape(N*N,order='F')/math.sqrt(N)
    E=np.column_stack([e,np.eye(N*N)[:,:-1]])
    Q0=np.linalg.qr(E)[0][:,1:]
    assert np.linalg.norm(Q0.conj().T@e)<1e-12
    return T,J,M,U,chartmap,realmap,Q0

counts=dict(deck=0,swap=0,loop=0,pulse=0,haar=0)
errs=dict(deck=0.,swap=0.,loop=0.,pulse=0.,pulse_scaled=0.)
for N in (3,5,7):
    tau=.08
    T,J,M,U,chartmap,realmap,Q0=make(N,tau)
    for _ in range(20):
        alpha=tuple(F(int(i),17) for i in rng.integers(-17,18,size=2)); n=tuple(int(i) for i in rng.integers(-9,10,size=2));
        e=projerr(U(add(alpha,n)),J(n)@U(alpha)@J(mv(R,n)).conj().T);errs['deck']=max(errs['deck'],e);assert e<2e-12;counts['deck']+=1
    for h in (1,2,3,4):
      for _ in range(8):
        # B and R anti-kernels coincide; use true raw roots.
        theta=key(ant(h,tuple(int(i) for i in rng.integers(-8,9,size=2))))
        p=chartmap(theta,neg(theta),h);q=chartmap(neg(theta),theta,h)
        f=abs(np.trace(q@p))**2
        theta_m=mv(powm(R,2*h),theta); b=sub(theta_m,theta); assert all(i.denominator==1 for i in b)
        literal=np.eye(N,dtype=complex)
        for t in range(2*h):literal=literal@U(mv(powm(R,t),theta))
        literal=literal@J(b)
        ap=Q0.conj().T@adj(p)@Q0;aq=Q0.conj().T@adj(q)@Q0
        mixed=np.trace(aq@ap)
        e=max(abs(f-abs(np.trace(literal))**2),abs(f-1-mixed))
        errs['swap']=max(errs['swap'],float(e)); assert e<2e-8; counts['swap']+=1
    for h in (17,51):
      for _ in range(10):
        d=tuple(int(i) for i in rng.integers(-5,6,size=2)); qh=ant(h,d); uh=sub(qh,d)
        xi=tuple(F(int(i),19) for i in rng.integers(-19,20,size=2)); jm,jp=4,5
        P=realmap(mv(pwr(-jm),xi),jm);Q=realmap(xi,jp)
        P1=realmap(mv(pwr(-jm),add(xi,uh)),jm);Q1=realmap(add(xi,qh),jp)
        SJ=Q1.conj().T@Q;UJ=J(d)@P1@P.conj().T
        e=projerr(Q@SJ.conj().T@UJ@P,Q1@J(d)@P1)
        errs['loop']=max(errs['loop'],e);assert e<2e-12;counts['loop']+=1
    # Genuine anti-periodic shifts at disjoint centers. h is intentionally much larger than N;
    # these are finite unitary algebra/error controls, not asymptotic scales.
    for _ in range(4):
        h=87; endpoints=[0,29,58,87]; centers=[14,43,72]
        theta=key(ant(h,tuple(int(i) for i in rng.integers(-25,26,size=2))))
        dd=[tuple(int(i) for i in rng.integers(-3,4,size=2)) for j in centers]
        delt=[mv(pwr(-j),ant(h,d)) for j,d in zip(centers,dd)]
        def main(j,t):return mo(mv(pwr(t),delt[j]))
        def other(j,t):return tuple(sum(main(i,t)[k] for i in range(len(centers)) if i!=j) for k in range(2))
        def tot(t):return tuple(sum(main(i,t)[k] for i in range(len(centers))) for k in range(2))
        assert tot(h)==neg(tot(0))
        for j in range(3):
            a,b=endpoints[j],endpoints[j+1];x0=mo(mv(pwr(a),theta));x1=mo(mv(pwr(b),theta));
            # Exact small-lift recurrence of all nonmain increments throughout this block.
            for t in range(a,b):assert mv(B,other(j,t))==other(j,t+1)
            A=chartmap(add(x0,tot(a)),add(x1,tot(b)),b-a);A2=chartmap(neg(add(x0,tot(a))),neg(add(x1,tot(b))),b-a)
            M0=chartmap(add(x0,main(j,a)),add(x1,main(j,b)),b-a);M1=chartmap(neg(add(x0,main(j,a))),neg(add(x1,main(j,b))),b-a)
            e=projerr(np.kron(A,A2),np.kron(M0,M1)); errs['pulse']=max(errs['pulse'],float(e))
            bd=tau*sum(max(float(abs(v)) for v in other(j,t)) for t in range(a,b))
            errs['pulse_scaled']=max(errs['pulse_scaled'],float(e/max(bd,1e-15))); assert e<300*bd+2e-12; counts['pulse']+=1
# Exact anti-root subgroup Haar permutation check independent of physical dimension.
for h in range(1,6):
    cols=[key(ant(h,(1,0))),key(ant(h,(0,1)))];seen={(F(0),F(0))};dq=deque(seen)
    while dq:
        x=dq.popleft()
        for c in cols:
            y=key(add(x,c))
            if y not in seen:seen.add(y);dq.append(y)
    bh=powm(B,h); target=abs((bh[0][0]+1)*(bh[1][1]+1)-bh[0][1]*bh[1][0]);assert len(seen)==target
    for d in ((0,0),(1,3),(-7,1),(9,-5)):
        z=ant(h,d); assert {key(add(x,z)) for x in seen}==seen;counts['haar']+=len(seen)
print(json.dumps({'counts':counts,'max_errors':errs,'scope':'finite actual raw-Weyl covariance, swap/deck trace, finite two-lift loop, exact anti-group Haar and localized block controls; synthetic kick stress; no paired-gap or native asymptotic proof'},sort_keys=True,indent=2))
