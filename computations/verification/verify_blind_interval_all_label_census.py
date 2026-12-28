"""Independent finite checks for the all-label census companion to TRACE-2012.

Counts cyclic clusters in two implementations, and checks collision frequencies
and Palm normalizations in an exact, small, nonnative iid address model.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial


def fall(n, r):
    return factorial(n)//factorial(n-r) if n>=r else 0


def census_checks():
    n=3; checks=0
    maps=list(permutations(range(n)))
    for d in (3,4,5,6):
        accum=Counter(); accum_marked=Counter()
        for w in product(range(n),repeat=d):
            c=[maps[(t*t+2*t+1)%len(maps)][w[t]] for t in range(d)]
            count=[c.count(a) for a in range(n)]
            H=[F(count.count(j),n) for j in range(d+1)]
            assert sum(H)==1 and sum(j*v for j,v in enumerate(H))==F(d,n)
            assert sum(v*v for v in H)==F(sum(u==v for u,v in product(count,repeat=2)),n*n)
            for r in range(1,4):
                M=sum(fall(j,r)*v for j,v in enumerate(H))
                assert M==F(sum(fall(k,r) for k in count),n)
                accum[r]+=M
                p=Counter()
                for dates in permutations(range(d),r):
                    a=c[dates[0]]
                    if all(c[t]==a for t in dates):
                        p[count[a]-r]+=1
                assert sum(p.values())==n*M
                for j in range(d+1-r):
                    assert p[j]==n*fall(j+r,r)*H[j+r]
                if M:
                    assert sum(F(k,1)/(n*M) for k in p.values())==1
            for i,j in ((1,1),(2,1),(2,2)):
                accum_marked[i,j]+=fall(count[0],i)*fall(count[2],j)
            checks+=1
        for r,v in accum.items():
            assert v/n**d==F(fall(d,r), n**r)
        for (i,j),v in accum_marked.items():
            assert F(v,n**d)==F(fall(d,i+j),n**(i+j))
    return checks


def cluster_checks():
    count=0
    for d in range(6,18):
        for k in range(1,min(5,d)+1):
            for g in (1,2,3):
                if k*g>=d:
                    continue
                tally=Counter()
                for dates in combinations(range(d),k):
                    gaps=[dates[(j+1)%k]-dates[j]+(d if j==k-1 else 0) for j in range(k)]
                    assert sum(gaps)==d
                    j=sum(v>g for v in gaps)
                    assert 1<=j<=k
                    tally[j]+=1
                assert sum(tally.values())==comb(d,k)
                for j in range(1,k+1):
                    # Independent circular composition census, including a
                    # short cluster crossing the chosen coordinate origin.
                    comps=0
                    for short in product(range(1,g+1),repeat=k-j):
                        left=d-(g+1)*j-sum(short)
                        if left>=0:
                            comps+=comb(left+j-1,j-1)
                    assert tally[j]*k==d*comb(k,j)*comps
                    assert tally[j]*k<=comb(k,j)*d**j*g**(k-j)
                    count+=1
    return count


def adverse_checks():
    # Closeness in TV and an exact common mean do not control the second
    # factorial moment; this tests the need for the separate cluster proof.
    for m in (3,7,23,101):
        heavy=m*m; probs={0:F(heavy-1,m**3),1:1-F(1,m),heavy:F(1,m**3)}
        assert sum(probs.values())==1
        assert sum(k*p for k,p in probs.items())==1
        assert 1-probs[1]==F(1,m)
        assert sum(fall(k,2)*p for k,p in probs.items())==m-F(1,m)
    # A *record-dependent* renaming of a different observed label at each
    # date can map every mark to zero; not a fixed calendar of permutations.
    w=(0,2,1,1,0,2)
    assert len(set((a-a)%3 for a in w))==1 and len(set(w))==3
    # Poisson factorial shift including multiplicity: the common factor e^-λ
    # cancels, leaving these exact rational relations for all tested r, j.
    for x in (F(1,2),F(1),F(13,5)):
        for j,r in product(range(7),range(1,6)):
            assert fall(j+r,r)*x**(j+r)/factorial(j+r)==x**r*x**j/factorial(j)


if __name__=="__main__":
    print(f"PASS {census_checks()} exact complete-record census/Palm multicolor factorial controls.")
    print(f"PASS {cluster_checks()} cyclic long/short cluster placements vs independent compositions.")
    adverse_checks()
    print("PASS rare heavy-tail same-mean TV counterexample, anticipatory relabeling and Poisson shifts.")
    print("Scope: finite algebra/counts only; no native gap or asymptotic conclusion is numerically proved.")
