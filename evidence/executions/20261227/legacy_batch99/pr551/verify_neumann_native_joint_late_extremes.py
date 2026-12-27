#!/usr/bin/env python3
"""Independent exact circle moments/Chernoff constants and labelled numerical Hankel diagnostic."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from math import factorial,log,exp,cos,pi,sqrt
import numpy as np
from scipy.integrate import quad
from scipy.special import j0,j1

def ck(p,msg):
    if not p:raise AssertionError(msg)

def conv(a,b,d):
    c=[F(0)]*(d+1)
    for i,x in enumerate(a):
        for j,y in enumerate(b[:d+1-i]):c[i+j]+=x*y
    return c
m=10
single=[F(1,factorial(k)**2) for k in range(m+1)]
ncheck=0
for N in (1,2,3,7,11,41,101):
    poly=[F(1)]+[F(0)]*m
    for _ in range(N):poly=conv(poly,single,m)
    moments=[poly[r]*F(factorial(r)**2,N**r) for r in range(m+1)]
    ck(moments[0]==moments[1]==1 and moments[2]==2-F(1,N),"exact moments")
    for r,a in enumerate(moments):
        ck(F(0)<=a<=factorial(r),"factorial moment bound")
        ncheck+=1
# Exact centered Chernoff parameter and series constants.
for num in range(1,101):
    eps=F(num,100);t=eps/16
    ck(t<=F(1,4) and -t*eps+8*t*t==-eps*eps/32,"Chernoff exponent")
    ck((2*t)**2/(1-2*t)<=8*t*t,"centered series bound")
    ncheck+=2
# M(v)=sum (|v|^2/4)^k/(k!)^2 and log coefficient checks to cubic in |v|^2.
b1=F(1,4);b2=F(1,64);b3=F(1,2304)
ck(b2-b1*b1/2==F(-1,64),"M log quartic")
ck(b3-b1*b2+b1**3/3==F(1,576),"M log sextic")
print(f"PASS {ncheck} exact occupation moment and Chernoff checks, log-I0 coefficients")

# Independent numerical Hankel inversion diagnostic (not a rigorous tail bound).
# F_N(R^2)=R int_0^infty J1(R t) J0(t/sqrt(N))^N dt.
errs=[]
for N in (41,1681,68921):
    J=80*N/41
    for t in (-1.,0.,1.):
        s=log(J)+t;R=sqrt(s)
        val,err=quad(lambda u:R*j1(R*u)*float(j0(u/sqrt(N)))**N,0,50,
                     epsabs=1e-12,epsrel=1e-12,limit=500)
        tail=1-val
        ratio=tail*J*exp(t)
        ck(tail>0 and abs(ratio-1)<0.4,"numerical moderate-tail sanity")
        errs.append(abs(ratio-1))
        print(f"DIAGNOSTIC N={N}, shift={t:+.0f}: tail/exp target={ratio:.9g}, quad abs err~{err:.2g}")
print(f"DIAGNOSTIC max moderate-tail relative discrepancy {max(errs):.9g}")
