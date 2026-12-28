#!/usr/bin/env python3
"""Independent finite controls for private direction counting, pure
transposition normal closure, and separated two-dominant-term secular scales.
The inherited high-dimensional arithmetic/monodromy remains analytic.
"""
if not __debug__: raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import permutations, product, combinations
from math import comb, factorial
from fractions import Fraction

def main():
    for n in range(1,151):
        private=41**(2*(n-1))
        lower=sum(comb(41**m,2) for m in range(1,n))
        assert lower<private
        if n>1: assert 3360*lower<1681*private
    # A simple exact adversary: counting needs strict inequality; all private
    # directions could be hit if both counts coincide.
    private=set(range(12))
    assert private-{x for x in range(11)}=={11}
    assert not private-{x for x in range(12)}
    def comp(a,b):return tuple(a[i] for i in b)
    def inv(a):return tuple(a.index(i) for i in range(len(a)))
    def swap(n,i,j):p=list(range(n));p[i],p[j]=p[j],p[i];return tuple(p)
    def close(gens,n):
        e=tuple(range(n));s={e};front=[e]
        while front:
            h=front.pop()
            for x in gens:
                k=comp(h,x)
                if k not in s:s.add(k);front.append(k)
        return s
    class_checks=0
    for n in range(3,8):
        allp=tuple(permutations(range(n)));t=swap(n,0,1)
        allconj={comp(comp(p,t),inv(p)) for p in allp}
        assert allconj=={swap(n,i,j) for i,j in combinations(range(n),2)}
        assert close(allconj,n)==set(allp)
        class_checks+=len(allp)
    # Explicit matrix-coefficient scale check for a small matrix with all leading
    # minors nonzero. We use exact rational polynomial coefficients, not floating roots.
    M=((2,1,1),(3,4,1),(1,2,5))
    def det(a):
        s=0
        for p in permutations(range(len(a))):
            sign=(-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])
            x=sign
            for i,j in enumerate(p):x*=a[i][j]
            s+=x
        return s
    lead=[1]+[det(tuple(tuple(M[i][j] for j in range(k)) for i in range(k))) for k in (1,2,3)]
    assert lead==[1,2,5,24]
    s=(7,3,-2);t=(-3,2,1);N=len(s);checks=0
    for k in range(1,N+1):
        for sub in combinations(range(N),k):
            if sub!=tuple(range(k)):
                assert sum(s[j] for j in sub)<sum(s[:k])
        # At z=T^{s_k} times a transverse power, only k−1,k have the
        # same largest T-exponent in the character polynomial; all others lower.
        ex=[sum(s[:i])+(N-i)*s[k-1] for i in range(N+1)]
        assert {i for i,v in enumerate(ex) if v==max(ex)}=={k-1,k}
        for Y in (Fraction(3,5),Fraction(4,3),Fraction(-2,3),Fraction(3)):
            rk=Fraction(lead[k],lead[k-1])*Y**t[k-1]
            # Leading normalized two-term polynomial at that exact root is zero.
            a=(-1)**(k-1)*lead[k-1]*Y**sum(t[:k-1])*rk**(N-k+1)
            b=(-1)**k*lead[k]*Y**sum(t[:k])*rk**(N-k)
            assert a+b==0;checks+=1
    # If a lower-level wall were coincident, two simple scalar quadratics could
    # both branch at the same transverse point. This is precisely excluded by
    # distinct highest private direction, not by high-level uniqueness alone.
    # Two identical formal wall normals are parallel even across dimensions.
    normal=(2,3); coincident=(4,6); separated=(3,2)
    w=(3,-2)
    dot=lambda u,v:sum(a*b for a,b in zip(u,v))
    assert dot(normal,w)==dot(coincident,w)==0 and dot(separated,w)!=0
    print(f'PASS 150 exact geometric counts; {class_checks} transposition conjugations; all generated symmetric factors n=3..7; {checks} exact separated-scale coefficient controls; count-equality and coincident-wall adversaries.')

if __name__ == "__main__":
    main()
