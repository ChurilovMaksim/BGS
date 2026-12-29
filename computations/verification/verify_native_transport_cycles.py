#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import random, itertools, json


def delta(x, y, p, n):
    return ((y - x - p + F(n, 2)) % n) - F(n, 2)


def cycles(pi):
    n=len(pi)
    unseen=set(range(n))
    out=[]
    while unseen:
        j=min(unseen)
        c=[]
        while j in unseen:
            unseen.remove(j)
            c.append(j)
            j=pi[j]
        assert j==c[0]
        out.append(c)
    return out


def check(xs,pi,p):
    n=len(xs)
    ds=[delta(xs[j],xs[pi[j]],p,n) for j in range(n)]
    t=sum(abs(d) for d in ds)/n
    cs=cycles(pi)
    ws=[(p*len(c)+sum(ds[j] for j in c))/n for c in cs]
    assert all(w.denominator==1 for w in ws)
    assert sum(abs(w-F(p*len(c),n)) for w,c in zip(ws,cs))<=t
    if t<1:
        assert all(w>=0 for w in ws) and sum(ws)==p
        assert sum(len(c) for w,c in zip(ws,cs) if w==0)<=n*t/p
        assert sum(w>0 for w in ws)<=p
        for w,c in zip(ws,cs):
            if w>0:
                assert abs(F(len(c),n)-w/p)<=t/p
        for k in range(1,2*n):
            if n>p*k/(1-t):
                assert sum(len(c) for c in cs if k%len(c)==0)<=n*t/p
    if F(p,n)+t<F(1,2):
        assert all(abs(F(p,n)+d/n)<F(1,2) for d in ds)
        assert sum(F(p,n)+d/n for d in ds)==sum(ws)
    return t<1


def main():
    rng=random.Random(831642)
    counts={'arbitrary':0,'optimal':0,'clock_and_crystal':0,'small_cost':0,'exact_ties':0}
    for _ in range(4000):
        n=rng.randrange(1,33)
        xs=[F(rng.randrange(8*n),8) for _ in range(n)]
        pi=list(range(n)); rng.shuffle(pi)
        p=rng.randrange(1,8)
        counts['small_cost']+=check(xs,pi,p)
        counts['arbitrary']+=1
        counts['exact_ties']+=sum(delta(xs[j],xs[pi[j]],p,n)==-F(n,2) for j in range(n))
    for _ in range(180):
        n=rng.randrange(1,8)
        xs=[F(rng.randrange(8*n),8) for _ in range(n)]
        p=rng.randrange(1,5)
        pi=min(itertools.permutations(range(n)),key=lambda a:sum(abs(delta(xs[j],xs[a[j]],p,n)) for j in range(n)))
        counts['small_cost']+=check(xs,pi,p)
        counts['optimal']+=1
    for n in range(3,170):
        for p in (1,2,3,4):
            # exact clock, and a jittered clock making long approximate winding cycles
            for scale in (0,1,2):
                xs=[(F(j)+F(scale*((j%3)-1),100*n))%n for j in range(n)]
                pi=[(j+p)%n for j in range(n)]
                counts['small_cost']+=check(xs,pi,p)
                counts['clock_and_crystal']+=1
    # Doublet crystals in even dimensions, and a seam defect in odd dimensions.
    for n in range(4,180):
        xs=[F(2*(j//2)) for j in range(n)]
        pi=[(j+2)%n for j in range(n)]
        counts['small_cost']+=check(xs,pi,2)
        counts['clock_and_crystal']+=1
    print(json.dumps({'status':'PASS',**counts},sort_keys=True))
if __name__=='__main__':
    main()
