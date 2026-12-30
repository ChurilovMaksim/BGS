#!/usr/bin/env python3
"""Finite constituent checks only, no native limit or HJ proof."""
from fractions import Fraction as F
from itertools import permutations
from math import gcd
import random


def require(c, label):
    if not c:
        raise RuntimeError(label)


def det(M):
    n=len(M)
    ans=0
    for p in permutations(range(n)):
        sign=(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        prod=1
        for i,j in enumerate(p):
            prod*=M[i][j]
        ans+=sign*prod
    return ans

rng=random.Random(31044)
count=0
for a,b in [(3,5),(5,7),(9,11),(7,25),(11,19),(15,17)]:
    N=a*b
    require(gcd(a,b)==1, 'coprime')
    require(F(N)*F(4,a)*F(4,b)==16, 'critical exact mixed step')
    for k in range(1,4):
        A=[[[rng.randint(-4,4) for _ in range(a)] for _ in range(a)] for l in range(k)]
        B=[[[rng.randint(-4,4) for _ in range(b)] for _ in range(b)] for l in range(k)]
        def V(x,y):
            return sum(A[l][x%a][y%a]*B[l][x%b][y%b] for l in range(k))
        for trial in range(9):
            x,y=rng.randrange(N),rng.randrange(N)
            R=[[V(x+4*b*i+4*a*j,y) for j in range(k+1)] for i in range(k+1)]
            require(det(R)==0, 'exact arbitrary CRT Schmidt section')
            count+=1

# exact polynomial action finite differences and Vandermonde determinants
for a,b in [(3,5),(7,11),(13,19),(37,41)]:
    N=a*b; s=F(4,a); t=F(4,b); X=F(37,71); Y=F(9,53)
    for r in range(4):
        def S(x):return -(3*x*x-2*x*(Y+r)+3*(Y+r)**2)/8
        for i in range(4):
            for j in range(4):
                delta=N*(S(X+i*s+j*t)-S(X+i*s)-S(X+j*t)+S(X))
                require(delta==-12*i*j, 'bare mixed phase integer')
q=F(3,2)
for d in range(2,7):
    M=[[q**(i*j) for j in range(d)] for i in range(d)]
    val=F(1)
    for i in range(d):
        for j in range(i+1,d):val*=q**j-q**i
    require(det(M)==val and val!=0, 'Vandermonde nonzero')
# First-order phase curvature frequency multipliers without pi factor.
require(F(4)*F(25,4)**2/F(800)==F(25,128), 'XX Fourier coefficient/pi')
require(F(4)*F(25,4)*F(1,4)/F(800)==F(1,128), 'XY Fourier coefficient/pi')
for n1 in range(9):
    for n2 in range(9):
        for n3 in range(9):
            m=n1+n2+n3
            re=n1+2*n2+n3
            im=-n1+n3
            require(re>=m and re*re+im*im>=m*m, 'extreme branch')
print(f'PASS {count} exact CRT low-rank section determinants; 256 bare mixed phase identities; 5 Vandermonde cases; 2 rational Fourier multipliers; 729 branch-count inequalities. Scope: finite algebra only.')
