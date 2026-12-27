#!/usr/bin/env python3
"""Finite exact modular graph and positive covariance controls for 1818.
Gaussian annulus and actual native log-time analysis remain analytic.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product
from fractions import Fraction as F
import random
rng=random.Random(1818)
checks=0
for r,q in ((2,2),(2,3),(2,5),(2,7),(2,11),(2,17),(2,41),(3,2),(3,3),(3,5),(4,2),(4,3)):
    signs=(1,)*r+(-1,)*r
    pts=[]
    for first in product(range(q),repeat=2*r-1):
        last=sum(s*x for s,x in zip(signs,first))%q
        pt=first+(last,)
        assert sum(s*x for s,x in zip(signs,pt))%q==0
        pts.append(pt)
    assert len(pts)==q**(2*r-1)
    for omitted in range(2*r):
        assert len({p[:omitted]+p[omitted+1:] for p in pts})==len(pts)
    for leg in range(2*r):
        counts=[sum(p[leg]==x for p in pts) for x in range(q)]
        assert all(c==q**(2*r-2) for c in counts)
    checks+=len(pts)
# Row Schur annulus exponents bounded by the b<=1 worst-case 6-dimensional
# integer powers; finite rational bound only, not the analytic infinite sum.
x=F(1)
for j in range(1,9):x+=F(2**(6*j),2**(4**(j-1)))
assert x<2**16
# Exact rational tight frame on each qubit (two rational orthonormal bases).
V=((F(1),F(0)),(F(0),F(1)),(F(3,5),F(4,5)),(F(-4,5),F(3,5)))
def proj(v):return tuple(tuple(a*b for b in v)for a in v)
def kron(A,B):return tuple(tuple(A[i][j]*B[k][l] for j in range(len(A)) for l in range(len(B)))for i in range(len(A))for k in range(len(B)))
def plus(A,B):return tuple(tuple(a+b for a,b in zip(u,v))for u,v in zip(A,B))
def scale(A,a):return tuple(tuple(a*v for v in u)for u in A)
def sub(A,B):return plus(A,scale(B,-1))
def eye(n):return tuple(tuple(F(int(i==j))for j in range(n))for i in range(n))
def zero(n):return scale(eye(n),0)
Ps=[proj(v)for v in V];assert scale(plus(plus(Ps[0],Ps[1]),plus(Ps[2],Ps[3])),F(1,4))==scale(eye(2),F(1,2))
for rep in range(12):
    O=zero(16);D=zero(16);free=zero(8)
    for a,b,c in product(range(4),repeat=3):
        left=kron(kron(Ps[a],Ps[b]),Ps[c]);dep=rng.randrange(4)
        free=plus(free,scale(left,F(1,64)))
        O=plus(O,scale(kron(left,Ps[dep]),F(1,64)))
        D=plus(D,scale(kron(left,sub(eye(2),Ps[dep])),F(1,64)))
    assert free==scale(eye(8),F(1,8))
    assert plus(O,D)==scale(eye(16),F(1,8))
    assert sum(O[i][i]for i in range(16))==1
    # D is explicitly a positive mixture of tensor rank-one complementary
    # projections: verify the two-dimensional complements exactly.
    for i in range(4):
        assert sub(eye(2),Ps[i])==Ps[i^1]
# integer rank arithmetic after spectral good covariance mass >= 1/2
for N in range(2,70):
    for H in range(1,24):
        r=(N**3+2*H-1)//(2*H)
        assert 2*H*r>=N**3 and (r==0 or 2*H*(r-1)<N**3)
print('PASS',checks,'exact modular SUM records; 12 exact rational tight-frame dependent-leg covariances; dyadic annulus and cubic rank arithmetic')
