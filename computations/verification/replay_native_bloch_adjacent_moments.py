#!/usr/bin/env python3
"""Exact bare multiplicities, Burnside moments and rational literal perturbation guards."""
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt
import json

def need(ok,why):
    if not ok: raise ArithmeticError(why)

def power(n,m):
    def mul(a,b):
        x,y,z,t=a;j,k,l,h=b
        return ((x*j+y*l)%n,(x*k+y*h)%n,(z*j+t*l)%n,(z*k+t*h)%n)
    a=(1,0,0,1);b=(3,2,4,3)
    while m:
        if m&1:a=mul(a,b)
        b=mul(b,b);m//=2
    return a

def fixed(p,A):
    a,b,c,d=A
    return sum(((a-1)*k+b*h)%p==0 and (c*k+(d-1)*h)%p==0 for k,h in product(range(p),repeat=2))

def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def smith_fixed(n,m):
    a,b,c,d=power(n,m);a-=1;d-=1
    if not any((a,b,c,d)):return n*n
    s=gcd(gcd(a,b),gcd(c,d));t=abs(a*d-b*c)//s
    return gcd(n,s)*gcd(n,t)

def run():
    out={};cnt=0; brute=0
    for p in range(3,18000,2):
        if not prime(p):continue
        chi=1 if p%8 in (1,7) else -1
        A=power(p,p);B=power(p,p-chi)
        need((A[0]+A[3])%p==6%p and ((A[0]-1)*(A[3]-1)-A[1]*A[2])%p==(-4)%p,'Frobenius trace')
        need(B==(1,0,0,1) and smith_fixed(p,p)==1 and smith_fixed(p,p-chi)==p*p,'adjacent prime fibers')
        if p<120:need(fixed(p,A)==1 and fixed(p,B)==p*p,'direct enumerated fixed vectors');brute+=1
        cnt+=1
    out['adjacent_odd_primes']={'tested_primes_below':18000,'count':cnt,'direct_kernel_counts':2*brute,'native_T':[[3,2],[4,3]]}
    # Bare reduction can be checked without constructing exponentially many
    # compatible grid points: the true metaplectic Weyl carrier multiplier is
    # a group character on G. Enumerate *all* linear characters induced by
    # ambient (Z/n)^2, counting repetitions; by finite character extension
    # this has the same two-class frequencies as the compatible-grid formula.
    cc=0; classes=[]
    for n in (3,5,7,9,15,21):
        v=list(product(range(n),repeat=2)); order=next(m for m in range(1,8*n*n) if power(n,m)==(1,0,0,1))
        A=power(n,1)
        def move(y):return tuple(z for i in range(0,len(y),2) for z in ((3*y[i]+2*y[i+1])%n,(4*y[i]+3*y[i+1])%n))
        for h in range(1,order+1):
            a,b,c,d=power(n,h);G=[(i,j) for i,j in v if ((a-1)*i+b*j)%n==((d-1)*j+c*i)%n==0]; k=len(G)
            yes=sum(all((g[0]*i+g[1]*j)%n==0 for i,j in G) for g in v)
            need(k==smith_fixed(n,h) and yes*k==n*n,'character classes');cc+=1
        for r in ((2,3) if n<=7 else (2,)):
            remaining=set(product(range(n),repeat=2*(r-1)));norb=0
            while remaining:
                y=next(iter(remaining));norb+=1
                while y in remaining:
                    remaining.remove(y);y=move(y)
            total=sum(smith_fixed(n,m)**(r-1) for m in range(1,order+1));need(norb*order==total,'Burnside')
            classes.append({'N':n,'r':r,'cat_order':order,'ordinary_bare_mean_r':norb})
    out['odd_composite_and_Burnside']={'complete_finite_orders_character_checks':cc,'orbit_comparisons':classes}
    p=10**24; cap=F(117*p*p*(p+1),100*10**80)
    need(cap<F(2,10**8),'finite cap');need((1+cap)**4<F(10000001,10**7) and (1-cap)**4>F(9999999,10**7),'fourth interval')
    out['literal_uniform_rational_guard']={'p_ceiling':p,'sup_trace_error':str(cap),'strict_threshold':'2/10^8','clock_p_fourth_lower':'9999999/10000000','clock_p_fourth_upper':'10000001/10000000','phase_twist_scope':'all compatible twists separately at the two clocks; no infinite subsequence'}
    return out

if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
