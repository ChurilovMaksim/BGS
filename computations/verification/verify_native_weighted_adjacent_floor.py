#!/usr/bin/env python3
"""Exact independent finite tests for the moving turning point and the global scalar lower bound."""
from fractions import Fraction as Q
from functools import lru_cache
from math import ceil, comb, factorial
import json
if not __debug__: raise RuntimeError("optimized Python prohibited")
def req(p,msg):
    if not p:raise ArithmeticError(msg)
@lru_cache(None)
def exp_hi(t):
    m=ceil(3*t)+40
    a=Q(1);s=a
    for j in range(1,m+1):
        a*=t/j;s+=a
    return s+(a*t/(m+1))/(1-t/(m+2))
def seq(n,x):
    l=[Q(1),1-x]
    for j in range(1,n):l.append(((2*j+1-x)*l[-1]-j*l[-2])/(j+1))
    return l
cd=outer=wel=0
for n in range(1,26):
    for x in sorted(set([Q(0),Q(1,8*(n+1)),Q(1,4*(n+1)),Q(3,2),Q(4*n),Q(4*n)-Q(1,17),Q(4*n)+Q(1,17)]+[Q(j,2) for j in range(1,8*n+1,3)])):
        l=seq(n+1,x)
        if x>0:
            s=sum(v*v for v in l[:n+1]); a=l[n]; b=l[n+1]
            req(x*s==(n+1)**2*(b-a)**2+(n+1)*x*a*b,'exact CD')
            cd+=1
        if x<=4*n:
            req(1000*(n+1)**2*max(abs(l[n]),abs(l[n+1]))>=exp_hi(x/2),'rigorous weighted adjacent floor sample');wel+=1
        if x>=4:
            z=int(x//4)
            if z<=n:
                v=(-1)**z*l[z]
                req(v>0 and v*x*sum(Q(4**k,factorial(k)) for k in range(25))>=exp_hi(x/2),'frozen lower sanity grid');outer+=1
l=seq(2,Q(1));req(l[1]==0 and l[2]!=0,'single mode fails at its zero')
l=seq(4,Q(4));req(l[0]>0 and l[1]<0,'absolute variation cannot be replaced by positive signs before shore convention')
print(json.dumps(dict(status='PASS',scope='finite rational sampling; exp upper bounded by constructive Taylor tail',adjacent_cases=wel,cd_identities=cd,frozen_checks=outer,negative_controls=2),sort_keys=True))
