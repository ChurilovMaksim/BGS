#!/usr/bin/env python3
"""Exact finite cyclotomic Fourier overwrite/swap and excluded-record counts.
Synthetic scalar arrays, not models asserted to arise from a native U."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product,combinations

# Exact Q(omega), omega^2+omega+1=0, complex conjugation omega->omega^2.
def Z(a,b=0):return (F(a),F(b))
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]-a[1]*b[1])
def scale(c,a):return (c*a[0],c*a[1])
def conj(a):return (a[0]-a[1],-a[1])
def norm(a):return mul(a,conj(a))[0]
def gs(xs):
    ans=Z(0)
    for a in xs:ans=add(ans,a)
    return ans
roots=(Z(1),Z(0,1),Z(-1,-1))
def hat(A,G,m):return {w:scale(F(1,len(G)),gs(scale(A[b],roots[sum(a*c for a,c in zip(b,w))%3]) for b in G)) for w in G}


def tests():
    ct=swapct=counts=0
    for m in (2,3,4):
        G=tuple(product(range(3),repeat=m));o=(0,)*m;M=len(G)
        amp={b:(sum((i+1)*x for i,x in enumerate(b))+1)%4 for b in G};A={b:amp[b]**2 for b in G};H=hat(A,G,m)
        for a in (0,2,5,9):
            B=dict(A);B[o]=a;K=hat(B,G,m);delta=F(a-A[o],M)
            assert all(K[w]==add(H[w],Z(delta)) for w in G)
            assert sum(norm(sub(K[w],H[w])) for w in G)==M*delta**2
            assert all(K[tuple(-x%3 for x in w)]==conj(K[w]) for w in G)
            assert gs(K.values())==Z(a)
            ct+=1
            for d in range(1,m//2+1):
                k=m//d
                def good(w):
                    vs=[w[i*d:(i+1)*d] for i in range(k)]
                    return all(any(v) for v in vs) and all(vs[i]!=vs[j] and vs[i]!=tuple(-x%3 for x in vs[j]) for i,j in combinations(range(k),2))
                excl=[w for w in G if not good(w)];assert len(excl)<=F(k*k*M,3**d)
                assert abs(delta*len(excl))<=F(9*k*k,3**d)
                for r in (F(0),F(1,2),F(9,10),F(1)):
                    Dwt=sum(abs(delta)*r**sum(c!=0 for c in w[:d]) for w in G if good(w))
                    assert Dwt<=F(9,3**d)*(1+2*r)**d;counts+=1
        bstar=next(b for b in G if b!=o and A[b]<=3);B=dict(A);B[o],B[bstar]=B[bstar],B[o];K=hat(B,G,m);delta=F(A[bstar]-A[o],M)
        assert sorted(A.values())==sorted(B.values()) and all(K[w]==add(H[w],scale(delta,sub(Z(1),roots[sum(a*c for a,c in zip(bstar,w))%3]))) for w in G)
        assert sum(norm(sub(K[w],H[w])) for w in G)==2*M*delta**2;swapct+=1
    print(f"Pin single-point information checks: {ct} exact Fourier overwrite and ℓ² identities, {swapct} exact distribution-preserving exchanges, {counts} excluded-sign-record and weighted-disk bounds.")

if __name__=='__main__':tests()
