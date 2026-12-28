#!/usr/bin/env python3
"""Independent actual native score finite mask gauge checks.
Test nonliteral beta and Taylor sizes solely for algebraic finite gauge, not physical asymptotics.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from functools import lru_cache
from collections import defaultdict
from itertools import product
import numpy as np
from scipy import sparse
T=np.array([[3,2],[4,3]],dtype=int); R=T.T
r={0:1.0,1:.5,-1:.5,7:-.5,-7:-.5,6:-.25,-6:-.25,8:-.25,-8:-.25}
g={}
for b in range(-9,10):
    c=.5*(abs(b)==7)+.1*r.get(b,0)-.1*(b==0)+(r.get(b-1,0)-r.get(b+1,0))/(200j)
    if c:g[0,b]=c
    for a in (-1,1):
        c=r.get(b,0)*((-3-4j)/5 if a==1 else (-3+4j)/5)/200
        if c:g[a,b]=c
assert len(g)==32
assert max(max(abs(x)for x in w)for w in g)==9
beta=.11
def mod(v,N):return tuple(int(x)%N for x in v)
@lru_cache(maxsize=10000)
def raw(d,N,s):
    A=tuple(T@np.array(d)); cur={(0,0):1+0j}; accum=cur.copy()
    for k in range(1,s+1):
        nxt=defaultdict(complex)
        for u,w in cur.items():
            a,b=A[0]+u[0],A[1]+u[1]
            for (p,q),val in g.items():
                det=(p*b-q*a)*pow(2,-1,N)%N
                ph=np.exp(2j*np.pi*det/N)
                nxt[u[0]+p,u[1]+q]+=w*val*(ph-ph.conjugate())*1j*beta/k
        cur=nxt
        for u,w in cur.items():accum[u]=accum.get(u,0)+w
    return A,accum

rng=np.random.default_rng(413570)
N=1681;s=2
assert 2*9*s+16*1<N
checks=0;bad=0;liftchecks=0;worst=0;singerr=0
for hcase in range(65):
    m=int(rng.integers(1,9)); D=113
    z=rng.integers(0,D,size=2); ss=[z.copy()]
    for _ in range(m-1):ss.insert(0,(R@ss[0])%D)
    centers=[rng.integers(-N,N,size=2)]
    for j in range(m):
        # Not true tracks: finite arbitrary shifts and independent whole-mask lifts.
        centers.append((T@centers[-1]+rng.integers(-4,5,size=2))%N+N*rng.integers(-3,4,size=2))
    if hcase%11==0:centers[-1]+=np.array([N//3,0])
    E=[]
    for b in centers:
        H=[b+np.array(q)for q in product(range(-1,2),repeat=2)if rng.integers(3)]
        E.append(np.array(H if H else[b]))
    M=np.eye(len(E[0]),dtype=complex);M0=M.copy();theta=1+0j
    # Q shift parity under alternative mask lifts.
    ks=rng.integers(-3,4,size=(m+1,2))
    for j in range(m):
        A=np.zeros((len(E[j+1]),len(E[j])),complex);B=A.copy();qr=set();qp=set()
        sj=ss[j]
        for c,d in enumerate(E[j]):
            td,raws=raw(mod(d,N),N,s)
            hits={(int(td[0]+u[0])%N,int(td[1]+u[1])%N):u for u in raws}
            assert len(hits)==len(raws)
            for i,dp in enumerate(E[j+1]):
                hit=hits.get(mod(dp,N))
                if hit is None:continue
                w=np.array(hit); val=raws[tuple(w)]
                A[i,c]=val*np.exp(2j*np.pi*(w@sj)/D);B[i,c]=val
                qnum=w-dp+T@d;assert np.all(qnum%N==0)
                qr.add(tuple(qnum//N));qprime=w-(dp+N*ks[j+1])+T@(d+N*ks[j])
                assert np.all(qprime%N==0);qp.add(tuple(qprime//N))
                checks+=1
        if not qr:
            assert not np.any(A)and not np.any(B);bad+=1
        else:
            assert len(qr)==len(qp)==1
            q=np.array(next(iter(qr)));qprime=np.array(next(iter(qp)))
            assert np.array_equal(qprime,q+T@ks[j]-ks[j+1]);liftchecks+=1
            th=np.exp(2j*np.pi*(N*q@sj%D)/D);theta*=th
            a=np.exp(2j*np.pi*((E[j+1]@sj)%D)/D);b=np.exp(-2j*np.pi*((E[j]@(R@sj))%D)/D)
            worst=max(worst,np.linalg.norm(A-th*a[:,None]*B*b[None,:]))
        M=A@M;M0=B@M0
    a=np.exp(2j*np.pi*((E[-1]@ss[-1])%D)/D);b=np.exp(-2j*np.pi*((E[0]@(R@ss[0]))%D)/D)
    worst=max(worst,np.linalg.norm(M-theta*a[:,None]*M0*b[None,:]))
    singerr=max(singerr,np.linalg.norm(np.linalg.svd(M,compute_uv=False)-np.linalg.svd(M0,compute_uv=False)))
assert worst<1e-10 and singerr<1e-10
print('native 32 seed, 65 arbitrary lifted schedules:',checks,'feasible endpoints',bad,'zero cut edges',liftchecks,'whole-cell relift transformations. Max matrix/singular error',worst,singerr)

# Independent full sparse actual score first-order cut and parity sum in N=41.
N=41;s=1;D=N**2;vals=[[],[]];rs=[[],[]];cs=[[],[]];rv=[];cv=[];vv=[]
for a,b in product(range(N),repeat=2):
    d=np.array([a,b]);col=a*N+b;td,raws=raw((a,b),N,s)
    for u,w in raws.items():
        u=np.array(u);dp=np.array(mod(np.array(td)+u,N));row=dp[0]*N+dp[1]
        qnum=u-dp+T@d;assert np.all(qnum%N==0);q=qnum//N
        k=q[0]%2
        rs[k].append(row);cs[k].append(col);vals[k].append(w)
        # actual half-character phase directly from raw Fourier innovation.
        rv.append(row);cv.append(col);vv.append(w*((-1.)**int(u[0])))
P=[sparse.csr_matrix((vals[k],(rs[k],cs[k])),shape=(D,D))for k in range(2)]
A=P[0]+P[1];B=sparse.csr_matrix((vv,(rv,cv)),shape=(D,D))
E=sparse.eye(D,dtype=complex,format='csr');O=sparse.csr_matrix((D,D),dtype=complex);C=E.copy();C1=E.copy()
for m in range(1,4):
    E,O=(P[0]@E+P[1]@O,P[1]@E+P[0]@O)
    C=A@C;C1=B@C1
    diff=C1.diagonal().sum()-C.diagonal().sum()+2*O.diagonal().sum()
    assert abs(diff)<1e-9
    print('native first-order cut m',m,'trace parity residual',abs(diff),'odd subtotal',O.diagonal().sum())
print('PASS: independent actual native mask gauge algebra.')
