#!/usr/bin/env python3
"""Finite diagnostics: exact weight/index census and rank repair; not asymptotic proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import comb, pi
import json, random
import numpy as np

def partitions(n, cap=None):
    if n==0: yield (); return
    cap=n if cap is None else min(n,cap)
    for i in range(cap,1-1,-1):
        for p in partitions(n-i,i): yield (i,)+p

def weyl(w):
    d=len(w); a=F(1)
    for i in range(d):
        for j in range(i+1,d):a*=F(j-i+w[i]-w[j],j-i)
    assert a.denominator==1
    return a.numerator

def zweight(l,m,d):return l+(0,)*(d-len(l)-len(m))+tuple(-i for i in m[::-1])

def pure(l,d):return weyl(zweight(l,(),d))

def weights(d,k,kind):
    if kind=='sym': seq=combinations_with_replacement(range(d),k)
    elif kind=='ext': seq=combinations(range(d),k)
    else: raise ValueError(kind)
    ans=Counter()
    for S in seq:
        w=[0]*d
        for i in S:w[i]+=1
        ans[tuple(w)]+=1
    return ans

def mixtensor(A,B):
    out=Counter()
    for a,ma in A.items():
        for b,mb in B.items():out[tuple(x-y for x,y in zip(a,b))]+=ma*mb
    return out

def negate(A):return Counter({tuple(-i for i in w):c for w,c in A.items()})
def weightcases(d):
    v=weights(d,1,'sym'); zero=(0,)*d
    adj=mixtensor(v,v);adj[zero]-=1
    cases=[('adjoint',(1,),(1,),adj)]
    for k in (2,3,4):
        for kind in ('sym','ext'):
            l=(k,) if kind=='sym' else (1,)*k
            W=weights(d,k,kind)
            cases.append((f'{kind}{k}',l,(),W))
            cases.append((f'dual{kind}{k}',(),l,negate(W)))
            if k==2:
                mixed=mixtensor(W,v);mixed.subtract(v)
                cases.append((f'mixed{kind}',l,(1,),+mixed))
                assert min(mixed.values())>=0
    return cases

def angle(v,M):return (v+M//2)%M-M//2

def weight_index(W,c,M,q):
    D=sum(W.values());d=len(c); assert q*D%d==0
    total=sum(n*angle(sum(x*y for x,y in zip(w,c)),M) for w,n in W.items())
    assert total%M==0
    return total//M

def unitary(rng,n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z)
    return q@np.diag(np.diag(r)/np.abs(np.diag(r)))

def rank(z,h=1e-8):return int(np.sum(np.linalg.svd(z,compute_uv=False)>h))
def repair(X,U,h):
    # fixtures constructed with diagonal relative units (eigh not required)
    z,v=np.linalg.eig(U.conj().T@X)
    mask=np.abs(z-1)>h
    R=U@v@np.diag(np.where(mask,z,1))@np.linalg.inv(v)
    return R,int(sum(mask))

census=0; ratio_count=0; angle_checks=0; orbit_checks=0; rank_checks=0; adverse=0
for k in range(2,8):
    for r in range(k+1):
        for l in partitions(r):
            for m in partitions(k-r):
                for d in (2*k+1, 2*k+3,4*k+1,48):
                    D=weyl(zweight(l,m,d)); P=pure(l,d)*pure(m,d)
                    rat=F(D,P); product=F(1)
                    for i,a in enumerate(l):
                        for jj,c in enumerate(m):
                            j=d-1-jj;L=j-i
                            product*=F(L*(L+a+c),(L+a)*(L+c))
                    assert rat==product and 0<rat<=1
                    assert (r-(k-r))*D%d==0
                    ratio_count+=1

rng=random.Random(301)
M=1200
for d in (9,10,11,13):
    for typ,l,m,W in weightcases(d):
        k=sum(l)+sum(m);q=sum(l)-sum(m);D=sum(W.values()); L0=q*D//d
        assert D==weyl(zweight(l,m,d)); assert q*D%d==0
        for i in range(d):assert sum(n*w[i] for w,n in W.items())==L0
        good={w:n for w,n in W.items() if w.count(1)==sum(l) and w.count(-1)==sum(m) and sum(map(abs,w))==k}
        assert len(set(good.values()))==1
        assert D-sum(good.values())<=comb(k,2)*d**(k-1)
        census+=1
        # Connected commutator a diagonal, b permutation: exact grid phases.
        for fixture in range(28):
            a=[rng.randrange(-3,4) for _ in range(d)]
            # several exceptional phases, leaving a nonzero trace anchor
            if fixture%4: a[rng.randrange(d)] += rng.choice([-450,-300,310,449])
            p=list(range(d));rng.shuffle(p)
            c=[angle(a[i]-a[p[i]],M) for i in range(d)]
            assert sum(c)%M==0
            # $R$ eigenweights outside exact good arc; q nonzero anchor lower.
            args=[(angle(sum(x*y for x,y in zip(w,c)),M),n) for w,n in W.items()]
            R=sum(n for t,n in args if abs(t)>M//120)
            actual=weight_index(W,c,M,q)
            # When most underlying indices have small lift, non-wrapping
            # complement support bound is exact and rank-cost independent of d.
            bad=[i for i,x in enumerate(c) if 4*k*abs(x)>=M]
            touched=sum(n for w,n in W.items() if any(w[i] for i in bad))
            assert touched*d<=len(bad)*k*D
            raw=F(sum(c),M)*L0;assert raw.denominator==1
            wraps=sum(n for w,n in W.items() if angle(sum(x*y for x,y in zip(w,c)),M)!=sum(x*y for x,y in zip(w,c)))
            assert wraps<=touched and abs(actual-int(raw))<=(k+2)*touched
            # Count changed-slot ordered-pairs exactly by weights for adjoint;
            # for others test random injective coupling.
            sample=80
            for _ in range(sample):
                seq=rng.sample(range(d),k+1);i,j=seq[k-1],seq[k]
                signs=[1]*sum(l)+[-1]*sum(m)
                u=sum(signs[t]*c[seq[t]] for t in range(k));v=u+signs[-1]*(c[j]-c[i])
                assert angle(v-u,M)==angle(signs[-1]*(c[j]-c[i]),M)
                if abs(angle(u,M))<=M//120 and abs(angle(v,M))<=M//120:
                    assert abs(angle(c[j]-c[i],M))<=2*(M//120)
                orbit_checks+=1
            if q==0:
                # arbitrary common scalar lift cancels for every balanced weight
                z=rng.randrange(M)
                shifted=[angle(x-z,M) for x in c]
                assert weight_index(W,shifted,M,q)==actual
            angle_checks+=1
# Exact missing-anchor adverse witness: d odd, c=(−e^(−πi/d))I and genuine
# primitive Weyl commutator can have trace-zero underlying anchor. Sym²(c)
# is near I, but its index is half a lattice spacing, not a multiple of L0.
for d in (11,21,41,81):
    W=weights(d,2,'sym'); D=comb(d+1,2); L0=d+1;M0=2*d
    c=[d-1]*d; idx=weight_index(W,c,M0,2)
    assert idx==-(d+1)//2 and abs(idx)%L0!=0
    adverse+=1
# Numerical finite rank repair: relative diagonal phases with sparse hot entries.
ng=np.random.default_rng(413)
for n in (5,8,13,21):
    for r in range(1,min(4,n)):
        for _ in range(12):
            A=unitary(ng,n);B=unitary(ng,n)
            phases=np.full(n,0.001);phases[:r]=0.22
            X=A@np.diag(np.exp(1j*phases));Y=B@np.diag(np.exp(-1j*phases))
            U,ra=repair(X,A,.01);V,rb=repair(Y,B,.01)
            assert ra==rb==r and rank(U-A)==r and rank(V-B)==r
            assert np.linalg.norm(U-X,2)<.01 and np.linalg.norm(V-Y,2)<.01
            assert rank(U@V@U.conj().T@V.conj().T-A@B@A.conj().T@B.conj().T)<=2*(ra+rb)
            assert rank(X@X-A@A,.02)<=2*r
            rank_checks+=1
print(json.dumps(dict(dimension_ratios=ratio_count,weight_census=census,angle_checks=angle_checks,swap_controls=orbit_checks,rank_repairs=rank_checks,missing_anchor_adverse=adverse,scope='finite census/wrap and rank repair only'),sort_keys=True))
