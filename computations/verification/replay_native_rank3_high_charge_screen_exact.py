"""Finite cyclotomic residue verification of charge-selector inclusion-exclusion."""
from itertools import product
from random import Random
F=29; N=7; W=pow(2,4,F)
if pow(W,N,F)!=1 or W==1:raise ArithmeticError("root")
terms=[pow(W,i,F) for i in range(N)]
def patterns(n,k,w=(0,),t=0):
    if len(w)==n:
        if t+1==k and all(w.count(a)>1 for a in range(k)):yield w
        return
    for z in range(min(t+2,k)):yield from patterns(n,k,w+(z,),max(t,z))
def allchars(groups):
    refs={g[0] for g in groups};free=[i for g in groups for i in g if i not in refs]
    for v in product(range(N),repeat=len(free)):
        a=[0]*(len(refs)+len(free))
        for i,k in zip(free,v):a[i]=k
        for g in groups:a[g[0]]=(-sum(a[k] for k in g[1:]))%N
        yield tuple(a)
def direct(x,S,E,chars):
    return sum(terms[sum(k*a for k,a in zip(ch,x))%N] for ch in chars if all(ch[i] in S for i in E))%F
def star(x,S,E,groups):
    result=1
    for g in groups:
        root=next((i for i in g if i not in E),g[0])
        low=[i for i in g if i!=root and i in E]
        full=[i for i in g if i!=root and i not in E]
        if any(x[i]!=x[root] for i in full):return 0
        z=sum(terms[sum(a*(x[i]-x[root]) for i,a in zip(low,v))%N]
              for v in product(S,repeat=len(low))
              if root not in E or (-sum(v))%N in S)
        result=(result*z*N**len(full))%F
    return result
rng=Random(20261214); checks=0
for n in (4,5,6):
    for p in patterns(n,n-3):
        groups=[[i for i in range(n) if p[i]==k] for k in range(n-3)]
        C=list(allchars(groups))
        for K in (0,1,2):
            S=tuple(i%N for i in range(-K,K+1))
            for x in [[rng.randrange(N) for _ in range(n)] for _ in range(5)]+[[0]*n,[i%N for i in p]]:
                low=0
                for m in range(1,1<<n):
                    E={i for i in range(n) if m>>i&1}
                    expected=direct(x,S,E,C);actual=star(x,S,E,groups)
                    if actual!=expected:raise ArithmeticError((p,S,x,E,actual,expected))
                    low+=actual if len(E)%2 else -actual
                    checks+=1
                comp=sum(terms[sum(k*a for k,a in zip(ch,x))%N] for ch in C if all(a not in S for a in ch))
                if (low+comp-direct(x,S,(),C))%F:raise ArithmeticError("union")
print("exact high-charge site star replay PASS",checks,"selected intersections")
