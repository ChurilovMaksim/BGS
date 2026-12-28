#!/usr/bin/env python3
"""Independent finite anchored winding closure/half-character/wrap tests.
A small ordinary modular-half toy with full cut phases; no giant native
simulation or assumed scalar lower."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
import numpy as np
from itertools import product
from collections import defaultdict, Counter
from functools import lru_cache
import math
T=np.array([[3,2],[4,3]],dtype=int); S=T.T
terms={(1,0):.25+0.07j,(-1,0):.25-0.07j,(0,1):.16-.09j,(0,-1):.16+.09j}
beta=.35; sN=1
def centered(v,N):
    return tuple((int(x)+(N-1)//2)%N-(N-1)//2 for x in v)
@lru_cache(None)
def raw(d,N):
    td=tuple(T@np.array(d));cu={(0,0):1+0j}
    for (a,b),g in terms.items():
        e=(a*td[1]-b*td[0])*pow(2,-1,N)%N
        ph=np.exp(2j*np.pi*e/N)
        cu[a,b]=1j*beta*g*(ph-ph.conjugate())
    return td,cu
def path_coeff(start,m,N):
    # Propagate ordinary label residues and an independent net unwrapped innovation.
    p={(start,(0,0)):1+0j}
    for _ in range(m):
        q=defaultdict(complex)
        for (d,v),c in p.items():
            td,C=raw(d,N)
            for u,w in C.items():
                disp=tuple(T@np.array(v)+np.array(u))
                dp=centered(np.array(td)+np.array(u),N)
                q[dp,disp]+=c*w
        p=q
    return p
def direct(start,z,m,N):
    h=np.array((np.linalg.matrix_power(S,m)-np.eye(2,dtype=int))@z*N,float)
    assert np.max(abs(h-np.rint(h)))<1e-8
    p={start:np.exp(2j*np.pi*np.dot(h,start)/N)}
    for j in range(m):
        sj=np.linalg.matrix_power(S,m-1-j)@z
        q=defaultdict(complex)
        for d,c in p.items():
            td,C=raw(d,N)
            for u,w in C.items():
                dp=centered(np.array(td)+np.array(u),N)
                q[dp]+=c*w*np.exp(2j*np.pi*np.dot(u,sj))
        p=q
    return {dp:z0*np.exp(2j*np.pi*np.dot(np.array(start)-np.array(dp),z)) for dp,z0 in p.items()}
# Complete characteristic sample u=Nz in Fix S^m, with exact denominator.
def grid(m):
    D=np.linalg.matrix_power(S,m)-np.eye(2,dtype=int)
    a,b,c,d=map(int,D.flatten());g=a*d-b*c
    G=abs(g); seen=set()
    for x,y in product(range(G),repeat=2):
        u=(Q(d*x-b*y,g)%1,Q(a*y-c*x,g)%1)
        seen.add(u)
        if len(seen)==G:return sorted(seen)
    assert False
checks=0;aliases=0;worst=0.
for N,m in [(11,2),(17,3)]:
    A=np.linalg.matrix_power(T,m);B=A-np.eye(2,dtype=int)
    chars=grid(m);delta=len(chars)
    for start in [(-N//2+1,0),(0,1),(4,-4),(1,3)]:
        start=centered(start,N)
        paths=path_coeff(start,m,N)
        coeff=defaultdict(complex)
        for (dp,v),w in paths.items():
            k=np.array(start)-np.array(dp)
            num=np.array(v)+k+B@np.array(start)
            assert np.all(num%N==0);b=tuple(num//N)
            labels=tuple((u[0]*b[0]+u[1]*b[1])%1 for u in chars)
            coeff[dp,labels]+=w;aliases+=1
        for idx,u in enumerate(chars):
            z=np.array([float(v/N) for v in u])
            actual=direct(start,z,m,N)
            rec=defaultdict(complex)
            for (dp,key),w in coeff.items():
                rec[dp]+=w*np.exp(2j*np.pi*float(key[idx]))
            for dp in set(actual)|set(rec):
                worst=max(worst,abs(actual.get(dp,0)-rec.get(dp,0)));checks+=1
            if idx%29==0:
                shifted=direct(start,z+np.array([3,-2])/N,m,N)
                for dp in set(actual)|set(shifted):
                    assert abs(actual.get(dp,0)-shifted.get(dp,0))<1e-9
        half=direct(start,np.array([.5,0.]),m,N)
        zero=direct(start,np.zeros(2),m,N)
        odd=defaultdict(complex)
        for (dp,v),w in paths.items():
            k=np.array(start)-np.array(dp)
            b=(np.array(v)+k+B@np.array(start))//N
            if b[0]%2:odd[dp]+=w
        assert max(abs(2*odd[dp]-zero.get(dp,0)+half.get(dp,0))
                   for dp in set(zero)|set(half)|set(odd))<1e-9
assert worst<1e-9
print("Anchored full Fourier inversion, deck-lift invariance, actual half odd",checks,aliases,worst)
for N,m in ((11,2),(17,3),(23,4)):
    A=np.linalg.matrix_power(T,m);B=A-np.eye(2,dtype=int)
    for start in ((1,2),(-3,4),(5,-1),(0,1)):
        start=centered(start,N)
        # Exact physical b parity grouped via the complete unfolded innovation.
        projected=defaultdict(complex)
        for (dp,v),w in path_coeff(start,m,N).items():
            b=(np.array(v)+np.array(start)-np.array(dp)+B@np.array(start))
            assert np.all(b%N==0)
            projected[dp,tuple((b//N)%2)]+=w
        # The finite parity memory lift increments only the true edge wrap.
        lifted={(start,(0,0)):1+0j}
        for j in range(m):
            nl=defaultdict(complex)
            for (d,g),w in lifted.items():
                td,C=raw(d,N)
                for u,v in C.items():
                    dp=centered(np.array(td)+np.array(u),N)
                    q=(np.array(td)+np.array(u)-np.array(dp))//N
                    nl[dp,tuple((np.array(g)+q)%2)]+=w*v
            lifted=nl
        assert max(abs(projected[k]-lifted.get(k,0)) for k in set(projected)|set(lifted))<1e-10
        # Walsh diagonalization: each projected column equals the actual
        # half-translation gauge in every one of the four characters.
        for yi in product(range(2),repeat=2):
            z=np.array(yi)/2
            D1=direct(start,z,m,N)
            wsum=defaultdict(complex)
            for (dp,g),v in lifted.items():
                wsum[dp]+=v*(-1 if sum(a*b for a,b in zip(g,yi))%2 else 1)
            assert max(abs(D1.get(k,0)-wsum[k]) for k in set(D1)|set(wsum))<1e-9
print("Exact finite parity-memory lift and all four Walsh blocks passed.")
# For the robust actual one-step sign mask, use native cat and sufficiently
# large N but only a toy small cut matrix.
for N in (41,101,251):
    count=0;eps=0.
    for d in product(range((N+3)//4,3*N//10+1),range(0,N//20+1)):
        td,E=raw(d,N)
        for u,w in E.items():
            dp=centered(np.array(td)+np.array(u),N)
            qq=(np.array(td)+np.array(u)-np.array(dp))//N
            assert tuple(qq)==(1,1)
            phase=np.exp(1j*np.pi*(d[0]-dp[0]+u[0]))
            eps=max(eps,abs(phase+1))
        count+=1
    assert count>=N*N/1000
    print("Robust wrap-sign column set",N,count,eps)
# Consecutive powers inequality in operator, normalized S2 and normalized S1.
rng=np.random.default_rng(4131703)
def unitary(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z)
    return q@np.diag(np.exp(-1j*np.angle(np.diag(r))))
for n in (3,7,11):
    A=unitary(n);B=unitary(n)
    for m in (1,3,7,18,31):
        P=np.linalg.matrix_power(A,m);Q0=np.linalg.matrix_power(B,m)
        PP=A@P;QQ=B@Q0
        for norm in (lambda x:np.linalg.norm(x,ord=2),
                     lambda x:np.linalg.norm(x)/math.sqrt(n),
                     lambda x:np.linalg.svd(x,compute_uv=False).sum()/n):
            assert norm(A-B)<=norm(P-Q0)+norm(PP-QQ)+1e-10
print("All unshadowed-odd operator finite structural checks passed.")
