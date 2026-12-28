"""Finite exact rational diagonal PSD check of the scalar-density bridge.
A positive matrix commutes with I and can be diagonalized, so this checks
the scalar algebra, not an independent proof of native matrix limits.
"""
from fractions import Fraction as F
from random import Random
from math import isqrt
r=Random(1813)
counts=0
for n in (4,9,16):
    root=isqrt(n)
    for _ in range(600):
        v=[F(r.randint(-50,50),r.randint(1,20)) for j in range(n-1)]
        v2=sum(x*x for x in v)
        # rational unit-sphere stereographic parametrization, then take absolute values
        x=[abs(2*y/(1+v2)) for y in v]+[abs((1-v2)/(1+v2))]
        assert sum(y*y for y in x)==1
        s=sum(x)/root
        assert 0<=s<=1
        scalar=F(1,root)
        d2=sum((y-scalar)**2 for y in x)
        t2=sum((y-s*scalar)**2 for y in x)
        assert d2==2*(1-s)
        assert t2==1-s*s
        assert d2<=2*t2
        l1=sum(abs(y*y-F(1,n)) for y in x)
        # exact squared bound equivalent to ||M²-I/N||_1 <= 2||M-I/√N||_2
        assert l1*l1<=4*d2
        counts+=1
print(f"PASS {counts} exact rational scalar-Pythagoras / density trace-norm inequalities")
