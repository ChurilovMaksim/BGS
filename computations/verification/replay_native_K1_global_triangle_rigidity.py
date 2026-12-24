#!/usr/bin/env python3
"""Finite arithmetic controls for the global K=1 triangle phase-rigidity argument.

Checks exact normalized triangle homometry in F_7^2, non-root-of-unity
obstruction modulo Phi_7, and the corresponding finite rectangle control
in F_3^2. The analytic isolation, LW and Fourier argument are separate.
"""
from collections import Counter
from itertools import combinations


def require(c, label):
    if not c:
        raise ArithmeticError(label)


def add(a,b,p):
    return ((a[0]+b[0])%p,(a[1]+b[1])%p)


def sub(a,b,p):
    return ((a[0]-b[0])%p,(a[1]-b[1])%p)


def translated(S,t,p,sgn=1):
    return frozenset(add((sgn*x[0],sgn*x[1]),t,p) for x in S)


def differences(S,p):
    return Counter(sub(a,b,p) for a in S for b in S if a!=b)


def homometry(p,S):
    D=differences(S,p)
    pts=[(x,y) for x in range(p) for y in range(p)]
    expected={translated(S,t,p,s) for t in pts for s in (-1,1)}
    valid=[]
    for subset in combinations([x for x in pts if x!=(0,0)],len(S)-1):
        T=frozenset(((0,0),)+subset)
        if differences(T,p)==D:
            require(T in expected,f'homometry p={p}, T={T}')
            valid.append(T)
    return len(valid)


def main():
    S=frozenset(((0,0),(1,0),(0,1)))
    D=differences(S,7)
    require(len(D)==6 and set(D.values())=={1},'six distinct differences')
    require(homometry(7,S)==6,'triangle class count')
    # (2+z^{-1})/(2+z) cannot be any of the 14 roots of unity in Q(z), z^7=1.
    # A polynomial of degree at most 6 is divisible by Phi_7 precisely when
    # all seven coefficients are equal. Check both signs and every exponent.
    for sign in (-1,1):
        for k in range(7):
            c=[0]*7;c[0]+=2;c[6]+=1;c[k]-=sign*2;c[(k+1)%7]-=sign
            require(len(set(c))>1,f'reflection ratio {sign}, {k}')
    # Reflection at d followed by the exact double-repeat would require
    # R(z)^2/R(z^2) to be a root of unity; its explicit numerator and
    # denominator below have different cyclic patterns modulo Phi_7.
    A=[9,4,4,0,0,2,8]; B=[9,8,2,0,0,4,4]
    for sign in (-1,1):
        for k in range(7):
            c=[A[j]-sign*B[(j-k)%7] for j in range(7)]
            require(len(set(c))>1,f'double-repeat reflection ratio {sign}, {k}')
    R=frozenset(((0,0),(1,0),(0,1),(1,1)))
    require(sorted(differences(R,3).values())==[1,1,1,1,2,2,2,2],'rectangle differences')
    require(homometry(3,R)==4,'rectangle class count')
    require((3-1)*(3-1)-(-4)*(-2)==-4,'det(L-I)')
    require(41%3!=0 and 41%2!=0,'coprime scalar orders')
    print('PASS: exact triangle and rectangle difference geometry; reflection and double-repeat ratio rejected at all 14 cyclotomic roots; determinant and coprimality')


if __name__ == '__main__':
    main()
