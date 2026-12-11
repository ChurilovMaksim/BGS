#!/usr/bin/env python3
"""Independent exact signed gain-histogram and exceptional-rank oracle."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from math import comb, prod

def verify(q):
    if not q: raise ArithmeticError('histogram identity mismatch')
def pmul(A,B):
    C=Counter()
    for x,a in A.items():
        for y,b in B.items():
            C[tuple(sorted(x+y))]+=a*b
    return {w:v for w,v in C.items() if v}
def moment(p,q):
    return {((p-q,) if p!=q else ()):1}
@lru_cache(None)
def kappa(p,q):
    R=Counter(moment(p,q))
    if p:
        for i,j in product(range(1,p+1),range(q+1)):
            if (i,j)==(p,q): continue
            w=comb(p-1,i-1)*comb(q,j)
            for x,v in pmul(kappa(i,j),moment(p-i,q-j)).items():R[x]-=w*v
    else:
        for j in range(1,q):
            w=comb(q-1,j-1)
            for x,v in pmul(kappa(0,j),moment(0,q-j)).items():R[x]-=w*v
    return {w:v for w,v in R.items() if v}
def load(xs):return sum(max(0,abs(i)-1) for i in xs)
for p,q in product(range(13),repeat=2):
    if not 0<p+q<=12:continue
    E=p+q-1-int(p>0 and q>0)
    verify(all(load(w)<=E for w in kappa(p,q)))
verify(kappa(1,1)=={():1,(-1,1):-1})
def part(n):
    if not n:
        yield ()
    else:
        for p in part(n-1):
            for j in range(1+max(p,default=-1)+1):
                yield p+(j,)
def one(N,m):
    U=[[((3*i+5*j+i*j+i*i+2)%7-3) for j in range(N)] for i in range(N)]
    def step(v):return prod(U[v[i]][v[i-1]] for i in range(m))
    def weight(x):return step(x[:m])*step(x[m:])
    sanity=Counter()
    for x in product(range(N),repeat=2*m):
        C=Counter(x[:m]);D=Counter(x[m:])
        hist=tuple(sorted(C[j]-D[j] for j in range(N) if C[j]!=D[j]))
        sanity[hist]+=weight(x)
    calc=Counter(); np=0; exc=0
    for p in part(2*m):
        k=1+max(p)
        tp=[(p[:m].count(u),p[m:].count(u)) for u in range(k)]
        E=sum(a+b-1-int(min(a,b)>0) for a,b in tp)
        pp={():1}
        for a,b in tp:
            pp=pmul(pp,kappa(a,b))
        verify(all(load(w)<=E for w in pp))
        coeff=sum(weight(tuple(u[j] for j in p)) for u in product(range(N),repeat=k))
        for w,v in pp.items():calc[w]+=v*coeff
        np+=1;exc+=E>0
    verify(all(sanity[k]==calc[k] for k in set(sanity)|set(calc)))
    print(N,m,np,exc,len(sanity),sum(abs(v) for v in sanity.values()))
for N,m in ((2,2),(3,2),(3,3),(4,3),(2,4)):
    one(N,m)
