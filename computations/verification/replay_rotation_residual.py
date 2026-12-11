#!/usr/bin/env python3
"""Independent exact event geometry for Ward rotation residual anti-concentration."""
from collections import defaultdict
from itertools import product

def verify(q):
    if not q: raise ArithmeticError('rotation residual anti-concentration guard')
def coeff(m,k,i):
    c=defaultdict(int)
    for off,w in ((-1,1),(0,-6),(1,1)):
        c[(i+off)%m]+=w
        c[(i+off+k)%m]-=w
    return dict(c)
cases=0;worst=0
for m in range(5,115):
    for k in range(1,m):
        a=coeff(m,k,0)
        verify(any(a[j%m]==1 for j in (-1,1)))
        sup={j%m for j in range(-2,3)}|{(j+k)%m for j in range(-1,2)}
        ds={(u-v)%m for u in sup for v in sup}
        verify(len(ds)<=23)
        remain=set(range(m));chosen=[]
        while remain:
            t=min(remain);chosen.append(t)
            remain.difference_update({(d+t)%m for d in ds})
        verify(23*len(chosen)>=m)
        verify(len({(d+t)%m for t in chosen for d in sup})==len(chosen)*len(sup))
        cases+=1;worst=max(worst,len(ds))
print(cases,worst)

for N,m in ((5,5),(5,6),(7,5)):
    for k in range(1,m):
        a=coeff(m,k,0)
        cnt=sum(sum(x[j]*v for j,v in a.items())%N==0 for x in product(range(N),repeat=m))
        verify(cnt==N**(m-1))
    print(N,m,m-1,N**(m-1))
