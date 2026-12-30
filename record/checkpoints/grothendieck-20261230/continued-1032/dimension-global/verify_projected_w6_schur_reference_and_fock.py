#!/usr/bin/env python3
"""Finite exact Schur/Frobenius/marker-Fock and bounded numeric reference limits.
No test extrapolates the actual physical random-marker asymptotic or BGS.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from collections import defaultdict, Counter
from itertools import permutations, product, combinations
from functools import lru_cache
from math import exp, log, pi, factorial, comb, sqrt
from random import Random
import numpy as np
import sys,json

@lru_cache(None)
def partitions(n, top=None):
    if n==0: return ((),)
    if top is None:top=n
    return tuple((j,)+r for j in range(min(n,top),0,-1) for r in partitions(n-j,j))


def det(M):
    M=[list(r) for r in M];n=len(M); sign=1; out=F(1)
    for i in range(n):
        pivot=next((k for k in range(i,n) if M[k][i]),None)
        if pivot is None: return F(0)
        if pivot!=i: M[i],M[pivot]=M[pivot],M[i]; sign=-sign
        a=M[i][i];out*=a
        for k in range(i+1,n):
            v=M[k][i]/a
            if v:
                for j in range(i+1,n): M[k][j]-=v*M[i][j]
                M[k][i]=0
    return sign*out


def prod(it):
    z=1
    for a in it:z*=a
    return z


def complete(p,M):
    h=[F(1)]
    for n in range(1,M+1):h.append(sum(p[k]*h[n-k] for k in range(1,n+1))/n)
    return h


def schur(l,h):
    return det([[h[l[i]-i+j] if l[i]-i+j>=0 else F(0) for j in range(len(l))] for i in range(len(l))])


def frobenius(l):
    d=sum(k>=i+1 for i,k in enumerate(l));return (tuple(l[i]-i-1 for i in range(d)),tuple(sum(k>=i+1 for k in l)-i-1 for i in range(d)))


def reference_exact():
    gj=cb=res=rank=0
    for A,C in (([F(1,2)],[F(2,3)]),([F(1,3),F(2,5)],[F(2,3),F(3,5)]),([F(1,2),F(1,2)],[F(3,4),F(3,4)]),([F(1,3),F(2,5),F(1,2)],[F(2,3),F(3,5),F(3,4)])):
        l=len(A);M=16
        p=[F(0)]+[sum(a**j-c**j for a,c in zip(A,C)) for j in range(1,M+1)]
        h=complete(p,M);elem=complete([F(0)]+[(-1)**(j-1)*p[j] for j in range(1,M+1)],M)
        K=[[sum((-1)**k*h[i+1+k]*elem[j-k] for k in range(j+1)) for j in range(6)] for i in range(6)]
        for n in range(10):
            for la in partitions(n):
                ps,qs=frobenius(la)
                if ps and (ps[0]>=6 or qs[0]>=6):continue
                direct=schur(la,h);via=det([[K[i][j] for j in qs] for i in ps]);assert direct==via
                if len(ps)>l:assert direct==0
                gj+=1
        for N in range(1,6):
            P=5;matrix=[[int(i==j)+sum(K[p][i]*K[p][j] for p in range(P)) for j in range(N)] for i in range(N)]
            value=det(matrix)
            via=sum(det([[K[i][j] for j in col] for i in row])**2 for d in range(min(l,N,P)+1) for row in combinations(range(P),d) for col in combinations(range(N),d))
            assert value==via
            cb+=1
        assert all(det([[K[i][j] for j in col] for i in row])==0 for row in combinations(range(6),l+1) for col in combinations(range(6),l+1))
        rank+=1
        if len(set(A))==len(A) and len(set(C))==len(C):
            hi=[prod(1-c/a for c in C)/prod(1-a2/a for a2 in A if a2!=a) for a in A]
            ej=[prod(1-a/c for a in A)/prod(1-c2/c for c2 in C if c2!=c) for c in C]
            L=[[hi[i]*ej[j]/(1/A[i]-1/C[j]) for j in range(l)] for i in range(l)]
            for p0 in range(6):
                for q0 in range(6):
                    assert K[p0][q0]==sum(L[i][j]*A[i]**p0*(-C[j])**q0 for i in range(l) for j in range(l))
                    res+=1
    return gj,cb,res,rank


def reference_limit():
    tests=0;worst=0.
    for s in ([0.],[.2,-.4],[.3,.7,-.8]):
        for a,b in ((.7,1.3),(.25,1.1),(1.2,3.0)):
            alpha=b+a-2j*pi*np.array(s); gamma=b-a-2j*pi*np.array(s); l=len(s)
            H=np.array([prod(g-alpha[i] for g in gamma)/prod(alpha[j]-alpha[i] for j in range(l) if i!=j) for i in range(l)])
            E=np.array([prod(v-gamma[j] for v in alpha)/prod(gamma[i]-gamma[j] for i in range(l) if i!=j) for j in range(l)])
            L=H[:,None]*E[None,:]/(alpha[:,None]-gamma[None,:]);GA=1/(alpha.conjugate()[:,None]+alpha[None,:]);u=gamma[:,None]+gamma.conjugate()[None,:];GC=-np.expm1(-u)/u
            pred=exp(-2*a*l)*np.linalg.det(np.eye(l)+L.conj().T@GA@L@GC)
            assert abs(pred.imag)<1e-10 and 0<pred.real<=1+1e-12
            if l==1:assert abs(pred.real-(exp(-2*a)+a*a*(exp(-2*a)-exp(-2*b))/(b*b-a*a)))<1e-12
            for n in (31,127,1001):
                A=np.exp(-alpha/n);C=np.exp(-gamma/n)
                h=np.array([prod(1-c/A[i] for c in C)/prod(1-A[j]/A[i] for j in range(l) if j!=i) for i in range(l)])
                e=np.array([prod(1-a0/C[j] for a0 in A)/prod(1-C[i]/C[j] for i in range(l) if i!=j) for j in range(l)])
                T=h[:,None]*e[None,:]/(1/A[:,None]-1/C[None,:]);GA_N=1/(1-A.conjugate()[:,None]*A[None,:]);v=C[:,None]*C.conjugate()[None,:];GC_N=(1-v**n)/(1-v)
                value=exp(-2*a*l)*np.linalg.det(np.eye(l)+T.conj().T@GA_N@T@GC_N)
                assert abs(value.imag)<1e-8 and 0<value.real<=1+1e-8
                worst=max(worst,abs(value-pred)*n)
                assert abs(value-pred)<min(1.0,20/n)
                tests+=1
    return tests,worst


def maya(la,B=50):
    return {la[i-1]-i if i<=len(la) else -i for i in range(1,B+1)}


def unmaya(S):
    q=sorted(S,reverse=True)
    out=tuple(z+i for i,z in enumerate(q,1) if z+i>0)
    assert tuple(sorted(out,reverse=True))==out
    return out


def removals(la,m):
    S=maya(la);out=[]
    for x in S:
        if x-m>=-50 and x-m not in S:
            mu=unmaya((S-{x})|{x-m});sign=(-1)**sum(x-m<y<x for y in S)
            assert sum(mu)==sum(la)-m
            out.append((mu,sign,x,x-m))
    return out


def fock_bounds():
    rowcol=boundary=cross=0
    H=17
    parts=[la for n in range(H+1) for la in partitions(n)]
    for l in (1,2,3):
        source=[la for la in parts if len(frobenius(la)[0])<=l]
        for la in source:
            S=maya(la);totcross=0
            for m in range(1,min(9,sum(la))+1):
                out=removals(la,m);same=[u for u in out if u[2]<0 or u[3]>=0];c=[u for u in out if u[2]>=0>u[3]]
                assert len(same)<=2*l and len(out)<=2*l
                totcross+=len(c)
                for N in range(m+1,19):
                    if len(la)>N:
                        ways=[mu for mu,sg,x,y in out if len(mu)<=N]
                        assert len(ways)<=1
                        if ways: assert len(la)<=N+m
                        boundary+=1
                rowcol+=1
            assert totcross<=len(frobenius(la)[0])**2
            cross+=1
        for m in range(1,8):
            counts=Counter();same_counts=Counter()
            for la in source:
                for mu,sg,x,y in removals(la,m):
                    counts[mu]+=1
                    if x<0 or y>=0:same_counts[mu]+=1
            assert max(counts.values(),default=0)<=2*l+m and max(same_counts.values(),default=0)<=2*l
            rowcol+=len(counts)
            for N in range(m+1,16):
                cm=Counter(mu for la in source if len(la)>N for mu,sg,x,y in removals(la,m) if len(mu)<=N)
                assert max(cm.values(),default=0)<=l
                boundary+=len(cm)+1
    return rowcol,boundary,cross


def compositions(k,n):
    if n==1:yield (k,)
    else:
        for j in range(k+1):
            yield from ((j,)+r for r in compositions(k-j,n-1))

def moments_and_tilts():
    rng=Random(625);mm=tilt=repeat=0
    for n in range(1,6):
        for _ in range(12):
            w=[rng.randint(1,10) for i in range(n)];S=sum(w);w=[F(v,S) for v in w]
            for k in range(1,10):
                r=F(0);count=F(0)
                for a in compositions(k,n):
                    multi=F(factorial(k),prod(factorial(v) for v in a));prob=multi*prod(x**y for x,y in zip(w,a))
                    r+=prob/prod(factorial(v) for v in a)
                    if max(a)<=1:count+=prob
                assert 1>=r>=count>=1-comb(k,2)*max(w)
                mm+=1
    for _ in range(1100):
        k=[rng.randrange(8) for j in range(rng.randrange(1,5))];z=[F(rng.randrange(10,25),10) for j in k]
        via=sum(prod(comb(kk,r)*(zz-1)**r for kk,zz,r in zip(k,z,nu)) for nu in product(*(range(kk+1) for kk in k)))
        assert via==prod(zz**kk for kk,zz in zip(k,z));tilt+=1
    # Finite correlated Taylor: exact polynomial f(x+y) coefficient expansion,
    # rational complex independent phase law not needed for this identity.
    for _ in range(1000):
        n=rng.randrange(1,5);k=[rng.randrange(7) for j in range(n)];x=[F(rng.randint(-5,5),7) for j in k];y=[F(1,10)*v for v in x]
        direct=prod((a+b)**kk for a,b,kk in zip(x,y,k))
        via=sum(prod(comb(kk,r)*a**(kk-r)*b**r for kk,r,a,b in zip(k,nu,x,y)) for nu in product(*(range(kk+1) for kk in k)))
        assert direct==via;repeat+=1
    return mm,tilt,repeat


def main():
    if '--negative' in sys.argv:
        assert frobenius((3,2,1))[1][0]<2, 'corrupted leg cutoff (length 3 has leg 2)'
    g,c,r,k=reference_exact();n,e=reference_limit();m,b,x=fock_bounds();mm,t,rt=moments_and_tilts()
    print(json.dumps({"exact_giambelli_checks":g,"finite_cauchy_binet_checks":c,"exact_partial_fraction_checks":r,"rank_checks":k,"microscopic_reference_checks":n,"max_N_scaled_reference_error":float(e),"rank_preserving_maya_checks":m,"boundary_crossing_checks":b,"pair_annihilation_checks":x,"multinomial_moment_checks":mm,"factorial_tilt_checks":t,"correlated_taylor_checks":rt,"status":"PASS"},sort_keys=True))

if __name__=='__main__':main()
