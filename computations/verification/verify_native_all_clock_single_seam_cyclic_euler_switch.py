#!/usr/bin/env python3
"""Independent finite tests for distinguished-seam multiplicity, endpoint contraction, ambiguity."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__:
    raise SystemExit("REFUSED: assertions disabled")
from itertools import product, permutations, combinations
from collections import Counter, defaultdict
from functools import reduce
from math import gcd
import json, random

def keys(w,k):
    m=len(w);H,r=divmod(m,k);assert 0<r<k
    ed=tuple(tuple(sorted((w[t],w[t+1]) for t in range(h,k*H,H))) for h in range(H-1))
    seam=tuple(sorted((w[j*H+H-1],w[(j+1)*H]) for j in range(k-1)))+(tuple(w[m-r-1:])+(w[0],),)
    od=tuple(tuple(sorted(w[h:k*H:H])) for h in range(H))
    return (ed,seam),od

def trans(p,a,b):return tuple(b if i==a else a if i==b else i for i in p)
def Good(w,k):
    H=len(w)//k;hits=[]
    for h in range(H):
        eq=[(a,b) for a,b in combinations(range(k),2) if w[h+a*H]==w[h+b*H]]
        if len(eq)>1:return None
        if eq:hits.append((h,*eq[0]))
    hp={h for h,a,b in hits}
    if 0 in hp or H-1 in hp or any((h+1)%H in hp for h in hp):return None
    n=0
    for b in range(1<<len(hits)):
        p=tuple(range(k))
        for t,(_,i,j) in enumerate(hits):
            if (b>>t)&1:p=trans(p,i,j)
        seen=set();a=0
        while a not in seen:
            seen.add(a);a=(p[a]+1)%k
        n+=int(len(seen)==k)
    return n

def direct(w,k):
    # Reconstruct the multigraph of true edge segments; the last passage alone must use the long segment.
    m=len(w);H,r=divmod(m,k);e,o=keys(w,k);ers=[Counter(x) for x in e[0]]
    short=Counter(e[1][:-1]);long=e[1][-1]
    ers.append(short);root=long[-1]
    def walk(t,cur):
        if t==k*H-1:return int(cur==long[0])
        edges=ers[t%H];cnt=0
        for a,b in edges:
            if a!=cur or not edges[a,b]:continue
            edges[a,b]-=1
            cnt+=walk(t+1,b)
            edges[a,b]+=1
        return cnt
    return walk(0,root)

def run():
    ex=good=0;bad=0;dis=0
    for n,k,h,r in [(2,2,2,1),(3,2,3,1),(3,2,4,1),(2,3,2,1),(2,3,2,2),(2,3,3,1),(2,4,2,1)]:
        m=k*h+r; words=list(product(range(n),repeat=m));count=Counter(keys(w,k)[0] for w in words)
        for w in words:
            e,_=keys(w,k);assert direct(w,k)==count[e]
            g=Good(w,k)
            if g is not None:assert g==count[e];good+=1
            if count[e]>1:dis+=1
        ex+=len(words)
    rng=random.Random(301717);syn=nonrot=0
    for k in range(2,7):
        for r in range(1,k):
            for _ in range(35):
                H=2*rng.randint(2,6)+2;w=[k*h+a for a in range(k) for h in range(H)]+[k*H+j for j in range(r)]
                for h in range(1,H-1,2):
                    a,b=rng.sample(range(k),2);w[b*H+h]=w[a*H+h]
                g=Good(w,k);assert g is not None and g==direct(w,k)
                nonrot+=int(g>1);syn+=1
    # Finite same-source/target position map ambiguity rank for many nonzero offsets.
    wits=0
    for k in range(2,7):
        for r in range(1,k):
            for H in range(7,15):
                m=k*H+r
                if m//gcd(H,m)<=2*k:continue
                for d in [1,H,m-1,2*H,m-H,r,max(1,H-r)]:
                    if d%m==0:continue
                    f={};g={};loops=0;rank=0
                    for t in range(H):
                        a=list(range(k));b=list(range(k));rng.shuffle(a);rng.shuffle(b)
                        for i,j in enumerate(a):f[t+j*H]=t+i*H
                        for i,j in enumerate(b):g[(t+j*H+d)%m]=t+i*H
                    eq=[(f[o],g[o]) for o in f.keys()&g.keys()]; parent=list(range(m))
                    def find(i):
                        while i!=parent[i]:i=parent[i]
                        return i
                    for a,b in eq:
                        loops+=int(a==b);x,y=find(a),find(b)
                        if x!=y:rank+=1;parent[x]=y
                    assert loops<=(k-1)*H and 2*rank>=H-r
                    wits+=1
    # Permutation diagonal seam pairing with distinct single-slot phase powers, first-principles basis enumeration.
    # Take diagonal U=diag(i^j); no asymptotic trace-decay assertion in this toy.
    gram=0
    for n in (2,3):
        for k in range(2,6):
            R=tuple(range(1,k))+(0,); inv=R[-1:]+R[:-1]
            for p in permutations(range(k)):
                rot=tuple(R[p[inv[i]]] for i in range(k)); comm=p==rot
                for r in range(1,k):
                    val=0j
                    for X in product(range(n),repeat=k):
                        y=tuple(X[p.index(i)] for i in range(k))
                        t=tuple(X[rot.index(i)] for i in range(k))
                        if y!=t:continue
                        val+=1j**((r*(y[0]-X[0]))%4)
                    if comm:
                        expected=n**k if p[0]==0 else n**(k-2)*abs(sum(1j**((r*x)%4) for x in range(n)))**2
                        assert abs(val-expected)<1e-8
                    else:assert abs(val)<=n**(k-1)+1e-7
                    gram+=1
    print(json.dumps(dict(status='PASS',exhaustive_words=ex,good_sources=good,nontrivial_edge_classes=dis,explicit_seam_trails=syn,nonrotation_controls=nonrot,partial_bijection_rank_checks=wits,raw_boundary_gram_contractions=gram),indent=2))
if __name__=="__main__":run()
