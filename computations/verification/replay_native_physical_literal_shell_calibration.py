#!/usr/bin/env python3
"""Exact finite constant guards for TRACE-724; the physical trace uses TRACE-712."""
from fractions import Fraction as Q
from math import factorial


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


x=Q(6,7)
L=sum(x**j/factorial(j) for j in range(7))
R=L+x**7/(factorial(7)*(1-x/8))
require(Q(40,17)<L<R<Q(50,21),"strict rational exponential enclosure")
A=Q(4,7)-Q(95,2*10**6)
require(Q(21,50)*A*A>Q(137,1000),"open energy finite lower")
require(108*A*A>1,"all c positive criterion fails")
for h,b in ((2,Q(254,1000)),(8,Q(556,1000)),(64,Q(57138,100000))):
    require(A>b+(1-b)*Q(17,40)**(h//2),(h,b,"strict shell margin"))
for n in range(3,62):
    N=7**n
    T=3*N//7
    require(7*T==3*N and Q(T,N)==Q(3,7) and N>=128,(n,N,T))
print("PASS 65 exact constant and scaling controls; physical input is TRACE-712")
