if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from itertools import product
from fractions import Fraction as F
from math import prod
def matchings(xs):
 if not xs:
  yield {};return
 a=xs[0]
 for b in xs[1:]:
  for r in matchings(tuple(x for x in xs[1:] if x!=b)):
   yield {a:b,b:a,**r}
for k in (4,8,12):
 n=0
 for pi in matchings(tuple(range(k))):
  j=0;seen=set()
  while j not in seen:seen.add(j); j=(pi[j]+1)%k
  n+=len(seen)==k
 assert n==prod(range(1,k,2))//(k//2+1)
 print('837 maximal-genus middle count',k,n)
# Direct inclusion-exclusion over all allowed start sets vs recurrence.
checks=0
for r in range(2,7):
 for L in range(1,11):
  for mask in range(1<<(L-1)):
   allowed=[0]+[i for i in range(1,L) if mask>>(i-1)&1]
   cs=[0]*L;cs[0]=-1
   for j in allowed[1:]:cs[j]=-sum(cs[max(0,j-r+1):j])
   accum=[0]*L
   for sel in range(1<<(len(allowed)-1)):
    starts=[0]+[j for i,j in enumerate(allowed[1:]) if sel>>i&1]
    if all(b-a<r for a,b in zip(starts,starts[1:])):
     accum[starts[-1]]+=(-1)**len(starts)
   assert cs==accum
   assert all(abs(c)<=1 for c in cs)
   checks+=1
print('840 exact clump coefficient checks',checks)
# Five-digit register (previous,current,image), next image is current-image.
states=list(product(range(-2,3),range(-2,3),range(4))); seed=(0,0,0)
def step(s,d):
 a,b,j=s
 if a==b==d and abs(d)==2:return None
 return b,d,(b-j)%4
def reach(s,n):
 a={s}
 for _ in range(n):a={t for q in a for d in range(-2,3) if (t:=step(q,d)) is not None}
 return a
assert set(states)<=reach(seed,4)
assert all(seed in reach(s,4) for s in states)
print('842 exact four-edge seed connectors',2*len(states))
# Rational logarithm intervals (atanh series) for independent exponent checks.
def ln(x):
 y=(x-1)/(x+1); s=sum(2*y**(2*j+1)/(2*j+1) for j in range(100))
 rem=2*abs(y)**201/(201*(1-y*y))
 return s-rem,s+rem
lo,hi=ln(F(583,100)); assert hi<F(17631,10000)
lo58,hi58=ln(F(58,10));lo6,hi6=ln(F(6));
assert F(3,1000)-F(75,1000)*lo58<-F(128,1000)
assert F(3,1000)-F(1,2)+F(560,1000)*(hi6-lo58)<-F(478,1000)
assert -1+8*F(60,1000)*hi+2*(F(60,100)*F(1763,1000)-1)<-F(38,1000)
assert F(501,1000)+F(280,1000)*F(1763,1000)<1
print('843 independent exact exponent guards 5')
