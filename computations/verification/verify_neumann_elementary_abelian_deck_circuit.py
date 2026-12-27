"""Exact finite controls: all F2^d character subsets through d=3,
selected d=4, ideal tensor sign fibre, derivative and stabilizer conditions.
Analytic uniform-N quantum response proved separately in manuscript."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import combinations, product
from functools import reduce
from operator import xor
from collections import Counter
from random import Random

def subset_xor(C, m):
    return reduce(xor, (x for j,x in enumerate(C) if (m>>j)&1), 0)
def span(X):
    out={0}
    for x in X: out |= {u^x for u in out}
    return out

def pair(a,b): return (a&b).bit_count()%2

def check(d,C):
    c=len(C)
    allm=range(1<<c)
    K={u for u in allm if subset_xor(C,u)==0}
    translations={sum(pair(y,chi)<<i for i,chi in enumerate(C)) for y in range(1<<d)}
    assert len(K)*len(translations)==1<<c
    for D in range(2,d+2):
        small=[u for u in K if u.bit_count()<=D]
        KD=span(small)
        signs={b for b in allm if not any(pair(b,u) for u in small)}
        assert len(signs)==(1<<c)//len(KD)
        assert all(t in signs for t in translations)
        assert len(signs)//len(translations)==len(K)//len(KD)
        assert (len(signs)==len(translations))==(KD==K)
        # Exhaust explicit monomial parity lists, including repeated slots, in small d.
        if d<=3:
            zero_parity=set()
            for j in range(1,D+1):
                for inds in combinations(range(c),j):
                    if reduce(xor, (C[i] for i in inds),0)==0:
                        zero_parity.add(sum(1<<i for i in inds))
            assert all((u in zero_parity)==(u!=0 and u.bit_count()<=D) for u in K)
            # Enumerate actual multiset slots (with repetition) and verify
            # deletion of pairs never sees an extra sign beyond KD.
            from itertools import combinations_with_replacement
            observed={0}
            for j in range(1,D+1):
                for inds in combinations_with_replacement(range(c),j):
                    if reduce(xor,(C[i] for i in inds),0)==0:
                        observed.add(reduce(xor,(1<<i for i in inds),0))
            assert observed==set(small)
        # Any absent direction is linearly detected exactly by one slot plus
        # <=D-1 active slots with net character zero.
        for chi in set(range(1,1<<d))-set(C):
            expected=any(subset_xor(C,u)==chi and u.bit_count()<=D-1 for u in allm)
            if d<=3:
                from itertools import combinations_with_replacement
                got=any(reduce(xor,inds,0)==chi for j in range(D) for inds in combinations_with_replacement(C,j))
                assert expected==got
            stabilizer={y for y in range(1<<d) if all(pair(y,a)==0 for a in C)}
            assert (chi not in span(C))==any(pair(y,chi) for y in stabilizer)
    # Basis spanning proof numerical check: enough ideal moments at d+1.
    assert span(u for u in K if u.bit_count()<=d+1)==K
    if set(C)==span(C)-{0} and len(C)>1:
        assert span(u for u in K if u.bit_count()<=3)==K

counts=Counter()
for d in range(1,4):
    X=list(range(1,1<<d))
    for mask in range(1<<len(X)):
        C=tuple(x for j,x in enumerate(X) if mask>>j&1)
        check(d,C); counts[d]+=1
rng=Random(1700)
# D=4 random subsets with at most 10 characters; full support and sparse
# circuits checked directly below without a huge quadratic all-list loop.
for _ in range(50):
    C=tuple(sorted(rng.sample(range(1,16),rng.randrange(0,11))))
    check(4,C);counts[4]+=1
for d in range(2,10):
    C=tuple([1<<j for j in range(d)]+[(1<<d)-1])
    K={u for u in range(1<<len(C)) if subset_xor(C,u)==0}
    assert K=={0,(1<<len(C))-1}
    assert span(u for u in K if u.bit_count()<=d)=={0}
    assert span(u for u in K if u.bit_count()<=d+1)==K
print('PASS: exhaustive sign fibre/all repeated-slot controls d<=3 and seeded d=4 subsets',dict(counts),'; sparse circuit sharpness d=2..9')
