#!/usr/bin/env python3
"""Independent determinant, exact transformed grid, and original finite level counts."""
from collections import Counter
from itertools import product
P=199
def require(v,msg):
    if not v: raise RuntimeError(msg)
def Q(a,b):return (a*a-a*b-b*b)%P
def F(a,b):return ((a+61*b)%P,(a+137*b)%P)
def inv(u,v):
    b=(v-u)*pow(76,-1,P)%P
    return ((u-61*b)%P,b)
require((61+137)%P==P-1 and (61*137)%P==P-1,'factor coefficients')
require(pow(76,-1,P)*76%P==1,'determinant')
source=Counter();target=Counter();images=set()
for x in product(range(P),repeat=2):
    u,v=F(*x);require(inv(u,v)==x,'inverse grid');images.add((u,v))
    require(Q(*x)==u*v%P,'factor')
    if x!=(0,0):
        source[Q(*x)]+=1
        target[u*v%P]+=1
require(len(images)==P*P and source==target,'bijection level counts')
for q in range(1,P):
    for a in range(1,P):
        b=pow(a,-1,P)*q%P
        require(a*b%P==q,'unique product witness')
    require(source[q]==P-1,'nonzero cardinality')
require(source[0]==2*P-2,'zero cone')
print('PASS 39601-grid bijection and factorization; 198 nonzero levels with 198 points each, zero cone 396; 39204 inverse product witnesses')
