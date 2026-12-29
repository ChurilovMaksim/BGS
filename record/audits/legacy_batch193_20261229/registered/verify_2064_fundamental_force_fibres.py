#!/usr/bin/env python3
"""Independent exact finite-field character identities for TRACE2064, not norm/asymptotic bounds."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from collections import defaultdict
from random import Random
from math import gcd

P=2521 # prime, 2520 divisible by 3, 5, 7 and 9
assert all(P%j for j in range(2,51))

def root(N):
    z=next(z for z in range(2,P) if pow(z,N,P)==1 and all(pow(z,k,P)!=1 for k in range(1,N)))
    return [pow(z,k,P) for k in range(N)]

def L(d,N):
    m=len(d);return tuple((6*d[i]-d[i-1]-d[(i+1)%m])%N for i in range(m))

def dot(x,y):return sum(a*b for a,b in zip(x,y))

def phase_bin_tests(N,m,rng):
    es=root(N);words=list(product(range(N),repeat=m));ib=pow(-4,-1,N);i2b=pow(-8,-1,N)
    tests=0
    for i in range(m):
        # Touch exactly the two incident edges, arbitrary untouched factor.
        ap=[(rng.randrange(-7,8),rng.randrange(-7,8)) for _ in range(m)]
        am=[(rng.randrange(-7,8),rng.randrange(-7,8)) for _ in range(m)]
        def edge(a,b,k,l):return (i2b*(3*a*a-2*a*b+3*b*b)+ib*((-4*k+3*l)*a-l*b))%N
        def gen(a):return (-4*a[i][0]+3*a[i][1]-a[i-1][1])%N
        pred=(gen(ap)-gen(am))%N
        remaining=list(range(m));remaining.remove(i)
        v=[rng.randrange(N) for _ in range(m)];v[i]=0
        def val(w,A,sgn):
            c=1
            for j in range(m):
                k,l=A[j];a,b=w[j],w[(j+1)%m]
                if j==i or (j+1)%m==i:c=c*es[(sgn*edge(a,b,k,l))%N]%P
                else:c=c*(1+a+2*b)%P # arbitrary site factor, no common-shift dependence at i
            return c
        pos=[val(w,ap,1) for w in words];neg=[val(w,am,-1) for w in words];bins=[0]*N
        # A nontrivial Fourier test on all other force coordinates remains fixed under joint translation.
        for ix,x in enumerate(words):
            for iy,y in enumerate(words):
                r=L(tuple((b-a)%N for a,b in zip(x,y)),N)
                bins[r[i]]=(bins[r[i]]+pos[ix]*neg[iy]*es[dot(v,r)%N])%P
        assert all(b==0 for h,b in enumerate(bins) if h!=pred)
        tests+=N-1
    return tests

def fibre_parseval(N,m,rng):
    es=root(N);G=list(product(range(N),repeat=m));ng=len(G);K=sum(L(x,N)==(0,)*m for x in G)
    fibres=defaultdict(list)
    for x in G:fibres[L(x,N)].append(x)
    assert K<=N*N and all(len(f)==K for f in fibres.values())
    C={d:rng.randrange(P) for d in G};D={d:rng.randrange(P) for d in G}
    B={r:sum(C[d] for d in f)%P for r,f in fibres.items()};A={r:sum(D[d] for d in f)%P for r,f in fibres.items()}
    # Bilinear finite-group Parseval replaces complex conjugation by dual sign.
    acc=0
    for v in G:
        lv=L(v,N)
        bc=sum(c*es[dot(v,r)%N] for r,c in B.items())%P
        dc=sum(c*es[(-dot(v,r))%N] for r,c in A.items())%P
        assert bc==sum(c*es[dot(lv,d)%N] for d,c in C.items())%P
        acc=(acc+bc*dc)%P
    assert acc==ng*sum(B[r]*A[r] for r in B)%P
    # Partial Parseval: one fixed bad coordinate, exact transforms on other coordinates.
    for i in range(m):
        hs=range(1,N)
        VG=list(product(range(N),repeat=m-1));part=0
        for h in hs:
            bh={r:c for r,c in B.items() if r[i]==h};ah={r:c for r,c in A.items() if r[i]==h}
            for v in VG:
                vf=v[:i]+(0,)+v[i:]
                b=sum(c*es[dot(vf,r)%N] for r,c in bh.items());a=sum(c*es[-dot(vf,r)%N] for r,c in ah.items());part=(part+b*a)%P
        assert part==len(VG)*sum(B[r]*A[r] for r in B if r[i] in hs)%P
    return len(G),K

def deck(N,m,rng):
    h=gcd(4,3**m-1);v=[pow(3,m-i-1,h) for i in range(m)];checks=0
    for _ in range(1000):
        u=[(rng.randrange(-15,16),rng.randrange(-15,16)) for i in range(m)]
        H=[(-4*u[i][0]+3*u[i][1])-u[i-1][1] for i in range(m)]
        # Reverse-time convention: weights use opposite order; 3^{-1}=3 mod 4, so vanishing unchanged.
        assert dot(v,H)%h==0
        r=[(a+N//2)%N-N//2 for a in H];w=[(a-b)//N for a,b in zip(H,r)]
        assert (pow(N,-1,h)*dot(v,r)+dot(v,w))%h==0 if h>1 else True
        if not any(w):assert dot(v,r)%h==0
        checks+=1
    return checks

if __name__=='__main__':
    rng=Random(2064);cases=[(5,2),(5,3),(9,2),(7,3),(3,4)]
    print('PASS exact tested local-bin orthogonality with arbitrary other force character',sum(phase_bin_tests(N,m,rng) for N,m in cases))
    print('PASS fibre pushforward and full/partial Parseval',[(N,m,fibre_parseval(N,m,rng)) for N,m in cases])
    print('PASS deck raw wrap identity',sum(deck(N,m,rng) for N in (5,9) for m in (2,3,4,5)))
