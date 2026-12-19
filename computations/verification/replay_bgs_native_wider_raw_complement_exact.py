"""Finite exact missing-date forest count and union nesting controls."""
from itertools import product
from fractions import Fraction as F

def need(ok):
    if not ok: raise ArithmeticError("wider raw union control")
n=0
for short in product((F(0),F(1,2),F(1)),repeat=5):
    for extra in product((F(1,3),F(1)),repeat=5):
        a,b=F(1),F(1)
        for u,v in zip(short,extra):
            a*=1-u
            b*=1-u*v
        need(0<=b-a<=b)
        n+=1
# One edge-disjoint spanning-forest family on the bidirected cyclic bipartite graph.
m=7
E=({(i,i) for i in range(m)}|{(i,(i+1)%m) for i in range(m)},
   {(i,(i+2)%m) for i in range(m)}|{(i,(i+3)%m) for i in range(m)})
T=[set(a) for a in E]
for j in range(len(T)):
    T[j].remove(min(T[j]))
for bad in ({0},{1,4},{0,1,6}):
    deleted=sum(sum(i in bad for i,j in t) for t in T)
    need(deleted<=len(bad)*4)
print(f'exact nested union products: {n}; disjoint forest deletion budget passed')
