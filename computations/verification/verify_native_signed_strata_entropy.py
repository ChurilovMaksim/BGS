#!/usr/bin/env python3
"""Exact Laguerre adjacent-sign certificates and local projector/Markov checks.
Scalar x scenarios and discrete quadrature are not an evaluation of a real
Heisenberg trace or a test of asymptotic BGS convergence."""
import sys
if sys.flags.optimize or not __debug__:raise RuntimeError('optimized Python refused')
from math import comb,factorial,isqrt
from fractions import Fraction as F
import json
def ck(q,m):
    if not q:raise ArithmeticError(m)
def lag(n,x):
    P=[F(1),1-x]
    for j in range(1,n):P.append(((2*j+1-x)*P[-1]-j*P[-2])/(j+1))
    return P
def explicit(n,x):return sum(F(comb(n,j),factorial(j))*(-x)**j for j in range(n+1))
def ceil_sqrt(x):
   q=isqrt(x.numerator//x.denominator)
   return q+int(q*q<x)
stats={}
def signs():
    poly=steps=sign=cert=upper=0
    for r in (12,21,32,55,80,127,256):
        for x in map(F,(0,1,2,3,F(1,17),F(2,7),F(5,2),F(r,20),F(r,6))):
            P=lag(r+2,x);n0=ceil_sqrt(r*(1+x));den=max(1,isqrt(int(F(n0)/(1+x))));e=F(1,den)
            M=lambda n:max(abs(P[n]),abs(P[n+1]-P[n])/e)
            for n in range(r+1):
                if n<12 or n in (r//4,r//2,r):ck(P[n]==explicit(n,x),'finite polynomial equals actual recurrence');poly+=1
                if n:
                    ck(n*(P[n]-P[n-1])==(n+1)*(P[n+1]-P[n])+x*P[n],'backward difference recurrence')
                    if n>=n0:ck(M(n-1)<=(1+4*e)*M(n),'weighted inverse on long good range');steps+=1
                    else:ck(max(abs(P[n]),abs(P[n-1]))<=(3+(x+2)/n)*max(abs(P[n]),abs(P[n+1])),'small-degree inverse')
            for q in range(max(n0,2,r//8),min(r-2,7*r//8)+1):
                n=q if abs(P[q])>=abs(P[q+1])else q+1
                ck(max(abs(P[q]),abs(P[q+1]))*(1+e)*(1+2/e)*12**n0*(1+4*e)**(q-n0)>=1,'algebraic moving-zero lower')
                if 2*n+1-x>=n:
                    v=lambda j:(-1)**j*P[j]
                    W=[v(j) for j in (q-1,q,q+1,q+2)]
                    ck(max(W)>=abs(v(n))/3 and min(W)<=-abs(v(n))/3,'true four-layer opposite signs')
                    W=[comb(r,j)*v(j)for j in (q-1,q,q+1,q+2)];lo=min(comb(r,j)for j in (q-1,q,q+1,q+2))*abs(v(n))/3
                    ck(max(W)>=lo and min(W)<=-lo,'weighted four-layer signed assertion')
                    sign+=1
                cert+=1
            if r<=32:
                E=[comb(r,q)*(-1)**q*P[q]for q in range(r+1)]
                ck(sum(E)==x**r/factorial(r),'exact residual scale')
                ub=sum(F((r*x)**j,factorial(j)**2)for j in range(r+1))
                ck(all(abs(P[q])<=ub for q in range(r+1)),'uniform positive-series upper');upper+=1
    return dict(explicit_coefficient_checks=poly,weighted_inverse_steps=steps,adjacent_lower_bounds=cert,opposite_sign_four_windows=sign,signed_total_and_uniform_uppers=upper)
def nearzero():
    out=[]
    for q in (4,8,12,16,24,32,48):
        lo=F(0);hi=F(2,q)
        ck(lag(q,lo)[q]>0>lag(q,hi)[q],'single degree exact positive root bracket')
        for _ in range(58):
            mid=(lo+hi)/2
            if lag(q,mid)[q]>0:lo=mid
            else:hi=mid
        P=lag(q+1,lo)
        ck(abs(P[q])<F(1,10**13) and abs(P[q+1])>F(1,10*q),'near-zero of one, no common near-zero')
        out.append(q)
    return dict(single_degree_exact_root_brackets=out,digits_lost_at_single_test=13)
def short_interval():
    n=0;mark=0
    for Q in range(2,16):
        # Spectrum containing many identical copies of every Qth root: exact
        # Gram on any length-Q group of consecutive powers; worst-case short prefix.
        for start in range(2*Q+1):
            for H in range(1,4*Q+1):
                V=[int(m%Q==0)for m in range(start,start+H)]
                ck(sum(V)<=(H+Q-1)//Q,'all-start projector trace cap');n+=1
                for d in (1,3,7):
                    E=sum(d*v>1 for v in V)
                    ck(E<=d*sum(V),'true fraction Markov positive input');mark+=1
    return dict(exact_all_start_Bessel_windows=n,Markov_fraction_checks=mark)
print(json.dumps(dict(scope='exact finite kernels; no claim to evaluate original Heisenberg x',adjacent=signs(),negative=nearzero(),clocks=short_interval()),sort_keys=True,indent=2))
