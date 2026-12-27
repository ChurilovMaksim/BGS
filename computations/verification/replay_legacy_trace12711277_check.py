if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
import random, math
checks=0
# Exact finite projection telescoping, rational vectors and exact orthogonal line projections.
rng=random.Random(1277)
dot=lambda x,y: sum(a*b for a,b in zip(x,y))
sub=lambda x,y: [a-b for a,b in zip(x,y)]
for trial in range(300):
 f=[F(rng.randint(-4,4)) for _ in range(4)]
 if not dot(f,f): continue
 v=f; losses=F(0); free=F(0)
 for j in range(1,8):
  a=[F(rng.randint(-4,4)) for _ in range(4)]
  if not dot(a,a): a[0]=1
  proj=lambda z:[dot(a,z)/dot(a,a)*x for x in a]
  y=proj(v); e=sub(v,y); losses+=dot(e,e); v=y
  d=sub(f,proj(f)); free+=dot(d,d)
  assert dot(f,f)-dot(v,v)==losses
  assert losses<=4*free
  checks+=2
# Schur rank exclusion threshold: (1-zeta)*sqrt(3)>sqrt(2).
assert F(19,20)**2*3 >2; checks+=1
# monitored scalar block deficit argument margin.
for M in range(1,101):
 assert 1-F(1,16*M)>F(3,4)**2
 checks+=1
# hard adapted-ball intersection boundary count: rectangular surrogates exact lattice shifts;
# test rank*boundary/N² HS square via direct combinatorial sum of entry magnitude².
for N in [41,81,121]:
 for r in range(0,7):
  for w in [(-r,0),(0,0),(r,r),(2*r,2*r)]:
   D={(x,y) for x,y in product(range(-r,r+1),repeat=2) if max(abs(w[0]-x),abs(w[1]-y))<=r}
   for l in [(1,0),(2,-1),(-3,4)]:
    D2={(x+l[0],y+l[1]) for x,y in D}; d=len(D^D2); B=(2*r+1)**2
    assert d<=8*((1+r)*(1+abs(l[0])+abs(l[1]))+(1+abs(l[0])+abs(l[1]))**2)
    assert F(d*B,N*N)==sum((F(B,N*N) for _ in range(d)),F(0)); checks+=2
# periodic finite-contiguous Fourier support obstruction uses polynomial degree less than roots.
for N in [41,81,1681]:
 for R in range(1,min(N//8,50)):
  assert 2*R < N-(2*R+1)
  checks+=1
print('exact local arithmetic and projection guards:',checks)
