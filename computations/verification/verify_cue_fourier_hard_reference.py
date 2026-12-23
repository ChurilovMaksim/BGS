from fractions import Fraction as R
from math import factorial as fac
from functools import lru_cache
K, M = 6, 44
@lru_cache(None)
def c(k,m,j):
    if min(m,j)<0 or j>k: return 0
    if k==0: return int(m==j==0)
    return sum((c(k-1,m-n,j)/R(fac(n+1))
                -c(k-1,m-n,j-1)/R(fac(n))
                for n in range(m+1)),R(0))
@lru_cache(None)
def J(shift,power):
    d=power-1
    ans=R(0)
    for lo,hi,b0,b1 in [(R(5,4),R(3,2),4*shift-5,4),
                        (R(3,2),R(7,4),7-4*shift,-4)]:
        W=[16*shift*b0*b0,16*(b0*b0+2*shift*b0*b1),
           16*(2*b0*b1+shift*b1*b1),16*b1*b1]
        for e,a in enumerate(W):
            n=d+e+1
            ans+=a*((hi-shift)**n-(lo-shift)**n)/n
    return ans/fac(d)
total=R(0)
for k in range(1,K+1):
    for m in range(M+1):
        main=sum((c(k,m,j)*J(0,m+k+j) for j in range(k+1)),R(0))
        corr=sum((R(l+1,fac(n+1)*fac(n-l))*c(k-1,m-n,j)
                  *J(1,m-n+k+j+l+1)
                  for n in range(m+1) for l in range(n+1) for j in range(k)),
                  R(0))
        total-=(-1)**m*(main+k*corr)*R(fac(m+k-1),fac(k))
if not (R(-29,1000)<total<R(-28,1000)):
    raise RuntimeError("exact reference bound failed")
B,m=R(7,4),M+1
tail=sum((R(6)*B**(k-1)
          *R(fac(m+k-1),fac(k)*fac(k-1)*fac(m)**2)
          *(k*B)**m for k in range(1,K+1)),R(0))
if not (tail<R(1,1000)):
    raise RuntimeError("exact reference bound failed")
if not (total+tail+R(1,56)<0):
    raise RuntimeError("exact reference bound failed")
print('PASS: exact rational CUE hard-sector sign and tails')
