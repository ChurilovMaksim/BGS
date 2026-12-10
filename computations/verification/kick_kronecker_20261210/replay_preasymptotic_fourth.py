#!/usr/bin/env python3
"""Exact finite phase-clock arithmetic and rational fourth-moment error budgets."""

import json
from fractions import Fraction as Q
from math import gcd


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def smith_kernel(n, a, b, c, d):
    g=gcd(a,b,c,d)
    return n*n if not g else gcd(g,n)*gcd((a*d-b*c)//g,n)


def clock(n):
    states=[]
    P=(1,0,0,1)
    for k in range(1,2*n):
        a,b,c,d=P
        P=((3*a+4*c)%n,(3*b+4*d)%n,(2*a+3*c)%n,(2*b+3*d)%n)
        a,b,c,d=P
        states.append(((a-1)%n,b,c,(d-1)%n))
        if P==(1,0,0,1):
            require(3*k<=4*n,("clock order",n,k))
            return k,states
    raise ArithmeticError(("no clock period",n))


def rows():
    out=[]
    brute_checks=0
    for n in range(3,102,2):
        if n%7==0:
            continue
        p,states=clock(n)
        l=[smith_kernel(n,*M) for M in states]
        if n<=19:
            for M,size in zip(states,l):
                a,b,c,d=M
                require(sum((a*x+b*y)%n==0 and (c*x+d*y)%n==0
                            for x in range(n) for y in range(n))==size,("brute kernel",n))
                brute_checks+=1
        H=Q(sum(k*k for k in l),p)
        L=2*n*n-n
        require(H.denominator==1 and H-L>=6,("late-vs-bare excess",n,H-L))
        out.append({"N":n,"p":p,"bare_fourth_mean":int(H),"infinite_time_fourth":L,
                    "bare_excess":int(H-L)})
    return out,brute_checks


if __name__=="__main__":
    table,c=rows()
    first_window_error=2*Q(79,50)*101**5*(10**68+1)/10**80
    require(first_window_error<Q(17,500),"physical fourth mean budget")
    require((1-Q(79,2500))**4>Q(7,8),"dyadic fourth spike floor")
    print(json.dumps({"table":table,"brute_kernel_checks":c,"min_bare_excess":min(r["bare_excess"] for r in table),
                      "max_projective_period":max(r["p"] for r in table),
                      "first_window_error_upper":float(first_window_error)}))
