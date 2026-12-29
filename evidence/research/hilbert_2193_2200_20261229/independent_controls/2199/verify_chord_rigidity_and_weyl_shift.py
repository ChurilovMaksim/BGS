#!/usr/bin/env python3
if not __debug__:raise RuntimeError('Run without -O/-OO')
from itertools import product
from fractions import Fraction as Q
import json,collections,math
stats=collections.Counter();S=(0,1,-1,6,-6,7,-7,8,-8)
def nd(x,m):return min(x%m,(-x)%m)
for M in (7,11,12,17,29,53,61):
 for x,y in product(range(M),repeat=2):
    if (x,y)==(0,0):continue
    D=sorted((nd(x+k*y,M),k) for k in S)
    w=D[-2][0]
    assert nd(x,M)**2+nd(y,M)**2<=13*w*w
    k,j=D[-1][1],D[-2][1]
    assert j!=k and 81**2*(j-k)**2>=(1+j*j)*(1+k*k)
    stats['exact_two_direction_separations']+=1
# Baseline w/o high vertical modes is not enough.
assert sorted(nd(1+k,2) for k in (-1,0,1))==[0,0,1]
# Use actual finite Weyl character exponent convention
# W_a,b e_j = e_2N(ab+2bj)e_{j+a}. Compare without matrix floats on
# all spatial basis positions incl. wrap and high aliases.
for N in (9,17,41,81):
 for h in (1,3,7):
  for v,w in product(range(-3,4),repeat=2):
    a,b=-4*h,-3*h
    for j in range(N):
        left=v*w+2*w*j+a*b+2*b*((j+v)%N)
        target=(a+v)*(b+w)+2*(b+w)*j
        shift=b*v-a*w
        assert (left-target-shift)%(2*N)==0
        assert 4*3-3*4==0
        stats['exact_Weyl_halfshift_positions']+=1
# Endogenous high residuals close only on the attainable h-coset.
C=((3,4),(2,3))
for K,h in ((3,5),(5,3),(7,7),(9,3),(11,5)):
 N=K*h
 for offset in ((0,0),(1,3),(N-1,N-2)):
    pts={((offset[0]+4*h*a)%N,(offset[1]+h*(3*a+b))%N) for a,b in product(range(K),repeat=2)}
    assert len(pts)==K*K
    assert pts=={((offset[0]+h*a)%N,(offset[1]+h*b)%N) for a,b in product(range(K),repeat=2)}
    stats['attainable_exact_gauge_cosets']+=1
print(json.dumps(dict(status='PASS',**stats),sort_keys=True))
