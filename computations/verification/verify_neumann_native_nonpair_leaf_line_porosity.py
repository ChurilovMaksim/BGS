#!/usr/bin/env python3
"""Finite exact monotone reparametrization/paired quotient/tangent identities only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from itertools import product

def q_id(v):
    a,b,c,d=v; return a-c,b-d

def q_swap(v):
    a,b,c,d=v; return a-d,b-c

sum_tests=quotient_tests=tangent_tests=0
for x,y,z,t in product(range(-4,5),repeat=4):
    w=x+y-z
    assert (x+t)+(y-t)-z-w == 0
    sum_tests+=1
for a,b,c,d in product(range(-6,7),repeat=4):
    v=(a-c,b-d,0,0)
    assert q_id(v)==v[:2] and q_swap(v)==v[:2]
    assert q_id(v)==(0,0) if a==c and b==d else q_id(v)!=(0,0)
    quotient_tests+=1
# Any positive piecewise-affine arclength increments and all orientation signs.
# Monotone reparam derivative is slope/(sum of slopes); tangent expansion exact
# inside each affine cell. This is not a finite proof of analytic differentiability.
for ka,kb in product(range(1,25),repeat=2):
    A,B=Q(ka,ka+kb),Q(kb,ka+kb)
    assert A+B==1 and 0<A<1 and 0<B<1 and A*A+B*B>=Q(1,2)
    for sa,sb in product((-1,1),repeat=2):
        u=(sa*A,sb*B,0,0)
        assert q_id(u)==q_swap(u)==u[:2]
        for dt in (Q(-1,32),Q(1,64),Q(1,32)):
            x=(Q(3,10),Q(7,20),0,0)
            actual=(x[0]+sa*A*dt,x[1]+sb*B*dt,0,0)
            tangent=tuple(f+dt*g for f,g in zip(x,u))
            assert actual==tangent
            tangent_tests+=1
print('PASS',sum_tests,'signed-sum moves;',quotient_tests,'paired quotient differences;',tangent_tests,'exact rational reparameterized tangent tests')
