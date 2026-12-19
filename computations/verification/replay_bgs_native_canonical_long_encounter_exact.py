"""Finite exact union/overlap inequality and cyclic kernel counts."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def need(ok):
    if not ok:
        raise ArithmeticError("long-encounter union check")
ncase=0
for h in product((F(0),F(1,4),F(1,2),F(3,4),F(1)),repeat=5):
    miss=F(1)
    for x in h:
        miss*=1-x
    gap=sum(h)-1+miss
    need(0<=gap<=sum(h[i]*h[j] for i in range(len(h)) for j in range(i+1,len(h))))
    ncase+=1
def act(v,n):
    x,y=v
    return ((3*x-4*y)%n,(-2*x+3*y)%n)
for n in (3,5,7,9,11):
    for v in product(range(n),repeat=2):
        vs=[v]
        for j in range(24):
            vs.append(act(vs[-1],n))
        for m in range(2,13):
            for d in range(1,m):
                need((vs[m]==v and vs[d]==v)==(vs[gcd(m,d)]==v))
print(f'exact Bonferroni checks: {ncase}; finite cyclic gcd fibre conditions passed')
