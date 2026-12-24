#!/usr/bin/env python3
"""Exact arithmetic controls for the prescribed-order high-dimensional theorem.
Analytic argument (metric integration and collision counting) is separate.
"""
from fractions import Fraction


def require(c,label):
    if not c:
        raise RuntimeError(label)


def mul(a,b,q=None):
    v=tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))
            for i in range(2) for j in range(2))
    return v if q is None else tuple(x%q for x in v)


def mpow(a,m,q):
    r=(1,0,0,1)
    while m:
        if m&1:r=mul(r,a,q)
        a=mul(a,a,q);m//=2
    return r


def main():
    p=59;A=(1,12,12,145)
    require(A[0]*A[3]-A[1]*A[2]==1 and A[0]+A[3]>2,'hyperbolic integral lift')
    require(mpow(A,60,p)==(1,0,0,1),'norm-one order')
    for ell in (2,3,5):
        require(mpow(A,60//ell,p)!=(1,0,0,1),'primitive order')
    q=p*p
    a,b,c,d=mpow(A,60,q)
    require(((a-1)//p,b//p,c//p,(d-1)//p)==(21,26,26,38),'depth-one matrix')
    require((21*38-26*26)%p==4,'depth determinant')
    J=(-72,12,12,72)
    require(mul(J,J)==(5328,0,0,5328),'quadratic norm ring')
    require(pow(5328%p,(p-1)//2,p)==p-1,'unramified field')
    require((1-5328)%p==42 and pow(42,(p-1)//2,p)==p-1,'opposite norm class')
    require((2*888)%p!=0,'trace pairing row map')
    for r in range(2,31):
        M=4*r;B=M+3;gamma=Fraction(1,100*r)
        g=1000*(B+M+10)*(r+1);d=2*g
        require(Fraction(g,200)>B*(r-1)+3,'all-low exponent')
        require(d>B*r+5,'special count')
        for h in range(1,r+1):
            for l in range(r-h+1):
                for s in range(r-h-l+1):
                    exponent=1-d+(2*B-1)*l+M*h+gamma*(h+2*s-1)
                    require(exponent < -2,'Schur exponent bound')
    print('PASS: explicit p=59 norm-one lift, trace pairing and exact exponent inequalities r=2..30')


if __name__=='__main__':
    main()
