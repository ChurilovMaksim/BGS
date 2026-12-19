"""Finite exact dihedral encounter graphs and forest Gaussian summation."""
from itertools import combinations,product
from fractions import Fraction as F

def need(ok):
    if not ok:
        raise ArithmeticError("raw union graph control")

count=0
for m in range(3,8):
    for r in range(2,m+1):
        for S in combinations(range(m),r):
            E=[(t,m+(t+j)%m) for t in range(m) for j in S]
            P=list(range(2*m))
            def root(i):
                while P[i]!=i: i=P[i]
                return i
            for x,y in E: P[root(x)]=root(y)
            components={}
            for i in range(2*m):components.setdefault(root(i),[]).append(i)
            need(len(components)*r<=m)
            for V in components.values():
                need(len(V)>=2*r)
                for k in range(1,len(V)//2+1):
                    for z in combinations(V,k):
                        Z=set(z);edge=sum((a in Z)!=(b in Z) for a,b in E)
                        need(edge>=r)
            count+=1
# Exact cyclic leaf summation, arbitrary rational nonnegative d.
for n in (3,5):
    d=[F(1,1+min(j,n-j)) for j in range(n)]
    for edges,c in [(((0,1),(1,2),(2,3)),1),(((0,1),(2,3)),2)]:
        def term(x):
            z=F(1)
            for a,b in edges:z*=d[(x[a]-x[b])%n]**2
            return z
        need(sum(term(x) for x in product(range(n),repeat=4))==n**c*sum(z*z for z in d)**(4-c))
print(f'exact dihedral component cut cases: {count}; finite weighted forest summation passed')
