#!/usr/bin/env python3
"""Exact finite controls: character orbit arithmetic and Fourier intensity
covariance. No native pressure or W1 limit is inferred from this replay."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from functools import reduce
from fractions import Fraction
import random

L=((3,-2),(-4,3));I=((1,0),(0,1))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def ma(A,B):return tuple(tuple(a-b for a,b in zip(u,v)) for u,v in zip(A,B))
def mv(A,x):return tuple(sum(a*b for a,b in zip(u,x)) for u in A)
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def adj(A):return ((A[1][1],-A[0][1]),(-A[1][0],A[0][0]))
def add(a,b):return tuple((x+y)%4 for x,y in zip(a,b))
def za(a,b):return tuple(x+y for x,y in zip(a,b))
def zm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return a[0],-a[1]
def zsum(xs):return reduce(za,xs,(0,0))
def char(u,x):return ((1,0),(0,1),(-1,0),(0,-1))[sum(a*b for a,b in zip(u,x))%4]
def norm2(a):return sum(x*x for x in a)
def arithmetic():
    powers=[I]
    for _ in range(100):powers.append(mm(powers[-1],L))
    count=0;bad=0;small=[]
    for m in range(1,101):
        A=ma(powers[m],I);D=abs(det(A))
        for k in product(range(-4,5),repeat=2):
            if k==(0,0):continue
            for d in range(1,m//2+1):
                if m%d:continue
                num=mv(adj(A),mv(ma(powers[d],I),k))
                trivial=all(x%D==0 for x in num)
                count+=1
                if trivial:
                    small.append((m,k,d));bad+=1
                    assert m<=4
    print(f"Exact character orbit divisibility: {count} proper-divisor checks up to period 100, {bad} small-period exceptions (all m≤4 for tested k).")

def covariance():
    rng=random.Random(3017);G=list(product(range(4),repeat=2));count=0
    for _ in range(20):
        f={x:(rng.randrange(-5,6),rng.randrange(-5,6)) for x in G}
        F={u:zsum(zm(w,conj(char(u,x))) for x,w in f.items()) for u in G}
        for k in G:
            left=zsum(zm(F[add(u,k)],conj(F[u])) for u in G)
            right=zsum(zm((norm2(z),0),conj(char(k,x))) for x,z in f.items())
            assert left==tuple(len(G)*v for v in right)
            count+=1
    print(f"Exact shifted covariance: {count} Gaussian-integer Fourier/physical sums.")
if __name__=="__main__":
    arithmetic();covariance()
