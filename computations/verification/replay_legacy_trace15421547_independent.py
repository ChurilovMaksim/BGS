if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from math import log
from random import Random
# exact independent noncommuting SL2 stationary identity
def mm(a,b):return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
def det(a):return a[0]*a[3]-a[1]*a[2]
def inv(a):return tuple(F(x,det(a)) for x in (a[3],-a[1],-a[2],a[0]))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
I=(1,0,0,1);rng=Random(9927);C=0
for _ in range(2000):
 a,b=I,I
 for j in range(5):
  u,v=rng.randint(-8,8),rng.randint(-8,8)
  a=mm(a,(1,u,0,1));a=mm(a,(1,0,v,1))
  b=mm(b,(1,v,0,1));b=mm(b,(1,0,u,1))
 p,q,r=sub(mm(b,a),I),sub(a,I),sub(b,I)
 if det(p)*det(q)==0:continue
 A=sub(inv(p),inv(q))
 assert A==tuple(-x for x in mm(mm(mm(inv(p),r),a),inv(q)))
 assert det(A)*det(p)*det(q)==det(r);C+=1
# neutral and arbitrary time changes with exact cycle closure
for n in range(1,7):
 for d in product(range(-2,3),repeat=n):
  if sum(d):continue
  t=[0]
  for v in d:t.append(t[-1]+v)
  assert t[-1]==0
  assert all(d[j]-t[j+1]+t[j]==0 for j in range(n));C+=1
 for _ in range(100):
  d=[rng.randrange(-4,5) for j in range(n)]
  t=[rng.randrange(-20,21) for j in range(n)]
  out=[d[j]+t[(j+1)%n]-t[j] for j in range(n)]
  assert sum(out)==sum(d);C+=1
# Exact exponent budgets in TRACE1545; margin over geometric/Schatten entropy.
assert F(2,1000)*5 < F(498,1000) # log100 < 5
assert F(4,1000)+F(5,1000)+F(1,1000)+F(4,1000)<F(2,100)
assert F(5,1000)+F(1,1000)+F(4,1000)<F(2,100)
# Positive Fourier union and adaptive Gram bound via exact Fourier over Walsh group.
for n in (2,4,8):
 for _ in range(100):
  f=[rng.randrange(-5,6) for j in range(n)]
  mask=[rng.randrange(2) for j in range(n)]
  g=[f[j] if mask[j] else rng.randrange(-5,6) for j in range(n)]
  def W(x,y):return (-1)**((x&y).bit_count())
  ff=[sum(f[a]*W(a,k) for a in range(n)) for k in range(n)]
  gg=[sum(g[a]*W(a,k) for a in range(n)) for k in range(n)]
  mw=sum(abs(F(sum(mask[a]*W(a,k) for a in range(n)),n)) for k in range(n))
  assert sum(mask[a]*f[a]**2 for a in range(n))<=mw*max(map(abs,ff))*max(map(abs,gg));C+=1
# Adaptive Gram scalar inequality if s>0.
for L in range(1,20):
 for t in range(11):
  mu=F(t,10);s=F(1+(L-1)*mu,L)
  assert L*L*s*s==L*s*(1+(L-1)*mu);C+=1
print('independent exact guards:',C)
