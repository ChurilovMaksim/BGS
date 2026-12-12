#!/usr/bin/env python3
"""Exhaustive exact fixtures for the simultaneous switch-deficit certificate.
Toy cell labels, not a Floquet sample. Standard library only.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations, product
from math import prod
import json


C=3
N=5
M=2
ELL=2
L=4
PERIOD=8


def counts(w):
    return tuple(w.count(i) for i in range(C))


def allowed(i,j,shift):
    if min((i-j)%PERIOD,(j-i)%PERIOD)>1:
        return False
    return shift<0 or ((i-shift)%PERIOD)//L==((j-shift)%PERIOD)//L


def expand(a):
    return [i for i,n in enumerate(a) for _ in range(n)]


@lru_cache(None)
def flow(u,v,shift):
    x=expand(u)
    y=expand(v)
    best=[]
    def visit(i,used,path):
        nonlocal best
        if len(path)>len(best):
            best=path[:]
        if i==len(x) or len(path)+len(x)-i<=len(best):
            return
        visit(i+1,used,path)
        for j,t in enumerate(y):
            if j not in used and allowed(x[i],t,shift):
                visit(i+1,used|{j},path+[(x[i],t)])
    visit(0,set(),[])
    return tuple(best)


def evaluate(x,y):
    # Every listed schedule has the prescribed two source and target cores.
    X,Y=counts(x),counts(y)
    a,b=counts(x[M*ELL:]),counts(y[M*ELL:])
    d=[r-s for r,s in zip(X,Y)]
    u=tuple(max(a[i],b[i]+d[i]) for i in range(C))
    v=tuple(max(b[i],a[i]-d[i]) for i in range(C))
    assert sum(u)==sum(v)<=N
    p={}
    for i in range(0,M*ELL,ELL):
        for j in range(0,M*ELL,ELL):
            if j not in p.values() and x[i:i+ELL]==y[j:j+ELL]:
                for t in range(ELL):
                    p[i+t]=j+t
                break
    core=len(p)//ELL
    left=[[i for i,val in enumerate(x) if val==k and i not in p] for k in range(C)]
    right=[[i for i,val in enumerate(y) if val==k and i not in p.values()] for k in range(C)]
    for k in range(C):
        add=len(left[k])-u[k]
        assert add==len(right[k])-v[k]>=0
        for _ in range(add):
            p[left[k].pop()]=right[k].pop()
    base=sum(u)-len(flow(u,v,-1))
    deficits=[]
    paths=[]
    for shift in range(L):
        path=flow(u,v,shift)
        paths.append(path)
        deficits.append(sum(u)-len(path))
    true=N-len(flow(X,Y,-1))
    assert true<=base<=min(deficits)
    assert sum(deficits)<=L*base+N
    for i,j in paths[deficits.index(min(deficits))]:
        p[left[i].pop()]=right[j].pop()
    assert len(p)==len(set(p.values()))==N-min(deficits)
    assert all(allowed(x[i],y[j],-1) for i,j in p.items())
    rest=[j for j in range(N) if j not in p.values()]
    missing=[i for i in range(N) if i not in p]
    h=0
    for perm in permutations(rest):
        z={**p,**dict(zip(missing,perm))}
        n=sum((z[i]+1)%N!=z[(i+1)%N] for i in range(N))
        assert n<=M+(N-M*ELL)+(M-core)*ELL
        h+=1
    return h,int(base>true),int(core>0 and min(deficits)>0)


def moments():
    # Indicator collapse: repeated date references and conflicting labels.
    probs=[Q(1,3),Q(1,4),Q(2,5),Q(1,2),Q(3,5)]
    def pr(w):
        return prod(p if v else 1-p for p,v in zip(probs,w))
    def record(w):
        return [int(w[i:i+ELL]==(1,0)) for i in range(0,M*ELL,ELL)]
    cases=0
    for a,b in product(range(4),repeat=2):
        direct=sum(pr(w)*sum(record(w))**a*sum(w)**b
                   for w in product((0,1),repeat=N))
        collapsed=Q(0)
        for I in product(range(M),repeat=a):
            for J in product(range(N),repeat=b):
                ones=set(J)|{i*ELL for i in I}
                zeros={i*ELL+1 for i in I}
                if ones & zeros:
                    continue
                collapsed+=prod(probs[i] for i in ones)*prod(1-probs[i] for i in zeros)
        assert direct==collapsed
        cases+=1
    return cases


def main():
    report={"paired_words":0,"arbitrary_extensions":0,"conservative_gap":0,
            "core_with_deficit":0,"moment_identities":moments()}
    xs=list(product(range(C),repeat=N))
    for x,y in product(xs,repeat=2):
        h,g,k=evaluate(x,y)
        report["paired_words"]+=1
        report["arbitrary_extensions"]+=h
        report["conservative_gap"]+=g
        report["core_with_deficit"]+=k
    assert report["conservative_gap"]>0 and report["core_with_deficit"]>0
    print(json.dumps(report,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
