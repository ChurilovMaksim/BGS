#!/usr/bin/env python3
"""Finite BGS checks for raw reconnection repair and signed compensation."""
import json
from itertools import permutations, product
from math import gcd, log, ceil
from fractions import Fraction as F
from collections import defaultdict

def ck(x, reason):
    if not x: raise RuntimeError(reason)

def regular(x,K):
    m=len(x)
    return len({tuple(x[(i+j)%m] for j in range(K)) for i in range(m)})==m

def rankcheck():
    cases=0
    for m in range(4,65):
        for h in range(1,m):
            for K in range(1,m//4+1):
                uf=list(range(m))
                def find(i):
                    while i!=uf[i]: i,uf[i]=uf[i],uf[uf[i]]
                    return i
                edges=0
                for i in range(K):
                    a,b=find(i),find((i+h)%m)
                    if a!=b: edges+=1; uf[a]=b
                ck(edges==K,('rank',m,h,K))
                cases+=1
    return cases

def raw_repaircheck():
    import random
    rng=random.Random(452068)
    num=holes=nonempty=short=0; max_ratio=F(0)
    def cuts(f):
        m=len(f);return [i for i in range(m) if f[(i+1)%m]!=(f[i]+1)%m]
    for z in range(3500):
        m=rng.randrange(10,120); n=rng.randrange(3,min(7,m//2)+1)
        alphabet=rng.randrange(3,16);x=tuple(rng.randrange(alphabet) for _ in range(m))
        starts=sorted(rng.sample(range(m),n))
        blocks=[[(p+j)%m for j in range((starts[(i+1)%n]-p)%m)] for i,p in enumerate(starts)]
        rng.shuffle(blocks);dst=[i for block in blocks for i in block];f=[None]*m
        for i,j in enumerate(dst):f[j]=i
        s=len(cuts(f))
        if not s:continue
        y=tuple(x[i] for i in dst);k=next(k for k in range(1,m+1) if regular(x,k) and regular(y,k)) if regular(x,m) and regular(y,m) else m
        if 2*k>=m:continue
        ell=2*k
        if min(map(len,blocks))<ell:short+=1
        wd=lambda a,i: tuple(a[(i+j-ell+1)%m] for j in range(ell))
        Y={wd(y,i):i for i in range(m)};h0={i:Y[wd(x,i)] for i in range(m) if wd(x,i) in Y}
        ck(m-len(h0)<=s*(ell-1),'unrecognized endpoint bound')
        if h0 and len(h0)!=m:
            nonempty+=1
            starts2=[i for i in range(m) if i in h0 and (i-1)%m not in h0]
            ck(len(starts2)<=2*s,'pin run bound')
            for i in starts2:ck(all((i-j)%m not in h0 for j in range(1,k+1)),'gap shorter than k')
        elif not h0:holes+=1
        v={i:dst[j] for i,j in h0.items()}; inverse={j:i for i,j in v.items()}
        oldpieces=sum(1 for i in v if (i-1)%m not in v or v[i]!=(v[(i-1)%m]+1)%m)
        oldpieces=max(oldpieces,int(bool(v)))
        ck(oldpieces<=3*s,'partial pieces')
        vb=v.copy()
        for i in range(m):
            if i not in v:
                u=i
                while u in inverse:u=inverse[u]
                vb[i]=u
        ck(len(set(vb.values()))==m and len(cuts(vb))<=4*oldpieces,'closure')
        h=[f[vb[i]] for i in range(m)];cc=cuts(h)
        ck(len(set(h))==m and all(x[i]==y[h[i]] for i in range(m)) and len(cc)<=13*s,'raw repair order')
        for i in cc:
            invisible=x[(i+1)%m]==y[(h[i]+1)%m]
            if invisible:ck(not all(h[(i-j+1)%m]==(h[(i-j)%m]+1)%m for j in range(1,ell)),'unrepaired long cut')
        max_ratio=max(max_ratio,F(len(cc),s));num+=1
    return num,short,nonempty,holes,str(max_ratio)



def matchingcheck():
    import random
    rng=random.Random(741927)
    def grow(pi,k):
        n=len(pi); idx=list(range(k+1))+list(range(n,n+2))+list(range(k+1,n))+list(range(n+2,n+4))
        where={j:i for i,j in enumerate(idx)}; temp=list(pi)+[n+2,n+3,n,n+1]
        return tuple(where[temp[j]] for j in idx)
    def verify(pi):
        n=len(pi)
        ck(sorted(pi)==list(range(n)) and all(pi[i]!=i and pi[pi[i]]==i for i in range(n)),'not a matching')
        it=0;color=set()
        while it not in color:color.add(it); it=pi[(it+1)%n]
        ck(len(color)==n,'not one output cycle')
    ps={(2,3,0,1)}
    counts=[]
    for _ in range(5):
        for p in ps:verify(p)
        counts.append(len(ps))
        if _<4:
            n=len(next(iter(ps)));ps2={grow(p,k) for p in ps for k in range(n-1)}
            ck(len(ps2)==(n-1)*len(ps),'construction not injective')
            ps=ps2
    recoveries=0
    for pi in rng.sample(sorted(ps),250):
        s=len(pi);K=3
        centers={}; ns=[rng.randrange(2*K+2,2*K+8) for _ in pi]; blocks=[]
        for j,op in enumerate(pi):
            if j not in centers:centers[j]=centers[op]=100+j
            blocks.append([centers[j],200+j]+[rng.randrange(40) for _ in range(ns[j]-2)])
        x=tuple(q for b in blocks for q in b)
        if not regular(x,K):continue
        n=len(x);so=[];pos=0
        for b in blocks:so.append(pos);pos+=len(b)
        order=[]; j=0
        while j not in order:order.append(j);j=pi[(j+1)%s]
        dst=tuple(so[j]+t for j in order for t in range(ns[j]))
        y=tuple(x[i] for i in dst)
        edge=lambda w:sorted(zip(w,w[1:]+w[:1]))
        ck(edge(x)==edge(y),'matching did not preserve edges')
        srcpat={tuple(x[(i-2*K+1+t)%n] for t in range(2*K)):i for i in range(n)}
        flags=set()
        for i in range(n):
            z=srcpat.get(tuple(y[(i-2*K+1+t)%n] for t in range(2*K)))
            if z is not None and y[(i+1)%n]!=x[(z+1)%n]:flags.add(i)
        actual=set();p=0
        for j in order:actual.add(p);p+=ns[j]
        ck(flags==actual,'incorrect recovered shifted output cuts')
        recoveries+=1
    return counts,recoveries


if __name__ == "__main__":
    print(json.dumps({
      "repeat_subword_rank":rankcheck(),
      "raw_repairs_short_proper_empty_peak_ratio":raw_repaircheck(),
      "one_cycle_generations_and_recovery":matchingcheck(),
    },sort_keys=True,indent=2))
