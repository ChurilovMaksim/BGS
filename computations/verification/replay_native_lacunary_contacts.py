#!/usr/bin/env python3
"""Exact finite coordinate controls for affine tests across opaque native-style gaps."""
from fractions import Fraction as Q
from itertools import product
import json
import random

def need(ok):
    if not ok: raise ArithmeticError("lacunary island replay failed")

def zero(n):
    return [[Q(0) for _ in range(n)] for _ in range(n)]

def accum(o,p,w):
    o[p[-1]][p[0]]+=w

def test_case(n,F,G,shifts):
    # Short edges at (0,1), (2,3), (3,4); the true opaque edge is (1,2).
    cross=((0,3),(1,4),(1,2))
    universe=range(n)
    raw=[zero(n) for _ in range(8)]
    framed=[zero(n) for _ in range(8)]
    classes=[0]*8
    for p in product(universe,repeat=5):
        h=sum((1<<j) for j,(i,k) in enumerate(cross) if (p[k]-p[i])%n==shifts[j])
        w=F[p[1]][p[0]]*G[p[2]][p[1]]*F[p[3]][p[2]]*F[p[4]][p[3]]
        accum(raw[h],p,w)
        classes[h]+=1
    for a,b in product(universe,repeat=2):
        gap=G[b][a]
        short=[zero(n) for _ in range(8)]
        for ex,c,ey in product(universe,repeat=3):
            p=(ex,a,b,c,ey)
            h=sum((1<<j) for j,(i,k) in enumerate(cross) if (p[k]-p[i])%n==shifts[j])
            accum(short[h],p,F[a][ex]*F[c][b]*F[ey][c])
        for h,x,y in product(range(8),universe,universe):
            framed[h][y][x]+=gap*short[h][y][x]
    need(framed==raw)
    # An exact independent affine-poset inversion at the observable level.
    closure=[zero(n) for _ in range(8)]
    for h,x,y in product(range(8),universe,universe):
        closure[h][y][x]=sum(raw[g][y][x] for g in range(8) if (g&h)==h)
    for h,x,y in product(range(8),universe,universe):
        z=sum((-1)**((g^h).bit_count())*closure[g][y][x]
              for g in range(8) if (g&h)==h)
        need(z==raw[h][y][x])
    return sum(classes)

def reflector(u):
    n=len(u)
    e=sum(z*z for z in u)
    return [[Q(i==j)-Q(2*u[i]*u[j],e) for j in range(n)] for i in range(n)]

def main():
    q=random.Random(137)
    cases=paths=checks=0
    for n in (3,5,7):
        U=reflector(list(range(1,n+1)))
        V=reflector([1]+list(range(3,n+2)))
        for _ in range(12):
            sh=[q.randrange(n) for _ in range(3)]
            paths+=test_case(n,U,V,sh)
            cases+=1
            checks+=8*n*n
    print(json.dumps({"exact_lacunary_cases":cases,"exact_signed_paths":paths,
                      "exact_matrix_position_inversions":checks,
                      "scope":"rational synthetic matrices, not native large-N dynamics"},indent=2))
if __name__=="__main__":main()
