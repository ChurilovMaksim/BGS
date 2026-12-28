#!/usr/bin/env python3
"""Exact finite controls: monomial second moment, four reduced states and Weyl-coset Fourier rules.

No finite test establishes a limiting native spectral gap.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import Counter
from fractions import Fraction as F
from itertools import product, permutations
from math import gcd
from random import Random


def norm_scalar(n, a, b, c, d):
    return (n+1)*int(a==b==c==d) - int(a==b and c==d) - int(a==d and b==c)

def orbit(t):
    seen={}
    return tuple(seen.setdefault(x,len(seen)) for x in t)

def check_moment(n):
    v=range(n); qs=list(product(v,repeat=4))
    # Scalars fixed by all phases. Simultaneous permutations identify exactly
    # these orbits, by an independently computed canonical label pattern.
    allowed=[q for q in qs if Counter((q[0],q[2]))==Counter((q[1],q[3]))]
    assert set(map(orbit,allowed))=={(0,0,0,0),(0,0,1,1),(0,1,1,0)}
    assert len({orbit((a,b)) for a,b in product(v,repeat=2) if a==b})==1
    x={q:norm_scalar(n,*q) for q in qs}
    ns=sum(t*t for t in x.values())
    assert ns==n*(n*n-1)
    assert sum(x[a,a,c,c] for a,c in product(v,repeat=2))==0
    assert sum(x[a,b,b,a] for a,b in product(v,repeat=2))==0
    for leg in range(4):
        for i,j in product(v,repeat=2):
            def q(t,k): return t[:leg]+(k,)+t[leg:]
            y=sum(x[q(t,i)]*x[q(t,j)] for t in product(v,repeat=3))
            assert y==(n*n-1)*int(i==j)
    ij=list(product(v,repeat=2))
    def eig(vec,lam):
        for a,b in ij:
            assert sum(x[a,b,c,d]*vec.get((c,d),0) for c,d in ij)==lam*vec.get((a,b),0)
    eig({(a,a):1 for a in v},0)
    for i in range(1,n): eig({(0,0):1,(i,i):-1},n)
    for i in v:
        for j in range(i):
            eig({(i,j):1,(j,i):1},-1)
            eig({(i,j):1,(j,i):-1},1)
    assert 1+n-1+n*(n-1)==n*n
    assert (n-1)*n*n+n*(n-1)==ns
    assert F(n*n,ns)==F(n,n*n-1)
    eps=F(1,2**n)
    assert 0<1-eps<1 and (1-eps)**n>=1-n*eps
    # A non-flat rational orthogonal rotation plus identities.
    u=[[F(int(i==j)) for j in v] for i in v]
    u[0][0]=u[1][1]=F(3,5); u[0][1]=F(-4,5); u[1][0]=F(4,5)
    assert all(sum(u[k][i]*u[k][j] for k in v)==(i==j) for i,j in ij)
    direct=(n+1)*sum(t*sum(u[a][i]*u[b][i]*u[c][i]*u[d][i] for i in v)
                      for (a,b,c,d),t in x.items() if t)
    ipr=sum(u[i][j]**4 for i,j in ij)
    assert F(direct,ns)==(ipr-F(2*n,n+1))/F(n*(n-1),n+1)
    # DFT flat moduli give negative correlation, not an absolute overlap close to one.
    assert (1-F(2*n,n+1))/F(n*(n-1),n+1)==F(-1,n)
    # The elementary Birkhoff matching bound tested on the same squared matrix.
    assert max(sum(u[i][p[i]]**2 for i in v) for p in permutations(v))>=ipr

signs=(1,-1,1,-1)
def cont(ks):
    ss=[s*b for (_,b),s in zip(ks,signs)]
    return len(set(ss))==1 and sum(a for a,_ in ks)==0

def modular(ks,n):
    ss=[s*b for (_,b),s in zip(ks,signs)]
    if len({j%n for j in ss})!=1 or sum(a for a,_ in ks)%n: return False
    # In the odd-N symmetric-residue Weyl convention this phase must vanish.
    phase=(pow(2,-1,n)*sum(a*t for (a,_),t in zip(ks,ss)))%n
    assert phase==0
    return True

def rotate(k,first,w):
    a,b=k; return (first[0]*a+first[1]*b,w[0]*a+w[1]*b)

def check_fourier():
    rng=Random(139124); count=hit=0
    mats=[((1,0),(0,1)),((0,-1),(1,0)),((2,1),(3,2)),((-1,1),(-3,2)),
          ((3,2),(4,3)),((2,3),(3,5))]
    for first,w in mats:
        assert first[0]*w[1]-first[1]*w[0]==1
        assert gcd(*w)==1
        for n in (41,81,97,1681):
            # Mix generic tuples with planted exact correlations, using
            # explicit inverse transpose for the latter.
            for j in range(256):
                if j%2==0:
                    orig=[(rng.randrange(-2,3),rng.randrange(-2,3)) for _ in range(4)]
                else:
                    aa=[rng.randrange(-2,3) for _ in range(3)]
                    aa.append(-sum(aa)); b=rng.randrange(-2,3)
                    orig=[(w[1]*a-first[1]*s*b,-w[0]*a+first[0]*s*b)
                          for a,s in zip(aa,signs)]
                ks=[rotate(k,first,w) for k in orig]
                ss=[s*b for (_,b),s in zip(ks,signs)]
                # Avoid asserting an integer equality in the presence of a modular wrap.
                if abs(sum(a for a,_ in ks))>=n or max(ss)-min(ss)>=n: continue
                actual=modular(ks,n)
                assert actual==cont(ks)
                if actual:
                    assert tuple(map(sum,zip(*orig)))==(0,0)
                    assert sum(a*s*b for (a,b),s in zip(ks,signs))==0
                    # Test the common torus metaplectic parity character.
                    assert (sum(a*b for a,b in orig)-sum(a*b for a,b in ks))%2==0
                count+=1; hit+=actual
    # Explicit modular alias beyond sublinear integer lift control. Not a
    # counterexample to the native gap itself; it invalidates a naive modewise equality.
    big=[rotate(k,(1,0),(41,1)) for k in [(1,0),(-1,0),(0,0),(0,0)]]
    assert modular(big,41) and not cont(big)
    return count,hit

def main():
    for n in (3,4,5,6): check_moment(n)
    count,hit=check_fourier()
    print("moment dimensions 3,4,5,6: orbit, all four marginals, Schmidt, correlation, matching PASS")
    print(f"Fourier comparisons {count}; nonzero {hit}; oversized-direction alias boundary PASS")
    print("Finite controls only; no native asymptotic or full top gap numerically certified.")

if __name__=="__main__": main()
