if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from itertools import product
from fractions import Fraction as Q
from collections import Counter
from math import gcd
import random
rng=random.Random(473479)
rot=0
for m in range(5,100):
 for s in range(1,m):
  i=0; v=Counter()
  for z,a in [(i-1,1),(i,-6),(i+1,1),(i+s-1,-1),(i+s,6),(i+s+1,-1)]:v[z%m]+=a
  assert v[(i+1 if s in (m-1,m-2) else i-1)%m]==1
  J={j%m for j in range(-2,3)}|{(s+j)%m for j in range(-1,2)}
  assert len({(a-b)%m for a,b in product(J,repeat=2)})<=23;rot+=1
piv=0
for m in range(5,50):
 for _ in range(30):
  p=list(range(m));rng.shuffle(p);sign=[rng.choice((-1,1)) for i in range(m)]
  for i in range(m):
   if p[i]==i and sign[i]==1:continue
   a=-6+6*sign[i]*(p[i]==i)-sign[(i-1)%m]*(p[(i-1)%m]==i)-sign[(i+1)%m]*(p[(i+1)%m]==i)
   assert a in (-12,-7,-6,-5)
   for N in (3,5,7,9,15,21,35,41):assert gcd(a,N)<=7
   piv+=1
# Exact general-cat edge/time shift signs, with unlike same-b,trace colors.
general=0
for N in (3,5,7,9,11,15):
 for b in (-4,-2,-1,1,2,4):
  if gcd(b,N)!=1:continue
  for m in range(1,7):
   t=6
   for _ in range(15):
    a=rng.randrange(-4,5);d=t-a
    a2=rng.randrange(-4,5);d2=t-a2
    x,y,s,p,q=([rng.randrange(N) for i in range(m)] for j in range(5))
    ib=pow(b,-1,N);i2=pow(2,-1,N)
    def phase(z,h,A,D):return sum(ib*i2*(D*z[i]**2-2*z[i]*z[(i+1)%m]+A*z[(i+1)%m]**2)+ib*h[i]*z[i] for i in range(m))%N
    xx=[u+b*v for u,v in zip(x,s)];yy=[u+b*v for u,v in zip(y,s)]
    dis=[u-v for u,v in zip(x,y)]
    rhs=sum(s[i]*(t*dis[i]-dis[i-1]-dis[(i+1)%m]+p[i]-q[i]) for i in range(m))
    assert (phase(xx,p,a,d)-phase(yy,q,a2,d2)-phase(x,p,a,d)+phase(y,q,a2,d2)-rhs)%N==0; general+=1
# Exact bounded-offset products: enough consecutive integer recurrence forces out nonzero.
H=10000;L=14;eps=Q(2*L*10**4*(1+H),10**80)
assert (2*H+1)**L*eps<Q(1,10**10)
assert 5**6>H and 5**5<H
assert Q(200**4)*4*Q(1,10**30)<Q(1,2**60)
# Pure-incidence positive Schur row inequality (precondition a+b≤n).
schur=0
for n in range(1,80):
 for a in range(n+1):
  for b in range(n-a+1):
   assert Q(n,4)-Q(a,12)>=Q(b,4);schur+=1
print(dict(rotation_pivots=rot,affine_pivots=piv,general_cat_shift=general,schur_rows=schur,packet_margin=str((2*H+1)**L*eps)))
