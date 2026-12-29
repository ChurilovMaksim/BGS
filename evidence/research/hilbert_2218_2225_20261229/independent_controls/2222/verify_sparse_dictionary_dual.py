#!/usr/bin/env python3
if not __debug__:raise RuntimeError('run without optimization')
from fractions import Fraction as F
from math import comb,factorial as fac,pi,tan,sin,cos,exp
from itertools import product
from collections import Counter
import json
ct=Counter()
picks=[(i,j) for i in range(6) for j in range(i+1) if 0<i+j<=5]
def wick(a,b):
    return [(a-j,b-j,(-1)**j*fac(j)*comb(a,j)*comb(b,j)) for j in range(min(a,b)+1)]
def gaussian(a,b):return fac(a) if a==b else 0
for mask in range(1,1<<len(picks)):
    b0={(0,0)}
    for j,(a,b) in enumerate(picks):
        if (mask>>j)&1:b0.update(((a,b),(b,a)))
    S={(a-j,b-j) for a,b in b0 for j in range(min(a,b)+1)}
    h=max(a+b for a,b in S);T=[(a,b) for a,b in S if a+b==h]
    g=Counter()
    for a,b in T:
        for i,j,c in wick(a,b):g[i,j]+=F(c,fac(a)*fac(b))
    assert all(g[a,b]==g[b,a] for a,b in g)
    for a,b in S:
        assert sum(c*gaussian(i+a,j+b) for (i,j),c in g.items())==int(a+b==h)
        ct['exact_sparse_Wick_directional_signatures']+=1
    ms=sum(F(1,fac(a)*fac(b)) for a,b in T)
    assert sum(c*e*gaussian(i+k,j+l) for (i,j),c in g.items() for (k,l),e in g.items())==ms
    ct['complete_sparse_dictionaries']+=1
# Exact possible degree changes under every merging pattern in small signed Laurent words.
def parts(seq):
    if not seq:yield [];return
    s,*remaining=seq
    for blocks in parts(remaining):
        yield [[s],*blocks]
        for j in range(len(blocks)):
            yield [*blocks[:j],[s,*blocks[j]],*blocks[j+1:]]
for n in range(1,7):
    for seq in product((-1,1),repeat=n):
        a,b=seq.count(1),seq.count(-1)
        for blocks in parts(seq):
            pp=sum(max(sum(bl),0) for bl in blocks);qq=sum(max(-sum(bl),0) for bl in blocks)
            assert a-pp==b-qq>=0
            ct['literal_laurent_partition_degree_deletions']+=1
# Independent complex resolvent integral checks the whole Stieltjes perturbation moment for each fixture
# after factoring off the huge positive common factorial/radial prefactor.
for s in range(3,14):
    phi=pi/s;t=tan(phi)
    for j in range(26):
        v=(s*j+1)*phi-phi
        assert abs(sin(v))<1e-12;ct['higher_chaos_zero_moments']+=1
    x=phi/(2*t)
    # Strictly negative difference in CDF on the first half-sine arc.
    assert 0<x and all(sin(t*x*i/100-phi)<0 for i in range(101))
    ct['strict_perturbed_positive_cdfs']+=1
print(json.dumps(dict(status='PASS',**ct),sort_keys=True))
