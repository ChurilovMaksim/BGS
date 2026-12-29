#!/usr/bin/env python3
"""Independent exact matrix coefficient jet check; no semiclassical claim."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from functools import reduce

I=(1,0,0,1); Z=(0,0,0,0); E=(0,0,1,0); S=(3,4,2,3); Si=(3,-4,-2,3)
def mul(a,b):
 return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def prod(a,b,d):return [reduce(add,(mul(a[i],b[j-i]) for i in range(j+1)),Z) for j in range(d+1)]
def inverse(a,d):
 out=[I]
 for j in range(1,d+1):out.append(neg(reduce(add,(mul(a[i],out[j-i]) for i in range(1,j+1)),Z)))
 assert prod(a,out,d)==[I]+[Z]*d
 return out
def comm(a,b,d):return prod(prod(prod(a,b,d),inverse(a,d),d),inverse(b,d),d)
if __name__=='__main__':
 d=11
 for B in (mul(mul(S,E),Si),mul(mul(Si,E),S)):
  q=[I,E]+[Z]*(d-1);p=[I,B]+[Z]*(d-1);c=q
  for j in range(1,d+1):
   if j>1:c=comm(p if j%2==0 else q,c,d)
   assert c[:j]==[I]+[Z]*(j-1) and c[j]!=Z,(j,c)
   print('order',j,'leading',c[j])
 print('independent exact matrix jet check PASS (both covariance signs, orders 1..11)')
