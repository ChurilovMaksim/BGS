"""Exact finite determinant check for singular-spectrum obstruction."""
from fractions import Fraction as F
from itertools import product, permutations

def need(ok):
    if not ok: raise ArithmeticError("rare kick determinant replay")
def det(A):
    return sum((-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p))) *
               prod(A[i][p[i]] for i in range(len(p))) for p in permutations(range(len(A))))
def prod(xs):
    p=F(1)
    for x in xs:p*=x
    return p
n=0
for N,k in product(range(3,8),range(2,7)):
    eps=F(1,k+3);p0=1-eps
    C=[[p0*int(i==j)+eps*int((i-j)%N==1) for j in range(N)] for i in range(N)]
    # One-direction kick has exact cyclic product p0^N−(−eps)^N.
    need(det(C)==p0**N-(-eps)**N)
    n+=1
print(f'exact rare-kick cyclic determinant checks: {n}')
