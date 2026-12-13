#!/usr/bin/env python3
"""Exact finite Z2-Z3 tests. Positive fixture weights are not spectral data."""
from collections import Counter
from itertools import product
from math import isqrt


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def powers(j):
    a,b = 1,0
    for _ in range(abs(j)):
        a,b = 3*a+4*b, 2*a+3*b
    return (a,b) if j>=0 else (a,-b)


def act(T,v):
    a,b = T
    x,y = v
    return a*x+b*y,2*b*x+a*y


def sub(v,w):
    return v[0]-w[0],v[1]-w[1]


def center(x,n):
    return (x+n//2)%n-n//2


def test_axes(v,q,d):
    # min(|u|,|s|) = ||x|-|y|/sqrt(2)| >= q/d.
    x,y = (abs(u)*d for u in v)
    return (x>=q and 2*(x-q)**2>=y*y) or y*y>=2*(x+q)**2


def check(n,k):
    h = k//2
    a,b = powers(k)
    P = (a-1,b)
    B = sub(powers(k-h),powers(-h))
    x,y = B
    den = 2*a-2
    require(x*x-2*y*y==-den and den>0,"balanced fundamental determinant")
    def cen(v):
        return tuple(center(i,n) for i in v)
    G = list(product(range(-n//2+1,n//2+1),repeat=2))
    image = Counter(cen(act(P,t)) for t in G)
    kernel = image[(0,0)]
    require(len(image)*kernel==n*n and set(image.values())=={kernel},"image fibres")
    weights = {(x,y):1+(x*x+3*y+x*y)%7 if (x,y)!=(0,0) else 0 for x,y in G}
    # M_t and all admissible differences depend only on (T^k-I)t mod n.
    table = {}
    sq = sum(w*w for w in weights.values())
    for shift in image:
        diffs = Counter()
        for v in G:
            w = cen((v[0]+shift[0],v[1]+shift[1]))
            diffs[sub(v,w)] += weights[v]*weights[w]
        require(len(diffs)<=4 and sum(diffs.values())<=sq,"difference lifts and Z3")
        table[shift] = diffs
    unseen = set(G)
    cosets = []
    while unseen:
        u,v = min(unseen)
        coset = {cen((u+x,v+y)) for x,y in image}
        unseen.difference_update(coset)
        cosets.append(sum(weights[x] for x in coset))
    total = sum(image[s]*sum(table[s].values()) for s in image)
    require(len(cosets)==kernel and total==kernel*sum(x*x for x in cosets)
            and total>=sum(weights.values())**2, "coset Cauchy identity")
    seen = {}
    kept = 0
    for t in G:
        shift = act(P,t)
        z = cen(act(powers(h),t))
        for d,mass in table[cen(shift)].items():
            require(all((shift[i]+d[i])%n==0 for i in range(2)), "Z2 integrality")
            w = tuple((shift[i]+d[i])//n for i in range(2))
            # B^-1 = [[-x,y],[2y,-x]]/den.
            r = tuple(center(i,den) for i in act((-x,y),w))
            require(all(2*abs(n*r[i]-den*z[i])<den for i in range(2)),
                    "unique nearest centered label")
            require(seen.setdefault(r,t)==t, "class determines t")
            v = act(B,r)
            require(all(i%den==0 for i in v), "integer canonical representative")
            wc = tuple(i//den for i in v)
            require(all(i%den==0 for i in act((1-a,b),sub(wc,w))),
                    "same quotient class")
            if test_axes(z,n,64):
                require(test_axes(wc,isqrt(2*a)+1,1024), "both canonical axes large")
                kept += mass
    require(len(seen)<=4*n*n and 2*kept>=total,"finite retained mass")
    return len(seen),kernel


if __name__=="__main__":
    results = [check(n,m+1) for n in (5,7,9,11,15,21,25)
               for m in range((5*n+3)//4,7*n//4+1)]
    require(min(k for _,k in results)==1 and max(k for _,k in results)>1,
            "both invertible and noninvertible")
    print("PASS exact Z2-Z3 clocks=%d classes=%d kernel sizes=%s" %
          (len(results),sum(s for s,_ in results),sorted({k for _,k in results})))
