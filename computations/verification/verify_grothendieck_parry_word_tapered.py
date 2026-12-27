#!/usr/bin/env python3
"""Finite Parry transfer guard; not the N=41^n native comparison."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product, combinations


def norm(v): return sum((x*x for x in v),F(0))
def prod1(xs):
    a=F(1)
    for x in xs: a*=x
    return a
def rot(v,c,s): return (c*v[0]-s*v[1],s*v[0]+c*v[1])
def sub(v,w): return tuple(x-y for x,y in zip(v,w))
def run():
    # Deliberately non-uniform stationary masses. Each predecessor branch
    # carries a rational internal rotation; no independent scalar resampling.
    P=((F(3,4),F(1,4)),(F(1,3),F(2,3))); pi=(F(4,7),F(3,7))
    assert all(sum(pi[i]*P[i][j] for i in range(2))==pi[j] for j in range(2))
    choices=((F(1),F(0)),(F(3,5),F(4,5)),(F(5,13),F(-12,13)))
    suites=0
    for v in (2,3,4):
        words=list(product(range(2),repeat=v-1))
        mu={w:pi[w[0]]*prod1(P[a][b] for a,b in zip(w,w[1:])) for w in words}
        assert sum(mu.values())==1
        labels=[(w,j) for w in words for j in range(2)]
        fixtures=[(a,) for a in range(len(labels))]+list(combinations(range(len(labels)),2))
        for ix in fixtures:
            f={w:tuple(F(labels.index((w,j)) in ix) for j in range(2)) for w in words}
            incoming=sum(mu[w]*norm(f[w]) for w in words); outgoing=F(0); variance=F(0)
            for w in words:
                ps=[pi[a]*P[a][w[0]]/pi[w[0]] for a in range(2)]
                assert sum(ps)==1
                branches=[rot(f[(a,)+w[:-1]],*choices[(a+2*w[-1])%3]) for a in range(2)]
                new=tuple(sum(ps[a]*branches[a][j] for a in range(2)) for j in range(2))
                outgoing+=mu[w]*norm(new)
                variance+=mu[w]*ps[0]*ps[1]*norm(sub(branches[0],branches[1]))
            assert outgoing<=incoming and incoming-outgoing==variance; suites+=1
    print(f"weighted Parry contraction: {suites} exact basis/polarization tests across three memories and nontrivial unitary representatives")
    # A finite burn cannot be removed: in a nilpotent shift of length b+1
    # with e_j -> e_{j+1}, its m=1 power has unit norm, shifted block vanishes.
    for b in (1,2,5,11):
        n=b+1
        sh=lambda x:(F(0),)+x[:-1]
        x=(F(1),)+(F(0),)*(n-1); y=sh(x)
        assert norm(y)==1
        for _ in range(b): y=sh(y)
        assert norm(y)==0
    # Dimension is polynomial only when v/log N is fixed.
    for k,c,alphabet in product((1,2,9),(1,3),(2,5)):
        N=2**k; v=c*k+1
        assert N**4*alphabet**(v-1)==(2**4*alphabet**c)**k
    assert all(F(1,2)+F(1,n)<F(2,3) for n in (7,41,1681))
    print("negative/boundary: four unshifted counterexamples; twelve fixed-memory-coefficient dimension gates; fixed 1/2-to-2/3 slack")
    print("PASS (finite normalized Markov models and arithmetic only)")
if __name__=="__main__": run()
