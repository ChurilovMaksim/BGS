#!/usr/bin/env python3
"""Exact finite counts and constants for the critical-shell criterion."""
from fractions import Fraction as Q
import random


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


checks=0
rng=random.Random(64)
for N in (3,7,9,17,31,49,128):
    for trial in range(25):
        x=sorted(Q(rng.randrange(8*N),8) for _ in range(N))
        marks=sorted({Q(0),Q(N)}|set(x)|{(u-1)%N for u in x})
        mean=Q(0)
        empty=Q(0)
        exc=Q(0)
        var=Q(0)
        double=Q(0)
        for a,b in zip(marks,marks[1:]):
            u=(a+b)/2
            c=sum((y-u)%N<1 for y in x)
            mass=(b-a)/N
            mean+=c*mass
            empty+=(c==0)*mass
            exc+=max(0,c-1)*mass
            var+=(c-1)**2*mass
            double+=max(0,c-1)*max(0,c-2)*mass
        gaps=[x[j+1]-x[j] for j in range(N-1)]+[N+x[0]-x[-1]]
        require(mean==1 and empty==exc
                and exc==sum(max(0,1-g) for g in gaps)/N
                and empty==sum(max(0,g-1) for g in gaps)/N,
                ("exact repeated-gap count",N,trial))
        require(var==2*exc+double,("factorial excess",N,trial))
        checks+=5
for N in (5,8,17,32):
    for i in range(N):
        for j in range(N):
            d=min((i-j)%N,(j-i)%N)
            for a in range(8):
                for b in range(4):
                    delta=(i+Q(a,4)-j-Q(b,4))%N
                    require(min(delta,N-delta)>=max(0,d-2),
                            ("cyclic graph bin separation",N,i,j,a,b))
                    checks+=1
require(Q(10,4096-10)<Q(1,400),"interpolation")
require(Q(11,2)+Q(1+Q(42,10),Q(7,5))<10,"log kernel majorant")
require(2+200*Q(400,399)**2<204,"cell-square inequality")
require(180*(Q(1,200)+Q(204,21000))==Q(927,350)<Q(8,3),"strict benchmark")
print(f"PASS {checks+4} exact repeated-clock, cyclic-bin and threshold controls")
