"""Finite exact neutral graph checks; no native spectral computation."""
from collections import Counter, defaultdict
from itertools import product


def need(v,what):
    if not v: raise ArithmeticError(what)


def partitions(n):
    def rec(a,m):
        if len(a)==n:
            yield tuple(a)
        else:
            for j in range(m+2):
                yield from rec(a+[j],max(m,j))
    return rec([0],0)


def data(q,A):
    f0=sum(A[i]!=A[q+i] for i in range(q))
    f1=sum(A[i]!=A[q+(i+1)%q] for i in range(q))
    return f0,f1,len(set(A))


def pure_doubles(A,B):
    C=Counter(zip(A,B))
    return all(v==2 for v in C.values()) and len(C)==len(set(A))==len(set(B))


def check(q):
    checked=0
    neutral=defaultdict(list)
    for A in partitions(2*q):
        f0,f1,r=data(q,A); t=f0+f1
        need(t!=1 and ((r==1) if t==0 else r<=t),"tested-cycle ranks")
        if t==r: neutral[t].append(A)
        checked+=1
    survivors=[]
    for t,Xs in neutral.items():
        Ys=neutral.get(2*q-t,())
        for A,B in product(Xs,Ys):
            if pure_doubles(A,B):
                survivors.append((A,B))
            checked+=1
    a=tuple(range(q))
    s=a+a; c=a+(a[-1],)+a[:-1]
    need(set(survivors)=={(s,s),(c,c)}, "only the two strict neutral stays")
    return checked


if __name__=="__main__":
    total=sum(check(q) for q in (2,3,4))
    print(f"{total} exact tested-cycle rank and neutral-interface checks")
    print("Finite partitions only; no native spectral computation.")
