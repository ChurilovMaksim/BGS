if not __debug__:
 raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import math
from functools import lru_cache
def trim(a):
 a=list(a)
 while a and a[-1]==0:a.pop()
 return a
def divrem(a,b):
 a=trim(a);b=trim(b);assert b and b[-1]==1
 q=[0]*max(0,len(a)-len(b)+1)
 while len(a)>=len(b):
  i=len(a)-len(b);v=a[-1];q[i]=v
  for j,w in enumerate(b):a[i+j]-=v*w
  a=trim(a)
 return trim(q),a
@lru_cache(None)
def cyclo(d):
 a=[-1]+[0]*(d-1)+[1]
 for e in range(1,d):
  if d%e==0:
   a,r=divrem(a,cyclo(e));assert not r
 return a
def hist(d,a):
 z=[0]*d
 for x in range(d):
  for y in range(d):z[(a*(x*x-y*y))%d]+=1
 return z
def main():
 n=0
 for d in (1,3,5,7,9,15,21,25,27,35,49,65,77,91):
  pol=cyclo(d)
  for t in range(d):
   if math.gcd(t,d)!=1:continue
   h=hist(d,-t);k=hist(d,2*t)
   assert divrem(h,pol)[1]==[d] and divrem(k,pol)[1]==[d]
   out=[0]*d
   for i,x in enumerate(h):
    for j,y in enumerate(k):out[(i+j)%d]+=x*y
   assert divrem(out,pol)[1]==[d*d]
   n+=1
 # Nonzero nonunit warning: d=9,a=3 gives |g|²=27, not nine.
 assert divrem(hist(9,3),cyclo(9))[1]==[27]
 print(n,'unit cases including composite odd levels; exact cyclotomic remainder norm-square PASS; nonunit negative control PASS')
if __name__=='__main__':main()
