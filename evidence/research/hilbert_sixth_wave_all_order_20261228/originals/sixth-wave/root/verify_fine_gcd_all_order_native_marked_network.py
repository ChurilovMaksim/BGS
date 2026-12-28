#!/usr/bin/env python3
"""Finite constituent checks of rank-free marked-network deletion.
Exact fine clock injection, fused determinant/zero-map checks, and finite
cyclic Fourier fixtures without two bases; not a native asymptotic simulation.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product,combinations
from collections import defaultdict,Counter
from math import gcd,lcm,sqrt,prod
import cmath
import numpy as np

I=((1,0),(0,1));L=((3,-4),(-2,3));Linv=((3,4),(2,3))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def powL(m):
    z=I
    for _ in range(abs(m)):z=mm(z,L if m>=0 else Linv)
    return z
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def combine(a,A,b,B):return tuple(tuple(a*A[i][j]+b*B[i][j] for j in range(2)) for i in range(2))
def zero_on_G(D,m):
    T=combine(1,powL(m),-1,I);d=abs(det(T));adj=((T[1][1],-T[0][1]),(-T[1][0],T[0][0]))
    return all(z%d==0 for row in mm(D,adj) for z in row)

def fine_clock_count():
    cases=nonisolated=graphs=0
    for N,s in [(8,2),(8,3),(8,4),(6,5),(5,6),(12,4)]:
      for T in (1,2,3):
        bygraph=defaultdict(set);counts=Counter()
        for ms in product(range(1,N+1),repeat=s):
            E=tuple((a,b) for a,b in combinations(range(s),2) if gcd(ms[a],ms[b])>T)
            if any(not any(j in e for e in E) for j in range(s)):continue
            remaining=set(range(s));forest=[];roots=[]
            while remaining:
                root=min(remaining);roots.append(root);remaining.remove(root);queue=[root]
                while queue:
                    i=queue.pop(0)
                    for a,b in E:
                        j=b if a==i else a if b==i else -1
                        if j in remaining:
                            remaining.remove(j);queue.append(j);forest.append((i,j))
            q=len(roots);assert q<=s//2 and len(forest)==s-q
            rs=[]
            for i,j in forest:
                g=gcd(ms[i],ms[j]);pair=(ms[j]//g,ms[i]//g)
                assert max(pair)<=N//(T+1);rs.append(pair)
            signature=(tuple(ms[i] for i in roots),tuple(rs))
            assert signature not in bygraph[E] # injects tuple for fixed graph/forest
            bygraph[E].add(signature);counts[E]+=1
            ds={i:ms[i] for i in roots};pending=list(zip(forest,rs))
            for (i,j),(n,d) in pending:
                assert ds[i]*n%d==0;ds[j]=ds[i]*n//d
            assert tuple(ds[i] for i in range(s))==ms
            nonisolated+=1
        for E,sigs in bygraph.items():
            q=len(next(iter(sigs))[0]);R=N//(T+1)
            assert len(sigs)==counts[E]<=N**q * R**(2*(s-q))
            graphs+=1
        cases+=1
    return cases,graphs,nonisolated

def fused_pair_controls():
    cases=zero=unique=0
    for m in range(4,45):
        M=abs(det(combine(1,powL(m),-1,I)))
        for a,b in product(range(-3,4),repeat=2):
            if a==0 or b==0:continue
            lags=[]
            for t in range(m):
                d=t if t<=m//2 else t-m
                D=combine(a,I,b,powL(d));orig=combine(a,I,b,powL(t));
                assert zero_on_G(combine(1,D,-1,orig),m)
                dd=abs(det(D));bound=(abs(a)**2+abs(b)**2)+abs(a*b)*abs(powL(abs(d))[0][0]+powL(abs(d))[1][1]);assert dd<=bound
                z=zero_on_G(D,m)
                if dd==0:assert d==0 and a==-b and z
                if dd!=0 and dd<M:assert not z
                if z:lags.append(t);zero+=1
                cases+=1
            if m>=8:
                assert lags==([0] if a==-b else [])
                unique+=1
    return cases,zero,unique

def rank_free_fourier():
    fixtures=[(6,[(1,0),(2,0),(1,0),(2,0)],[2,2,3,3],[[0,1],[2,3]]),
              (12,[(2,0),(1,0),(3,0),(2,0),(1,0),(3,0)],[2,2,2,3,3,3],[[0,1,2],[3,4,5]]),
              (12,[(1,0),(2,0),(3,0),(1,0),(2,0)],[2,2,3,3,3],[[0,1],[2,3,4]]),
              (8,[(2,2),(2,2),(2,2),(2,2)],[2,2,4,4],[[0,1],[2,3]])]
    total=0;worst=0.0
    for n,C,ds,comps in fixtures:
        assert all(c!=(0,0) for c in C) and all(a[0]*b[1]==a[1]*b[0] for a,b in combinations(C,2)) # rank one <r=2
        gam=list(product(range(n),repeat=2));idx={g:k for k,g in enumerate(gam)}
        for seed in range(3):
            rng=np.random.default_rng(550+seed+n)
            fs=[rng.integers(-2,3,d)+1j*rng.integers(-2,3,d) for d in ds]
            hats=np.array([[sum(f[x]*cmath.exp(-2j*cmath.pi*(g[0]*c[0]+g[1]*c[1])*x/d) for x in range(d)) for g in gam] for f,c,d in zip(fs,C,ds)])
            caps=np.max(abs(hats),axis=1);bound=1.0;remain=set(range(len(C)))
            for Ja in comps:
                outside=[j for j in range(len(C)) if j not in Ja]
                fibres=defaultdict(list)
                for g in gam:fibres[tuple((g[0]*C[j][0]+g[1]*C[j][1])%ds[j] for j in outside)].append(idx[g])
                E=[]
                for j in Ja[:2]:E.append(max(np.mean(abs(hats[j,ids])**2) for ids in fibres.values()))
                bound*=sqrt(prod(E))*prod(caps[j] for j in Ja[2:]);remain.difference_update(Ja)
            assert not remain
            mixed=float(np.mean(np.prod(abs(hats),axis=0)));assert mixed<=bound+1e-8
            if bound:worst=max(worst,mixed/bound)
            for eta in [(0,0),(1,0),(0,1),(2,2)]:
                direct=0j
                for xs in product(*(range(d) for d in ds)):
                    z=tuple(sum(C[j][i]*(n//ds[j])*xs[j] for j in range(len(C)))%n for i in range(2))
                    if z==eta:direct+=prod(fs[j][xs[j]] for j in range(len(C)))
                dual=np.mean([cmath.exp(2j*cmath.pi*(g[0]*eta[0]+g[1]*eta[1])/n)*prod(hats[:,idx[g]]) for g in gam])
                assert abs(direct-dual)<1e-7*(1+abs(direct)) and abs(direct)<=bound+1e-7*(1+abs(direct))
                total+=1
    return total,worst

if __name__=='__main__':
    print('Fine graph cases / graph types / nonisolated injection:',fine_clock_count())
    print('Two-term actual toral zero-map cases / zeros / unique lag patterns:',fused_pair_controls())
    print('Rank-deficient no-basis exact score fixtures / max product bound ratio:',rank_free_fourier())
    print('PASS: all fixed-order finite controls; no native BGS limit evaluated.')
