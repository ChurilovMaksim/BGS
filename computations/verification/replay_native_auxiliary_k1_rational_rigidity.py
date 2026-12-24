#!/usr/bin/env python3
"""Exact finite arithmetic replay for auxiliary K=1 rational phase rigidity.

This checks the metaplectic residues, base congruences and concrete lifting
instances. It is not a proof of Lindemann--Weierstrass, nor of all d lifting.
"""
from collections import Counter

L = ((3,-4),(-2,3))
I = ((1,0),(0,1))


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def mul(A,B,mod=None):
    C = tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    return C if mod is None else tuple(tuple(x % mod for x in row) for row in C)


def power(A,n,mod=None):
    R = I
    while n:
        if n & 1:
            R = mul(R,A,mod)
        n >>= 1
        A = mul(A,A,mod)
    return R


def sub(A,B):
    return tuple(tuple(A[i][j]-B[i][j] for j in range(2)) for i in range(2))


def det(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]


def main():
    # Let A=2alpha,D=2delta, both 0 or 1. Exponent numerator is integral.
    expected={(0,1):{0:4,3:2,7:2},(1,1):{0:4,3:2,7:2},
              (0,0):{1:2,5:2,6:4},(1,0):{1:2,5:2,2:4}}
    for (A,D),counts in expected.items():
        c=Counter((1-D*D-2*D*r-3*r*r-4*A*r)%8 for r in range(8))
        require(c==Counter(counts),f'Gauss residues {(A,D)}')
    require(power(L,3,7)==I and det(sub(L,I))%7!=0,'modulo seven order 3')
    B=sub(power(L,5),I)
    require(all(x%41==0 for row in B for x in row),'L^5-I divisible by 41')
    B0=tuple(tuple(x//41 for x in row) for row in B)
    require(B0==((82,-116),(-58,82)) and det(B0)==-4,'base lifting matrix')
    for d in range(1,5):
        require(det(sub(power(L,d,41),I))%41!=0,f'no smaller period {d} modulo41')
    # Finite examples of the two-primary Smith exponents at 41. The
    # general binomial lifting proof is separate in the analytic source.
    for a in range(6):
        for b in (1,2,3,7,11,17,40):
            d=5*(41**a)*b
            q=41**(a+1)
            C=sub(power(L,d,41*q),I)
            require(all(x%q==0 for row in C for x in row),f'divisibility d={d}')
            D=tuple(tuple((x//q)%41 for x in row) for row in C)
            require(det(D)%41!=0,f'normalized unit d={d}')
    print('PASS: four exact Gauss residue counts; mod-7 period; base 41 matrix; 42 finite 41-primary lifting instances')


if __name__ == '__main__':
    main()
