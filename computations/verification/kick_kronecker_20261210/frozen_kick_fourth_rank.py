#!/usr/bin/env python3
"""Exact Fourier Laurent calculation of N^-1 Tr(4000 A_N)^4, N odd >36.
No floating roots or eigenvalue rank are used for the coefficient calculation.
"""
from collections import defaultdict
from math import gcd

def check(ok,why):
    if not ok: raise ArithmeticError(why)
def add(*a):
    out=defaultdict(lambda:(0,0))
    for p in a:
        for k,(b,c) in p.items():
            B,C=out[k]; out[k]=(B+b,C+c)
    return {k:v for k,v in out.items() if v!=(0,0)}
def scl(p,v):
    return {k:(v*b,v*c) for k,(b,c) in p.items() if v*b or v*c}
def div(p,v):
    check(all(b%v==c%v==0 for b,c in p.values()),"Gaussian division")
    return {k:(b//v,c//v) for k,(b,c) in p.items()}
def mul(a,b):
    terms=defaultdict(lambda:(0,0))
    for (q,k),(u,v) in a.items():
        for (r,l),(s,t) in b.items():
            key=(q+r,k+l);A,B=terms[key]
            terms[key]=(A+u*s-v*t,B+u*t+v*s)
    return {k:v for k,v in terms.items() if v!=(0,0)}
def shifted(p,t,half=False):
    return {(q,b+t*q):(u*(-1 if half and q%2 else 1),v*(-1 if half and q%2 else 1))
            for (q,b),(u,v) in p.items()}
ONE={(0,0):(1,0)}
def C2(k): return {(k,0):(1,0),(-k,0):(1,0)}
S2={(1,0):(0,-1),(-1,0):(0,1)}
def make():
    # r4=4r, S2=2 sin, C2=2 cos, all Gaussian integer Laurent polynomials
    r4=mul(add(scl(ONE,2),scl(C2(7),-1)),add(scl(ONE,2),C2(1)))
    d=add(scl(C2(7),2000),scl(r4,100),scl(mul(r4,S2),5),scl(ONE,-400))
    def sq(p):return mul(p,p)
    def W(k):return sq(shifted(scl(r4,5),k,True))
    total=add(sq(add(sq(d),W(-1),W(1))),scl(mul(W(1),sq(add(d,shifted(d,2)))),2),
              scl(mul(W(1),W(3)),2))
    check(max(abs(q) for q,t in total)==36,"alias range")
    ct={j:z for (k,j),z in total.items() if k==0}
    check(all(t==0 and ct[-j]==(r,t) for j,(r,t) in ct.items()),"real even profile")
    return {j:r for j,(r,_) in sorted(ct.items())}

if __name__=="__main__":
    print(make())

def independent(f,base,side):
    from audit_kick_kronecker import rawa
    trials=0
    for ns,d in base.items():
        n=int(ns)
        if n<=36:continue
        for p,w in list(d.values())+[side[ns]]:
            a=rawa(n,p,w)
            a2=[[0]*n for _ in range(n)]
            for i,row in enumerate(a):
                for k,v in enumerate(row):
                    if v:
                        for j,b in enumerate(a[k]):a2[i][j]=(a2[i][j]+v*b)%p
            h=sum(a2[i][j]*a2[j][i] for i in range(n) for j in range(n))*pow(4000,4,p)*pow(n,-1,p)%p
            pred=sum(c*pow(w,2*j,p) for j,c in f.items())%p
            check(h==pred,("independent literal 2D Weyl fourth",n,p,h,pred))
            trials+=1
    return trials

if __name__=="__main__":
    import json
    from pathlib import Path
    F=make()
    check(F[32]==F[-32]==2500 and max(F)==32 and min(F)==-32,"exact extreme coefficients")
    # Odd n has phi(n)>=sqrt(n): it suffices to inspect n through 4096.
    for n in range(103,4097,2):
        if n%7:check(sum(gcd(j,n)==1 for j in range(1,n+1))>64, ("totient threshold",n))
    folder=Path(__file__).resolve().parents[3] / "evidence" / "executions" / "20261210" / "kick-kronecker"
    with open(folder/"frozen_kronecker_certificates.json") as fp:base=json.load(fp)
    with open(folder/"frozen_symmetric_certificates.json") as fp:side=json.load(fp)
    print("extreme coefficients = 2500; support endpoints ±32")
    print("distinct raw-Weyl modular fourth-rank checks:",independent(F,base,side))
