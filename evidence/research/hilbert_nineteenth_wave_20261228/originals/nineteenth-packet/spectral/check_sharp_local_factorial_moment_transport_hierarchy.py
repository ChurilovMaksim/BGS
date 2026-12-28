if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

from fractions import Fraction as F
from collections import defaultdict
from math import prod
import numpy as np
rng=np.random.default_rng(20261228)

# Exact general rational thresholds, interpolation exponents, good-good cap
# and feasible exponents in every failed finite-p or uniform-cap regime.
threshold=sharp=0
for s in (F(1),F(3,2),F(2),F(5,2),F(3),F(5),F(10)):
    for k in range(2,9):
        for p in (F(1),F(3,2),F(2),F(5,2),F(3),F(4),F(7),F(20),F(100)):
            valid=k<s+1 and p*(s+1-k)>=k*(s-1)+1
            if p>1:
                D=p*(s+1)-1
                aa=F(s*k,D);bb=F(k*(p-1),D)
                assert valid==(aa+bb<=1)
            if valid:
                assert p>k and s>1
                q0=1+F((k-1)*s,s-1)
                assert p>=q0
                pc=F(k*(s-1)+1,s+1-k)
                assert (pc-q0)*(s+1-k)*(s-1)==s*(k-1)*(k-2)
            else:
                if k>s+1:
                    a=F(1,k)
                    assert F(1,k)+s*a<1
                else:
                    lo=max(F(0),F(p-k,k*(p-1))) if p>1 else F(0)
                    hi=min(F(1,k),F(k-1,k*s))
                    assert lo<hi
                    a=(lo+hi)/2
                    assert F(p,k)-(p-1)*a<=1 and F(1,k)+s*a<1 and a<F(1,k)
                sharp+=1
            threshold+=1
# Exact integral occupancy and transport optimizer power inequalities for
# integer p,s; clear all exponents using denominator D=p(s+1)-1.
arrival=global_checks=0
for N in (17,41,97,205):
    for case in range(12):
        src=rng.integers(0,N,size=N);dest=src.copy()
        idx=rng.choice(N,size=min(N,case+4),replace=False);sh=rng.integers(-2*N,2*N+1,size=len(idx))
        lifts=np.zeros(N,dtype=np.int64);lifts[idx]=sh;dest=(src+lifts)%N
        c=[int(v) for v in np.bincount(src,minlength=N)]
        bad=abs(lifts)>1;data={}
        for i in np.where(bad)[0]:
            j=int(dest[i]);l=int(src[i]);v=abs(int(lifts[i]));data.setdefault(j,[]).append((l,v))
        for p in (2,3,4,6,9):
            for s in (1,2,3,5):
                D=p*(s+1)-1;SS=0;EE=0
                for j,vals in data.items():
                    xs={}
                    for l,v in vals:xs[l]=xs.get(l,0)+1
                    b=len(vals);S=sum(v**p for v in xs.values());E=sum(v**s for _,v in vals)
                    assert E>=b and S<=b**p<=E**p
                    assert b**D <= 6**D * S**s * E**(p-1)
                    assert b**(s+1)<=6**(s+1)*max(c)**s*E
                    SS+=S;EE+=E;arrival+=1
                assert SS<=sum(x**p for x in c)
                assert EE==sum(abs(int(x))**s for x in lifts[bad]);global_checks+=1

# Exact origin-averaged hard interval factorial integrals for a rational
# unfolded circle. Each point contributes its interval of origins (endpoints
# measure zero); integrate falling factorial by exact event sweep.
def falling(a,k):
    return prod(range(a-k+1,a+1)) if a>=k else 0
def moment(xs,N,L,k):
    ev=defaultdict(int);ev[F(0)]+=0;ev[F(N)]+=0
    def add(a,b):
        if a<b:ev[a]+=1;ev[b]-=1
    for x in xs:
        x=x%N;lo=(x-L)%N;hi=x
        if lo<hi:add(lo,hi)
        else:add(lo,F(N));add(F(0),hi)
    pts=sorted(ev);occ=0;val=F(0)
    for i in range(len(pts)-1):
        a,b=pts[i:i+2];occ+=ev[a]
        assert occ>=0
        val+=(b-a)*falling(occ,k)
    return val/N

cases=0;simple=0
for N in (128,512,2048,8192):
    for s,k,p,a in [(2,2,2,F(1,8)),(2,3,4,F(1,4)),(2,4,100,F(1,4)),(1,3,100,F(1,3)),(3,2,2,F(1,8)),(3,4,8,F(1,5))]:
        if k>s+1:q=max(1,int(N**F(1,k)));r=1
        else:q=max(1,int(N**a));r=max(1,int(N**F(1,k))//q)
        M=q*r;B=N-M
        back=[F(N*j,B) for j in range(B)];cluster=[F(j)+F(1,2) for j in range(q) for _ in range(r)]
        source=back+cluster;target=back+[F(1,2)]*M;L=F(1)
        assert len(source)==len(target)==N
        E=sum(abs(a-b)**s for a,b in zip(source,target))/N
        assert E==F(r,N)*sum(j**s for j in range(q))
        c=[0]*N
        for a0 in source:c[int(a0%N)]+=1
        if k>s+1:assert max(c)<=2
        bg=moment(back,N,L,k);src=moment(source,N,L,k)-bg;dst=moment(target,N,L,k)-bg
        assert 0<=src and dst>=F(falling(M,k),N)
        assert dst>=F(falling(M,k),N)*L
        cases+=1
        if N==128:
            eps=F(1,N**(k+3))
            src2=[a+i*eps/N for i,a in enumerate(source)]
            dst2=[a+i*eps/N for i,a in enumerate(target)]
            assert len(set(src2))==len(set(dst2))==N
            d1=abs(moment(src2,N,L,k)-moment(source,N,L,k))
            d2=abs(moment(dst2,N,L,k)-moment(target,N,L,k))
            assert max(d1,d2)<=2*k*N**(k-1)*eps
            simple+=1

# A smooth compact product g^⊗k, finite numerical origin quadrature;
# the all-cluster term factorizes and the source cluster spread is visible.
def symfactor(w,k):
    E=[1.0]+[0.0]*k
    for x in w:
        for i in range(k,0,-1):E[i]+=x*E[i-1]
    return E[k]*prod(range(1,k+1))
def g(z):
    if abs(z)>=1:return 0.
    return (1-z*z)**3
N=128;k=3;q=4;r=2;M=q*r;B=N-M
back=np.arange(B)*N/B;src=np.r_[back,np.repeat(np.arange(q)+.5,r)];dst=np.r_[back,np.full(M,.5)]
# pure target cluster term exact by integer factorial times numerical
# quadrature of g^k, away from circular seam using short support integral.
us=(np.arange(16000)+.5)*N/16000
emp=sum(symfactor([g(((.5-u+N/2)%N)-N/2)]*M,k) for u in us)/len(us)
zs=np.linspace(-1,1,10001);integ=np.trapz(np.array([g(z)**k for z in zs]),zs)
assert abs(emp-falling(M,k)/N*integ)<1e-5
print('exact rational eligibility / sharp-failure exponents:',threshold,sharp)
print('exact integral target power/cap and global source-energy checks:',arrival,global_checks)
print('exact hard-interval factorial collapse / simple perturbation cases:',cases,simple)
print('smooth compact product pure-cluster comparison PASS')
print('PASS: finite transport and sharpness constituents; native fixed coupling not evaluated.')
