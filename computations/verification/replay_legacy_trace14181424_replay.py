if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product, combinations
from math import ceil
import sympy as S
# exact diagonal-compression Gram from rational orthogonal matrices
R=S.Matrix([[F(3,5),F(-4,5)],[F(4,5),F(3,5)]])
I2=S.eye(2); U=S.kronecker_product(R,R)
count=0
for n in range(1,5):
 for idx in combinations(range(4),n):
    V=U[:,list(idx)];P=V*V.T;G=P.multiply_elementwise(P)
    assert P*P==P and S.trace(P)==n
    assert all(sum(G[i,j] for j in range(4))==P[i,i] for i in range(4))
    assert G.rank()>=n
    count+=1
print('exact projection Gram rank',count)
# multilinear scalar response Cayley via rational complex unit-circle nodes
z=[S.Integer(1),F(3,5)+S.I*F(4,5),F(5,13)+S.I*F(12,13)]
count=0
for u,v in product(z,z):
    assert S.simplify(u*S.conjugate(u))==1
    f=lambda a:S.I*(1-a)/(1+a)
    k=2*v/((1+u)*(1+v))
    if u!=v: assert S.simplify((f(u)-f(v))/(u-v)*S.I*v-k)==0
    assert S.simplify(k*S.conjugate(k))>=S.Rational(1,4)
    count+=1
print('Cayley multiplier checks',count)
# exact radial exponents enumeration, repeated dyadic endpoints and rank increments
count=0
for N in range(1,13):
 for D in range(1,2*N+1):
    r=lambda k:max(k,2*k-D)
    for k in range(N+1):
      if r(k)>N:continue
      assert sum(2-r(i)+r(i-1) for i in range(1,k+1))==min(k,D)
      count+=1
print('ordered dyadic exponent',count)
# exact greedy sign construction
def norm(x): return sum(a*a for a in x)
count=0
for a,b,c,d in product(range(-2,3),repeat=4):
    C=(a,b);S1=(c,d);S2=(b,c);S3=(d,a)
    s=C
    for v in [S1,S2,S3]:
        plus=tuple(x+y for x,y in zip(s,v));minus=tuple(x-y for x,y in zip(s,v))
        assert norm(plus)+norm(minus)==2*(norm(s)+norm(v))
        s=max([plus,minus],key=norm)
    assert norm(s)>=norm(C)+sum(norm(v) for v in [S1,S2,S3])
    count+=1
print('greedy sign lower',count)
# exact bin convolution Young and pair-offset accounting (finite rational circular cells)
count=0
for ns in product(range(4),repeat=5):
    if not any(ns):continue
    C=sum(n*n for n in ns)
    for h in range(5):
        assert sum(ns[i]*ns[(i+h)%5] for i in range(5))<=C
    count+=1
print('cyclic occupancy shifts',count)
