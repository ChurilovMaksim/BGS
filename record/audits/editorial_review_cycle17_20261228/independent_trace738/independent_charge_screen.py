#!/usr/bin/env python3
"""TRACE738 finite charge-selector identities in Z[z]/Phi_7, no finite-field aliasing."""
from itertools import product
from random import Random
import argparse,hashlib,json
N=7
def need(x,msg):
    if not x:raise ArithmeticError(msg)
def groups(n,k):
    # Direct surjective label strings with canonical first-occurrence order;
    # independent of the maintained recursive restricted-growth generator.
    for w in product(range(k),repeat=n):
        if all(w.count(a)>=2 for a in range(k)) and tuple(w.index(a) for a in range(k))==tuple(sorted(w.index(a) for a in range(k))):
            yield w, [tuple(i for i,x in enumerate(w) if x==a) for a in range(k)]
def zero():return [0]*N
def add(a,b,sign=1):return [x+sign*y for x,y in zip(a,b)]
def mul(a,b):
    c=zero()
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[(i+j)%N]+=x*y
    return c
def red(a):return tuple(x-a[-1] for x in a[:-1])
def direct_charges(n,G):
    # Enumerate all charge vectors independently, with exact group net constraints.
    return [v for v in product(range(N),repeat=n) if all(sum(v[i] for i in g)%N==0 for g in G)]
def direct_zeta(C,x,S,n):
    # Compute every intersection simultaneously with subset-zeta transform of exact low-mask histograms.
    D=[zero() for _ in range(1<<n)]
    for c in C:
        mask=sum(1<<i for i in range(n) if c[i] in S);angle=sum(a*b for a,b in zip(c,x))%N
        D[mask][angle]+=1
    exactcomp=D[0][:]
    for i in range(n):
        for m in range(1<<n):
            if not m>>i&1:D[m]=add(D[m],D[m|(1<<i)])
    return D,exactcomp
def star(G,x,S,mask,bad=False):
    out=[1]+[0]*(N-1)
    for gg in G:
        # Any unconstrained coordinate can be chosen as group pivot, otherwise first.
        root=next((j for j in reversed(gg) if not mask>>j&1),gg[-1])
        low=[j for j in gg if j!=root and mask>>j&1]
        free=[j for j in gg if j!=root and not mask>>j&1]
        if any(x[j]!=x[root] for j in free):return zero()
        fac=(N-int(bad))**len(free)
        poly=zero()
        for v in product(S,repeat=len(low)):
            if mask>>root&1 and (-sum(v))%N not in S:continue
            power=sum(a*(x[j]-x[root]) for a,j in zip(v,low))%N
            poly[power]+=fac
        out=mul(out,poly)
    return out
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--bad-factor',action='store_true');args=ap.parse_args()
    rand=Random(20261214);count=patterns=unions=chars=0;digest=hashlib.sha256()
    for n in (4,5,6):
        for w,G in groups(n,n-3):
            C=direct_charges(n,G);need(len(C)==N**3,'exact charge dimension')
            chars+=len(C);patterns+=1
            for K in (0,1,2):
                S=tuple(i%N for i in range(-K,K+1))
                for x in [[rand.randrange(N) for _ in range(n)] for _ in range(5)]+[[0]*n,list(w)]:
                    D,comp=direct_zeta(C,x,S,n);low=zero()
                    for mask in range(1,1<<n):
                        expected=star(G,x,S,mask,args.bad_factor)
                        need(red(expected)==red(D[mask]),'full integer cyclotomic intersection')
                        digest.update(repr((n,w,K,x,mask,red(expected))).encode())
                        low=add(low,expected,1 if mask.bit_count()%2 else -1)
                        count+=1
                    need(red(add(low,comp))==red(D[0]),'full low-union and high-complement identity')
                    unions+=1
    print(json.dumps(dict(scope='finite exact rank-three low charge inclusion-exclusion in complete cyclotomic ring; no finite-field aliasing, selected fixture positions only; analytic amplitude bounds and retained signed sum not computed',patterns=patterns,exact_characters=chars,exact_intersections=count,exact_unions=unions,all_decisions_sha256=digest.hexdigest()),sort_keys=True))
if __name__=='__main__':main()
