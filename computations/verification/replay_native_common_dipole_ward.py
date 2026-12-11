#!/usr/bin/env python3
"""Finite exact native gauge, unit-charge selector, and numerical range guards. Stdlib only."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import comb, prod
import json

def need(ok):
    if not ok: raise ArithmeticError('common dipole guard failed')

def check_gauge():
    count=0
    for n in (5,9,21,45,61,97,125,251):
        i2=pow(2,-1,n); i8=pow(8,-1,n)
        q=lambda x,y: -i8*(3*x*x-2*x*y+3*y*y)
        w=lambda l,k,x,y: k*(x+i2*l)+q(x+l,y)-q(x,y)
        for l,k in [(0,9),(0,-9),(1,-8),(-1,8),(1,8),(-1,-8),(0,1),(1,0)]:
            need(abs(2*k-l)<=18)
            for x,y,u in product((0,1,2,n-1),repeat=3):
                need((w(l,k,x+2*u,y+2*u)-w(l,k,x,y)-(2*k-l)*u)%n==0)
                count+=1
        for x,y in product(((0,2,n-1),(2,2,1),(1,0,1)),repeat=2):
            a=lambda x: sum(q(x[i],x[(i+1)%3]) for i in range(3))
            for u in range(n):
                xt=tuple(z+2*u for z in x);yt=tuple(z+2*u for z in y)
                need((a(xt)-a(yt)-a(x)+a(y)+2*u*(sum(x)-sum(y)))%n==0)
                count+=1
    return count

def generator(p,n):
    return next(x for x in range(1,p) if pow(x,n,p)==1 and all(pow(x,i,p)!=1 for i in range(1,n)))

def selector(n,m,q):
    # Commuting algebraic root oracle, field conjugation represented explicitly by ξ↦ξ⁻¹.
    prime=2521; en=generator(prime,n); omega=generator(prime,q); roots=[pow(omega,j,prime) for j in range(q)]
    inv=lambda x:pow(x,-1,prime)
    U=[[((3*i+4*j+i*j+1)%7)-3 for j in range(n)] for i in range(n)]
    ag=Counter()
    for x in product(range(n),repeat=m):
        ag[tuple(x.count(i) for i in range(n))]+=prod(U[x[i]][x[(i+1)%m]] for i in range(m))
    bins=Counter()
    for v,a in ag.items():
        for w,b in ag.items():
            e=[x-y for x,y in zip(v,w)]
            if all(abs(x)<=1 for x in e):bins[(sum(x==1 for x in e),sum(2*i*x for i,x in enumerate(e))%n)]+=a*b
    ns=inv(pow(q,n,prime)); trials=0
    for dv,s in [(0,0),(1,2),(n-1,-3),(2,3)]:
        lhs=0
        for roots_v in product(roots,repeat=n):
            diag=[roots_v[z]*pow(en,2*dv*z,prime)%prime for z in range(n)]
            a=sum(val*prod(pow(diag[j],v[j],prime) for j in range(n)) for v,val in ag.items())%prime
            b=sum(val*prod(pow(diag[j],-v[j],prime) for j in range(n)) for v,val in ag.items())%prime
            weight=prod(1+s*(z+inv(z)) for z in roots_v)%prime
            lhs=(lhs+a*b*weight)%prime
        rhs=sum(c*pow(s,2*h,prime)*pow(en,dv*d,prime) for (h,d),c in bins.items())%prime
        need(lhs*ns%prime==rhs);trials+=1
    return trials

def constants():
    # e < 2.72 elementary Taylor+geometric remainder; exp(x)<1/(1-x) for 0<x<1.
    from math import factorial
    e_hi=sum(F(1,factorial(j)) for j in range(7))+F(1,factorial(7))*F(8,7)
    need(e_hi<F(272,100));need(72*F(2,5)*e_hi<79 and 144*e_hi<392)
    # 6 N^3 < (101/100)^N for all N>=10000: initial binomial term and step.
    need(F(comb(10000,10),100**10)>6*10000**3);need(F(10001,10000)**3<F(101,100))
    need((F(101,100)*F(5,4))**20*25**2<10**5)
    need((F(101,100)*F(6,5)*5)**24<10**19)
    # On N≥5, 2 10^((.7-71/72)N) ≤ e^{-N/2}, since 2≤2^(N/5), e<2.72.
    need(2**72*F(272,100)**180 < 10**103)
    return 'exact rational checks, including the 10^60 and 10^20 ranges'

print(json.dumps({'native_gauge_equalities':check_gauge(),'finite_field_selector':[(n,m,q,selector(n,m,q)) for n,m,q in [(3,3,7),(5,2,5)]],'constant_enclosures':constants()},sort_keys=True,indent=2))
