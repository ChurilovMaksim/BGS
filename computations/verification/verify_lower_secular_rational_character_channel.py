#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Exact Gaussian-rational checks of actual lower normalized ratio channel
against Weyl alternants, plus rational CUE second-moment integrals.
Finite checks do not certify the universal-character external theorem."""
from fractions import Fraction as Q
from itertools import product,combinations
from math import comb
import random,json
Z=(Q(0),Q(0)); I=(Q(1),Q(0))
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def neg(a):return(-a[0],-a[1])
def mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return(a[0],-a[1])
def scale(a,s):return(a[0]*s,a[1]*s)
def div(a,b):
    n=b[0]*b[0]+b[1]*b[1];assert n
    return scale(mul(a,conj(b)),1/n)
def total(seq):
    s=Z
    for a in seq:s=add(s,a)
    return s
def power(z,n):
    if n<0:return power(conj(z),-n)
    a=I
    while n:
        if n&1:a=mul(a,z)
        z=mul(z,z);n//=2
    return a
def root(t):return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def determinant(M):
    A=[list(a)for a in M];n=len(A);out=I
    for i in range(n):
        p=next((k for k in range(i,n)if A[k][i]!=Z),None)
        if p is None:return Z
        if p!=i:A[i],A[p]=A[p],A[i];out=neg(out)
        a=A[i][i];out=mul(out,a)
        for k in range(i+1,n):
            b=div(A[k][i],a)
            for j in range(i+1,n):A[k][j]=add(A[k][j],neg(mul(b,A[i][j])))
            A[k][i]=Z
    return out

def char_checks():
    rng=random.Random(310629);case=0;checks=0
    for N in range(2,8):
        for _ in range(4):
            nodes=list({root(Q(rng.randint(-12,12),rng.randint(1,11)))for i in range(5*N)})[:N]
            assert len(nodes)==N and all(mul(z,conj(z))==I for z in nodes)
            Pmax=2*N+1;c=[I]
            for z in nodes:c=[add(c[i]if i<len(c)else Z,neg(mul(z,c[i-1]))if i else Z)for i in range(len(c)+1)]
            h=[I]
            for p in range(1,Pmax+1):h.append(neg(total(mul(c[j],h[p-j])for j in range(1,min(p,N)+1))))
            F=[[mul(c[j],h[p-j])for j in range(min(p,N)+1)]for p in range(Pmax+1)]
            G=[[total(F[p][:r+1])for r in range(min(p,N))]for p in range(Pmax+1)]
            def diag(v,L):return total(mul(v[r],conj(v[L-r]))for r in range(len(v))if 0<=L-r<len(v))
            powtab={j:[power(z,j)for z in nodes]for j in range(-Pmax,N+Pmax)}
            def alt(exps):return determinant([[powtab[j][i]for j in exps]for i in range(N)])
            den=alt(list(range(N-1,-1,-1)));assert den!=Z
            for p in range(1,Pmax+1):
                for L in range(N-1):
                    # exact lower P channel = G-xZ/(1-xt)^2
                    target=add(diag(G[p],L),neg(total(scale(diag(F[p-1-j],L-j),Q(j+1))for j in range(min(L,p-1)+1))))
                    terms=[]
                    for r in range(p):
                        s=L-r
                        if not 0<=s<p:continue
                        sig=[p-r]+[1]*r+[0]*(N-r-s-2)+[-1]*s+[-(p-s)]
                        assert len(sig)==N
                        terms.append(div(alt([sig[i]+N-1-i for i in range(N)]),den))
                    assert target==scale(total(terms),(-1)**L)
                    checks+=1
            case+=1
    return case,checks

def signatures():
    checked=0
    for N in [3,5,7,10,20,30]:
        seen=set()
        for p in range(1,2*N+1):
            for L in range(N-1):
                n=max(0,min(L,p-1)-max(0,L-p+1)+1);m=0
                for r in range(p):
                    s=L-r
                    if not 0<=s<p:continue
                    sig=tuple([p-r]+[1]*r+[0]*(N-r-s-2)+[-1]*s+[-(p-s)])
                    assert len(sig)==N and sum(sig)==0 and any(sig) and sig not in seen
                    seen.add(sig);m+=1;checked+=1
                assert m==n
    return checked

# Bivariate rational polynomials keyed by (t-power,l-power).
def padd(a,b):
    c=dict(a)
    for k,v in b.items():c[k]=c.get(k,Q(0))+v
    return {k:v for k,v in c.items()if v}
def pscale(a,r):return{k:v*r for k,v in a.items()if v*r}
def pmul(a,b):
    c={}
    for (i,j),v in a.items():
        for (u,w),z in b.items():c[i+u,j+w]=c.get((i+u,j+w),Q(0))+v*z
    return {k:v for k,v in c.items()if v}
T={(1,0):Q(1)};ZL={(0,1):Q(1)}; ONE={(0,0):Q(1)}
def tent(poly,mid):
    if Q(5,4)<mid<Q(3,2):g=padd(pscale(poly,4),pscale(ONE,-5))
    elif Q(3,2)<mid<Q(7,4):g=padd(pscale(ONE,7),pscale(poly,-4))
    else:return {}
    return pscale(pmul(g,g),16)
def lineval(line,t):return line[0]*t+line[1]
def integ(poly,L,R,lo,hi):
    n=Q(0)
    for (i,j),v in poly.items():
        k=j+1
        for m in range(k+1):
            c=comb(k,m)*(R[0]**m*R[1]**(k-m)-L[0]**m*L[1]**(k-m))
            n+=v*c*Q(1,k)*Q(hi**(i+m+1)-lo**(i+m+1),i+m+1)
    return n

def integrals():
    lines=[(0,Q(0)),(0,Q(1)),(1,Q(0)),(2,Q(0)),(1,Q(-1,4)),(1,Q(-1,2)),(1,Q(-3,4))]
    breaks={Q(1,4),Q(7,4),Q(5,4),Q(3,2)}
    for L,R in combinations(lines,2):
        if L[0]==R[0]:continue
        t=Q(R[1]-L[1],L[0]-R[0])
        if Q(1,4)<t<Q(7,4):breaks.add(t)
    B=sorted(breaks);var=Q(0);hs=Q(0);cells=0
    for lo,hi in zip(B,B[1:]):
        t=(lo+hi)/2
        lines0=sorted(set(z for z in lines if 0<=lineval(z,t)<=1),key=lambda z:lineval(z,t))
        for L,R in zip(lines0,lines0[1:]):
            l=(lineval(L,t)+lineval(R,t))/2
            b=ZL if l<t else padd(pscale(T,2),pscale(ZL,-1)) if l<2*t else {}
            if not b:continue
            hs+=integ(b,L,R,lo,hi)
            w=padd(tent(T,t),pscale(tent(padd(padd(T,ONE),pscale(ZL,-1)),t+1-l),-1))
            if w:var+=integ(pmul(b,pmul(w,w)),L,R,lo,hi);cells+=1
    assert hs==Q(119,192)
    assert var==Q(2008,105) and cells==12
    return cells,str(hs),str(var)

c,d=char_checks();e=signatures();f,hs,var=integrals()
print(json.dumps({'exact_character_cases':c,'exact_lower_channel_weyl_alternant_checks':d,'distinct_highest_weight_checks':e,'variance_polynomial_cells':f,'hs_limit':hs,'variance_limit':var},sort_keys=True))
