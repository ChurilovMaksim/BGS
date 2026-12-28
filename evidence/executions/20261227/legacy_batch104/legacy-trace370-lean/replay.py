#!/usr/bin/env python3
if not __debug__: raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import random
rng=random.Random(370)
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def sub(a,b):return(a[0]-b[0],a[1]-b[1])
def mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return(a[0],-a[1])
def sm(seq):
 a=(Q(0),Q(0))
 for b in seq:a=add(a,b)
 return a
def R():return Q(rng.randrange(-17,18),rng.randrange(1,11))
def C():return R(),R()
count=0
for n in range(1,11):
 for i in range(100):
  c=[C() for _ in range(n)];a=sm(c);assert sm(mul(x,conj(y)) for x in c for y in c)==mul(a,conj(a))
  m=rng.randrange(n);assert sub(sm(c[:m+1]),sm(c[:m]))==c[m]
  su,un,pref,suff=C(),C(),C(),C();b=sub(mul(su,pref),mul(un,suff))
  assert b==sub(mul(su,add(pref,suff)),mul(add(su,un),suff))
  assert b==sub(mul(add(su,un),pref),mul(un,add(pref,suff)))
  x,y,t=R(),R(),rng.choice([Q(-5,3),Q(-2),Q(2,3),Q(5),Q(1,10)])
  assert (t*x)*(y/t)==x*y
  U,V,W=R(),R(),R()
  lhs=((x/t)**2*U+2*(x/t)*(y*t)*V+(y*t)**2*W)*(y*t)**2
  rhs=x*x*y*y*U+2*x*y**3*V*t*t+y**4*W*t**4
  assert lhs==rhs
  count+=1
print(f'{count} exact independent complex-pair, signed-coordinate and rational Gram-tail cases PASS')
