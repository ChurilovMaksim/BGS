#!/usr/bin/env python3
"""Replay finite signed indexing of a rotationally saturated mask.

Uses exact Gaussian integers and logical marks, not W6 orbit amplitudes,
asymptotic Gaussian tails, or the physical BGS form factor.
"""
from fractions import Fraction


def require(condition):
    if not condition:
        raise RuntimeError("Exact finite replay failed")


def re_product(a, b):
    return a[0]*b[0]+a[1]*b[1]


def verify(clock, cubes, coeff):
    require(clock > 0)
    require(len({x for C in cubes for x in C}) == sum(map(len, cubes)))
    require(all(len({x[0] for x in C}) == len(C) for C in cubes))
    directed = {(x, (y[0], (y[1]+j) % clock)) for C in cubes
                for x in C for y in C for j in range(clock)}
    require(len(directed) == clock*sum(len(C)**2 for C in cubes))
    union = directed | {(y, x) for x, y in directed}
    real = lambda x, y: re_product(coeff[x[0]], coeff[y[0]])
    marked = lambda x, y: x[0] == y[0]
    sym = lambda x, y: Fraction(int((x,y) in directed)+int((y,x) in directed), 2)
    s = sum(sym(x,y)*real(x,y) for x,y in union)
    t = sum(sym(x,y)*real(x,y) for x,y in union if marked(x,y))
    squares = sum(real(x,x) for C in cubes for x in C)
    q = sum(sum(real(x,y) for x in C for y in C) for C in cubes)
    require((s,t,s-t) == (clock*q,clock*squares,clock*(q-squares)))


if __name__ == "__main__":
    for m in range(2, 15):
        coeff = [(j*j-3, (-1)**j*(m-j)) for j in range(5)]
        verify(m, [[(0,0),(1,0),(2,m-1)],[(0,m-1),(2,0),(3,0)],[(1,1),(4,1)]], coeff)
    print("Rotation saturation exact finite indexing: 13/13")
