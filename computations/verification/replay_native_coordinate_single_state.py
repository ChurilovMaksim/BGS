#!/usr/bin/env python3
"""Exact finite controls: coordinate-phase marking and shifted positive clock filters."""
from fractions import Fraction as Q
from itertools import product
import json

def need(ok):
    if not ok:
        raise ArithmeticError("native-coordinate bridge control failed")

def integration():
    sign=((1,1,1,1),(1,-1,1,-1),(1,1,-1,-1),(1,-1,-1,1))
    phases=((1,0),(0,1),(-1,0),(0,-1))
    total=[[Q(0) for i in range(4)] for j in range(4)]
    triples={}
    degree_one=[Q(0) for i in range(4)]
    n=0
    for z in product(phases,repeat=4):
        y=[Q(sum(row[k]*z[k][0] for k in range(4))**2+
             sum(row[k]*z[k][1] for k in range(4))**2,4) for row in sign]
        need(sum(y)==4)
        for j,k in product(range(4),repeat=2):
            total[j][k]+=y[j]*y[k]
        for j,k,l in product(range(4),repeat=3):
            triples[j,k,l]=triples.get((j,k,l),Q(0))+y[j]*y[k]*y[l]
        for j in range(4):
            degree_one[j]+=y[j]
        n+=1
    need(all(t==n for t in degree_one))
    need(all(total[j][k]/n == 1+int(j==k)-Q(1,4)
             for j,k in product(range(4),repeat=2)))
    need(all((triples[j,k,l]/n).denominator>0 for j,k,l in triples))
    # Three exact higher moments, for label multiplicities [3], [2,1], [1,1,1].
    values=[triples[k]/n for k in ((0,0,0),(0,0,1),(0,1,2))]
    need(values==[Q(4),Q(1),Q(1,2)])
    return {"phase_assignments":n,"exact_second_moments":16,
            "exact_third_moments":64,"representative_third":list(map(str,values))}

def shifted_filter():
    ntests=0; btests=0
    for n in (7,19,23,37):
        for L in range(2,n//2+1):
            for m in (-1001,-33,-2,0,1,12,10000000001003):
                rhs=sum((1-Q(abs(k),L))*int((m+k)%n==0) for k in range(1-L,L))
                need(0<=rhs<=1)
                for H in (L,L+1,2*L,3*L+1,7*L):
                    count=sum(1 for k in range(m,m+H) if k%n==0)
                    need(Q(count,H)<=Q(2,L))
                    btests+=1
                ntests+=1
    return {"exact_shifted_triangle_filters":ntests,"exact_block_covers":btests}

if __name__=="__main__":
    print(json.dumps({**integration(),**shifted_filter()},indent=2))
