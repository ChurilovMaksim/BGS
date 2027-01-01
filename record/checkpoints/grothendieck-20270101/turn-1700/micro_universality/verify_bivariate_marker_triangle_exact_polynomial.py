#!/usr/bin/env python3
"""Exact coefficientwise finite marker polynomial tests; not analytic/native proof."""
from collections import defaultdict
from itertools import product
import json

def add(out,m,r,s,c):
    out[m][r,s]+=c

def clean(out):
    return [{k:v for k,v in d.items() if v} for d in out]

def raw(N,p,A,B,M,swap=True):
    out=[defaultdict(int) for _ in range(M+1)]
    def emit(m,r,s,c):
        if r+s<=N and m<=M:add(out,m,r,s,c)
        if r+s<N and m+N-r-s<=M:
            a,b=(N-s,N-r) if swap else (N-r,N-s)
            add(out,m+N-r-s,a,b,c)
    emit(p,A,B,1)
    for d in range(1,max(0,M-p)+1):
        for n in range(d):
            for a,b in product(range(2),repeat=2):
                emit(p+d,A+n+a,B+n+b,(-1)**(a+b))
    return clean(out)

def formula(N,p,A,B,M):
    out=[defaultdict(int) for _ in range(M+1)]
    g=N-A-B
    if g<0:return clean(out)
    if g==0:
        for m in range(p,M+1):add(out,m,A,B,1)
        return clean(out)
    if p<=M:add(out,p,A,B,1)
    for m in range(p+1,M+1):
        for n in range(min(m-p,g)):
            for a,b in product(range(2),repeat=2):
                add(out,m,A+n+a,B+n+b,(-1)**(a+b))
    return clean(out)

cases=clocks=monomials=neq=negative=eqcases=0
for N in range(2,10):
    M=2*N+2
    for p in range(N+3):
        for A,B in product(range(p+1),repeat=2):
            lhs=raw(N,p,A,B,M,True); rhs=formula(N,p,A,B,M)
            if lhs!=rhs:raise ArithmeticError((N,p,A,B,lhs,rhs))
            cases+=1;clocks+=M+1;monomials+=sum(len(d) for d in lhs)
            if A+B==N:eqcases+=1
            if A+B>N:negative+=1
            if raw(N,p,A,B,M,False)!=rhs:neq+=1
if neq<=0:raise ArithmeticError("wrong reflection adverse never fired")
print(json.dumps({
    "status":"PASS","actual_polynomial_cases":cases,"output_clock_dictionary_checks":clocks,
    "nonzero_monomials_checked":monomials,"equality_shell_cases":eqcases,
    "outside_triangle_cases":negative,"wrong_unswapped_reflection_detected_cases":neq,
    "scope":"Exact bivariate polynomial coefficient comparison, hence arbitrary marker evaluations and derivatives algebraically at these finite inputs; does not formalize infinite limits, physical class, or actual native universality."
},sort_keys=True,indent=2))
