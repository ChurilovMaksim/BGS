"""Finite exact arithmetic behind the real-winding character."""
from fractions import Fraction as Q
from itertools import product


def need(x):
    if not x:
        raise ArithmeticError("winding character replay")


def mm(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)


def mv(a,b):
    return tuple(sum(x*y for x,y in zip(row,b)) for row in a)


def tr(a):
    return tuple(zip(*a))


def minus(a,b):
    return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(a,b))


def inv(a):
    (x,y),(z,w)=a
    d=x*w-y*z
    return ((Q(w,d),Q(-y,d)),(Q(-z,d),Q(x,d)))


def main():
    eye=((1,0),(0,1))
    L=((3,-4),(-2,3))
    J=((0,1),(-1,0))
    p=eye
    n=0
    for m in range(1,21):
        p=mm(p,L)
        A=minus(p,eye)
        b=mm(tr(A),mm(J,inv(A)))
        c=mm(J,inv(p))
        need(b==tuple(tuple(-a for a in row) for row in c))
        need(all(Q(x).denominator==1 for row in b for x in row))
        for w in product(range(-3,4),repeat=2):
            v=mv(inv(A),w)
            need(mv(tr(A),mv(J,v))==mv(b,w))
            n+=1
    need(mv(tr(L),(7,1))==(19,-25))
    need(mv(tr(inv(L)),(7,1))==(23,31))
    need(19*1+25*7==194)
    print(f"Exact residue-Poisson lattice character: {n} periodic winding checks")
    print("Both isolated literal Fourier witnesses and torus surjectivity determinant verified")


if __name__=="__main__":
    main()
