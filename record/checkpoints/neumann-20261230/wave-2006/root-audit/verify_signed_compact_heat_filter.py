#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from fractions import Fraction as F
from math import comb
import json
from pathlib import Path

def need(ok, tag):
    if not ok: raise RuntimeError(tag)

def poly_mul_linear(poly,r):
    out=[F(0)]*(len(poly)+1)
    for i,c in enumerate(poly):
        out[i]-=r*c;out[i+1]+=c
    return out

def evaluate(poly,x):
    v=F(0)
    for c in reversed(poly): v=v*x+c
    return v

checks={'lower_block':0,'rational_filter':0,'binomial_remainder':0,'adverse':0,'exterior_count':0,'lagrange':0}
for N in range(3,121):
    lo=(5*N+3)//4;hi=7*N//4
    for m in range(lo,hi+1):
        n0=m-N+1; J=list(range(n0,lo)); L=len(J)
        need(L>=N//2-1 and all(n>=1 and 1<=m-n<N and m+n>=N+1 for n in J),'lower block support')
        checks['lower_block']+=1
        Jall=[n for n in range(m-N+1,m+N) if n!=m and not lo<=n<=hi]
        need(len(Jall)==2*N-1-(hi-lo+1),'whole exterior length')
        checks['exterior_count']+=1
        if N<=22:
            c=[]
            for i,n in enumerate(Jall):
                v=F(1)
                for j,k in enumerate(Jall):
                    if j!=i:v*=F(-k,n-k)
                c.append(v)
            need(sum(c)==1,'interpolation of constant')
            for k in range(1,len(Jall)):
                need(sum(v*n**k for v,n in zip(c,Jall))==0,'interpolation of positive degree')
                checks['lagrange']+=1
            need(sum(v*n**len(Jall) for v,n in zip(c,Jall))==(-1)**(len(Jall)+1)*__import__('math').prod(Jall),'first omitted monomial')
            checks['lagrange']+=2
        if 6<=N<=18:
            # Exact polynomial support and remainder at grid of x in [1-1/N,1].
            p=[F(0)]*(n0+L)
            for k in range(L):
                for j in range(k+1): p[n0+j]+=F(comb(n0+k-1,k)*comb(k,j)*(-1)**j)
            need(all(v==0 for v in p[:n0]) and len(p)-1==n0+L-1,'annihilating span')
            need(evaluate(p,F(1))==1,'at unit point')
            for z in range(13):
                y=F(z,12*N); x=1-y
                val=evaluate(p,x)
                partial=x**n0*sum(F(comb(n0+k-1,k))*y**k for k in range(L))
                need(val==partial and 0<=val<=1,'binomial truncation')
                ratio=y*F(n0+L,L+1)
                if ratio<=F(1,2):
                    need(1-val<=2*comb(n0+L-1,L)*y**L,'geometric tail')
                checks['binomial_remainder']+=1
for N in range(3,13):
    lo=(5*N+3)//4;hi=7*N//4
    for m in range(lo,hi+1):
        J=[n for n in range(m-N+1,m+N) if n!=m]
        q=F(N*N-1,N*N); roots=[q**n for n in J]
        poly=[F(1)]; normal=F(1); tv=F(1)
        for r in roots:
            poly=poly_mul_linear(poly,r);normal*=1-r;tv*=(1+r)/(1-r)
        poly=[c/normal for c in poly]
        need(evaluate(poly,F(1))==1,'mass')
        need(sum(abs(c) for c in poly)==tv,'exact total variation product')
        for r in roots:
            need(evaluate(poly,r)==0,'rate annihilation');checks['rational_filter']+=1
        need(all(c*(-1)**(len(poly)-1-i)>0 for i,c in enumerate(poly)),'alternation')
        # Wrong mass normalization, missing rate and sign-free filters must fail.
        need(evaluate([c*2 for c in poly],F(1))!=1,'adverse mass')
        wrong=[F(1)]; norm=F(1)
        for r in roots[1:]: wrong=poly_mul_linear(wrong,r); norm*=1-r
        need(evaluate([c/norm for c in wrong],roots[0])!=0,'adverse missing rate')
        need(evaluate([abs(c) for c in poly],roots[0])>0,'adverse positive')
        checks['adverse']+=3
out={'scope':'Exact finite algebra only; no analytic asymptotic formalization.', 'checks':checks,'total':sum(checks.values())}
print(json.dumps(out,sort_keys=True))
