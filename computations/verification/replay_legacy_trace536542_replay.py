if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from itertools import product
from math import sin,pi,sqrt
# Bare optimizer finite permutation endpoint and Chebyshev trace period.
def matmul(A,B):return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
T=[[3,2],[4,3]];P=[[1,0],[0,1]]
for j in range(1,7):
 P=matmul(P,T)
 if j in (5,6):
  N=41 if j==5 else 5
  assert all((P[i][k]-int(i==k))%(2*N)==0 for i,k in product(range(2),repeat=2))
# Dyadic routes: exhaustive small R bounds, stay shell and load.
routes=0
for R in range(1,11):
 for union in (False,True):
  r=R//2 if not union else (R//2)//2
  V=[(x,y) for x,y in product(range(-R,R+1),repeat=2) if max(abs(x),abs(y))>r]
  A=list(range(R//2+1,R+1));load={}
  for x,y in V:
   for a,b in product(A,repeat=2):
    v=(x,y);path=[v]
    def line(x1,y1):
     x0,y0=path[-1]
     while x0!=x1:x0+=1 if x1>x0 else -1;path.append((x0,y0))
     while y0!=y1:y0+=1 if y1>y0 else -1;path.append((x0,y0))
    if abs(y)>=abs(x):line(a,y);line(a,b)
    else:line(x,b);line(a,b)
    assert len(path)-1<=4*R and all(max(abs(p),abs(q))>r for p,q in path)
    for u,w in zip(path,path[1:]):
     assert (abs(u[1]) if w[0]!=u[0] else abs(u[0]))>Q(R,4)
     edge=tuple(sorted((u,w)));load[edge]=load.get(edge,0)+1
    routes+=1
  assert max(load.values(),default=0)<=21*R*len(A)**2
# Hyperbolic uncertainty constants exact rational.
assert Q(72)*Q(201,10**14)<Q(1,8)
assert Q(54,500)<Q(1,8)
assert 8*20**2*(2*15**2)*8//4 <3*10**6
assert Q(13,10)*10**24*Q(2,10**18)**2<Q(1,10**10)
assert 4*(Q(225,10**5)+Q(2,1000))<Q(1,50)
assert Q(14*10**6*128000000,10**15)==Q(1792,1000)
print(dict(dyadic_routes=routes,periods='5@41,6@5',uncertainty_constants='pass'))
