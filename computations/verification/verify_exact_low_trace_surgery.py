#!/usr/bin/env python3
"""Finite replay of exact low-trace surgery algebra, high-precision nonlinear fits and dimer energy."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from collections import defaultdict
from random import Random
import sys
import mpmath as mp
mp.mp.dps=95

def exact_algebra(mutate=False):
    pairs=ordered=laurent=0
    for z in range(-4,5):
        for w in range(-4,5):
            for l in range(1,21):
                P=z**l+w**l+2*sum(z**(l-a)*w**a for a in range(1,l))
                assert (z-w)*P==(z**l-w**l)*(z+w)
                if z==w: assert P==2*l*z**l
                pairs+=1
    rng=Random(494)
    for n in range(3,18):
        for _ in range(12):
            z=[rng.randrange(-5,6) for i in range(n)]
            p=[sum(x**l for x in z) for l in range(16)]
            for l in range(1,16):
                lhs=sum(x**l+y**l+2*sum(x**(l-a)*y**a for a in range(1,l)) for i,x in enumerate(z) for j,y in enumerate(z) if i!=j)
                rhs=2*(n-l)*p[l]+2*sum(p[a]*p[l-a] for a in range(1,l))
                assert lhs==rhs+int(mutate),'ordered-pair cotangent / deliberate mutation'
                ordered+=1
    # Finite Laurent coefficient support and Haar square norm; the polynomial here
    # equals 2pi*i times u before empirical centering.
    for H in range(1,25):
        v=[F(rng.randrange(-7,8),rng.randrange(1,9)) for i in range(H)]
        C=defaultdict(F)
        for l,vl in enumerate(v,1):
            for a in range(l):
                C[l-1-a,a]-=vl
                C[-1-a,a-l]-=vl
        assert all(-H<=a<=H and -H<=b<=H for a,b in C)
        # Reconstruct (z-w)*Qdiv=(g(z)-g(w)) as Laurent coefficients.
        D=defaultdict(F);G=defaultdict(F)
        for (a,b),c in C.items(): D[a+1,b]+=c;D[a,b+1]-=c
        for l,vl in enumerate(v,1):
            G[-l,0]+=vl;G[0,-l]-=vl;G[l,0]-=vl;G[0,l]+=vl
        assert {k:v for k,v in D.items() if v}=={k:v for k,v in G.items() if v}
        assert sum(c*c for c in C.values())==2*sum(l*vl*vl for l,vl in enumerate(v,1))
        laurent+=1
    return pairs,ordered,laurent

def ee(x):return mp.exp(2j*mp.pi*x)
def powers(x,H):return [sum(ee(m*t) for t in x) for m in range(1,H+1)]
def make_u(x,v):
    def raw(t):return mp.re(sum((vl*ee(-l*t)-mp.conj(vl)*ee(l*t))/(2j*mp.pi) for l,vl in enumerate(v,1)))
    mean=sum(raw(t) for t in x)/len(x)
    return lambda t:raw(t)-mean,mean
def disc(x):return len(x)*mp.log(len(x))-2*sum(mp.log(abs(2*mp.sin(mp.pi*(x[i]-x[j])))) for i in range(len(x)) for j in range(i))
def fit(x,targ,H):
    N=len(x);p=powers(x,H);b=[(t-pm)/(m+1) for m,(t,pm) in enumerate(zip(targ,p))]
    v=[mp.mpc(0) for _ in range(H)]
    for it in range(300):
        u,mean=make_u(x,v);y=[t+u(t)/N for t in x]
        out=powers(y,H);g=[(tm-pm)/(m+1) for m,(tm,pm) in enumerate(zip(out,p))]
        nv=[v0+b0-g0 for v0,b0,g0 in zip(v,b,g)]
        if max(map(abs,[a-b for a,b in zip(nv,v)]))<mp.mpf('1e-82'):
            v=nv;break
        v=nv
    else: raise AssertionError('finite contraction did not converge')
    u,mean=make_u(x,v);y=[t+u(t)/N for t in x]
    assert max(map(abs,[a-b for a,b in zip(powers(y,H),targ)]))<mp.mpf('1e-79')
    assert abs(sum(y)-sum(x))<mp.mpf('1e-83')
    assert max(map(abs,v))<=2*max(map(abs,b))
    A=max([mp.mpf(1)]+list(map(abs,powers(x,2*H))));B=max(map(abs,b));W=1+A+B
    eps=sum(2*m*abs(vm) for m,vm in enumerate(v,1))/N
    linear=quadratic=exact=mp.mpf(0)
    z=[ee(a) for a in x];ux=[u(a) for a in x]
    for i in range(N):
        for j in range(i):
            d=(x[i]-x[j]+mp.mpf('.5'))%1-mp.mpf('.5')
            delta=(ux[i]-ux[j])/N
            assert abs(delta)<=eps*abs(d)+mp.mpf('1e-88')
            linear-=2*mp.pi*delta*mp.cot(mp.pi*d)
            quadratic+=4*mp.pi**2/N**2*abs(ux[i]-ux[j])**2/abs(z[i]-z[j])**2
            exact-=2*mp.log(abs(mp.sin(mp.pi*(d+delta))/mp.sin(mp.pi*d)))
    linear_formula=mp.re(mp.mpf(2)/N*sum(mp.conj(vm)*((N-m)*p[m-1]+sum(p[a-1]*p[m-a-1] for a in range(1,m))) for m,vm in enumerate(v,1)))
    assert abs(linear-linear_formula)<mp.mpf('1e-34')
    assert abs(exact-linear-quadratic)<=100*N*N*eps**3+mp.mpf('1e-33')
    assert abs(disc(y)-disc(x)-exact)<mp.mpf('1e-33')
    model=sum((abs(tm)**2-abs(pm)**2)/(l+1) for l,(tm,pm) in enumerate(zip(targ,p)))
    assert abs(exact-model)<=100*H**6*W**3/N
    # Compare against a variant forgetting the empirical mean. For nonzero mean, determinant differs.
    wrong=abs(ee(mean)-1)>mp.mpf('1e-60')
    return N*(abs(exact-model)),wrong,it+1

def numerical():
    cases=wrong=iterations=0;worst=mp.mpf(0)
    for N in [23,47,83]:
        for variant in (0,1,2):
            x=[mp.mpf(j)/N for j in range(N)]
            if variant==1:x[-1]=1-mp.mpf('1e-50') # opposite seam near collision
            if variant==2:x[1]=mp.mpf('1e-44') # same-chart near collision
            H=2 if N==23 else 3
            p=powers(x,H)
            t=[a+mp.mpc(mp.mpf(i+1)/200,-mp.mpf(i+2)/300) for i,a in enumerate(p)]
            w,b,it=fit(x,t,H)
            worst=max(worst,w);wrong+=b;cases+=1;iterations+=it
    assert wrong>=6
    return cases,wrong,iterations,mp.nstr(worst,10)

def dimer():
    runs=powcheck=0
    for a in (mp.mpf('.2'),mp.mpf('.7'),2/mp.pi*mp.asin(mp.exp(-(1-mp.euler)))):
        for K in (2,3,7,11,19,37):
            N=2*K+1;x=[mp.mpf(j)/K for j in range(K)]+[(mp.mpf(j)+a/2)/K for j in range(K)]+[mp.mpf(1)/(2*K)]
            pred=N*mp.log(N)-2*K*mp.log(K)-2*K*mp.log(abs(1-ee(a/2)))-mp.log(4)-2*mp.log(abs(-1-ee(a/2)))
            assert abs(disc(x)-pred)<mp.mpf('1e-85')
            for m,p in enumerate(powers(x,K-1),1):
                assert abs(p-ee(mp.mpf(m)/(2*K)))<mp.mpf('1e-87')
                powcheck+=1
            runs+=1
    return runs,powcheck

if __name__=='__main__':
    if '--negative-control' in sys.argv:
        exact_algebra(True);sys.exit(0) # mutation surviving means fail-open
    p,o,l=exact_algebra();d,f=dimer();n,w,it,r=numerical()
    print(f'PASS: {p} polynomial quotients; {o} exact ordered cotangent sums; {l} Laurent support/Haar norm identities; {d} odd dimer log-discriminants, {f} exact low powers to 87-digit tolerance; {n} determinant-preserving 95-digit nonlinear fits, {w} nonzero mean omission guards, {it} contraction iterations incl 1e-50 seam near collisions and 1e-44 same-chart gaps, max N-scaled finite harmonic cost discrepancy {r}. No asymptotic inference.')
