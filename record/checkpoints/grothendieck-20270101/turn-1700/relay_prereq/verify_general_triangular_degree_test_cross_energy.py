#!/usr/bin/env python3
"""Finite exact tests of exact projection, separable marker bounds and sum/difference shell counts.
Analytic phase-cap/geometry and asymptotic coefficient estimates are not tested here.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
import json
import random


def require(c, label):
    if not c:
        raise RuntimeError(label)


def inc(f):
    return [b-a for a,b in zip(f,f[1:])]


def raw_projected_coeffs(N,p,A,B,M):
    # Literal R coefficients then original triangular operation. No simplified kernel here.
    out=[defaultdict(int) for _ in range(M+1)]
    def push(m,a,b,sign):
        if m>M: return
        gap=N-a-b
        if gap>=0: out[m][a,b]+=sign
        if gap>0 and m+gap<=M: out[m+gap][N-b,N-a]+=sign
    push(p,A,B,1)
    for t in range(1,M-p+1):
        for n in range(t):
            for al,be in product((0,1), repeat=2):
                push(p+t,A+n+al,B+n+be,(-1)**(al+be))
    return [{k:v for k,v in row.items() if v} for row in out]


def response(N,p,A,B,M,f,h):
    g=N-A-B
    if g<0: return [F(0)]*(M+1)
    if g==0: return [f[A]*h[B] if m>=p else F(0) for m in range(M+1)]
    df,dh=inc(f),inc(h)
    return [(f[A]*h[B] if m==p else F(0))+sum((df[A+n]*dh[B+n] for n in range(max(0,min(m-p,g)))),F(0)) for m in range(M+1)]


def test_raw_and_norm(rng):
    counts=Counter()
    for N in range(1,13):
        M=2*N+2
        for _ in range(12):
            A,B=rng.randrange(N+1),rng.randrange(N+1)
            p=rng.randrange(max(A,B),M+1)
            coeffs=raw_projected_coeffs(N,p,A,B,M)
            require(all(0<=a<=N and 0<=b<=N for row in coeffs for a,b in row),'physical numerator range')
            for typ in range(4):
                if typ==0:
                    f=[F(rng.randint(-9,9),rng.randint(1,5)) for _ in range(N+1)]
                    h=[F(rng.randint(-9,9),rng.randint(1,5)) for _ in range(N+1)]
                elif typ==1:
                    r,s=rng.choice([0,1,N,3*N+2]),rng.choice([0,2,N,4*N+3])
                    f=[F(i,N)**r for i in range(N+1)]
                    h=[F(i,N)**s for i in range(N+1)]
                elif typ==2:
                    j,jj=rng.randrange(N),rng.randrange(N)
                    f=[F(i<=j) for i in range(N+1)]
                    h=[F(i<=jj) for i in range(N+1)]
                else:
                    z,w=F(rng.randrange(-6,7),7),F(rng.randrange(-6,7),7)
                    f=[z**i for i in range(N+1)]
                    h=[w**i for i in range(N+1)]
                raw=[sum((c*f[a]*h[b] for (a,b),c in row.items()),F(0)) for row in coeffs]
                exact=response(N,p,A,B,M,f,h)
                require(raw==exact,'direct/reflected marker response')
                counts['exact_raw_clock_values']+=len(raw)
                df,dh=inc(f),inc(h)
                U=max(map(abs,f))*max(map(abs,h))
                Lf,Lh=max(map(abs,df)),max(map(abs,dh))
                Vf,Vh=sum(map(abs,df)),sum(map(abs,dh))
                g=N-A-B
                cap=(U+(M+1)*min(Lf*Vh,Lh*Vf) if g>0 else (M+1)*U if g==0 else 0)
                require(sum(map(abs,raw))<=cap,'separable l1 norm')
                counts['grid_norm_cases']+=1
                if typ==1:
                    cap=(1+(M+1)*min(F(1),F(r,N),F(s,N)) if g>0 else M+1 if g==0 else 0)
                    require(sum(map(abs,raw))<=cap,'arbitrary growing Euler orders')
                    counts['Euler_cases']+=1
                if typ==2 and g>0 and A-B!=j-jj:
                    require(all(x==0 for m,x in enumerate(raw) if m!=p),'difference shell necessity')
                    counts['threshold_nonmatching_cases']+=1
    for N in [4,8,16,24]:
        j=N//2
        f=[F(i<=j) for i in range(N+1)]
        v=response(N,0,0,0,N,f,f)
        require(sum(map(abs,v))==N-j+1,'same jump plateau')
        counts['same_jump_adverse']+=1
    return counts


def compositions_le(M,k):
    if k==0:
        yield ()
    else:
        for a in range(1,M-k+2):
            for b in compositions_le(M-a,k-1):
                yield (a,)+b


def test_shell_counts(rng):
    from math import comb
    counts=Counter()
    for M in range(3,14):
        for k in range(2,min(5,M)+1):
            comp=list(compositions_le(M,k))
            require(len(comp)==comb(M,k),'unconstrained count')
            counts['unconstrained_count_cases']+=1
            for vals in [(0,1,2),(-1,0,1)]:
                for _ in range(8):
                    c=tuple(rng.choice(vals) for _ in range(k))
                    if not any(c): continue
                    cnt=Counter(sum(ci*di for ci,di in zip(c,d)) for d in comp)
                    for v in cnt.values():
                        require(v<=comb(M,k-1),'one determined duration')
                        counts['sum_or_difference_shell_cases']+=1
    return counts


def test_signed_difference_convolution(rng):
    # Abstract exact finite convolution bound, opposite signs allowed in shell indices.
    counts=Counter()
    for _ in range(100):
        h={i:F(rng.randrange(1,6),1000) for i in range(-4,5)}
        base=sum(h.values()); sup=max(v for i,v in h.items() if i)
        cur={0:F(1)}
        for k in range(1,6):
            dst=defaultdict(F)
            for a,x in cur.items():
                for b,y in h.items(): dst[a+b]+=x*y
            require(sum(dst.values())==base**k,'l1 convolution')
            for d,x in dst.items():
                if d:
                    require(x<=k*sup*base**(k-1),'one nonzero signed difference factor')
                    counts['signed_difference_shell_cases']+=1
            cur=dst
    # Cross-energy upper bound by max increment times total variation, exact exp surrogate 1/2^|i-j|.
    for N in range(2,31):
        a=[F(rng.randrange(10),100) for _ in range(N)]
        b=[F(rng.randrange(10),100) for _ in range(N)]
        energy=sum((a[i]*b[j]*F(1,2**abs(i-j)) for i in range(N) for j in range(N)),F(0))
        require(energy<=3*min(max(a)*sum(b),max(b)*sum(a)),'cross-energy convolution norm')
        counts['cross_energy_cases']+=1
    return counts


def main():
    rng=random.Random(20270101)
    c=test_raw_and_norm(rng)+test_shell_counts(rng)+test_signed_difference_convolution(rng)
    print(json.dumps({'status':'PASS','counts':dict(sorted(c.items())),'scope':'finite exact algebra only; no physical phase-cap or asymptotic proof'},sort_keys=True,indent=2))


if __name__=='__main__':
    main()
