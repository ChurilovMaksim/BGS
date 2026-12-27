if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import gcd, comb
# 753 exact arithmetic pair kernels at small odd moduli.
L=((3,4),(2,3));I=((1,0),(0,1))
def mul(A,B,N):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))%N for j in range(2)) for i in range(2))
cnt=0
for N in range(3,42,2):
 A=I;k=0
 while True:
  A=mul(A,L,N);k+=1
  g=gcd(N,gcd(gcd(A[0][0]-1,A[0][1]),gcd(A[1][0],A[1][1]-1)))
  num=sum(all(sum((A[i][j]-I[i][j])*v[j] for j in range(2))%N==0 for i in range(2)) for v in product(range(N),repeat=2))
  assert num==g*g;cnt+=1
  if A==I:break
print("753 exact odd-modulus adjoint fixed-label kernel counts",cnt)
# 754 exact capacity complement centered discrepancy.
cnt=0
for N in range(2,16):
 for cap in range(1,N+1):
  for r in range(N+1):
   for n in range(max(0,r-(N-cap)),min(r,cap)+1):
    assert F(cap-n)-F(N-r)*F(cap,N)==-(F(n)-F(r)*F(cap,N));cnt+=1
print("754 exact complementary occupation differences",cnt)
# 755 layer and first-return threshold exponent margins.
for eta in (F(1,100),F(1,30),F(1,12)):
 d=F(1,6)-eta;K=2*d+eta;eps=d+eta-F(1,2)
 assert K+eps==-eta and d-K/2==-eta/2
print("755 visit/short return exponent guards")
# 756 binary run Fibonacci bound, sharpened contraction constants.
Fibs=[0,1]
for n in range(2,18):Fibs.append(Fibs[-1]+Fibs[-2])
for s in range(1,14):
 assert sum(not any(w[i]==w[i+1]==w[i+2] for i in range(s-2)) for w in product((0,1),repeat=s))==2*Fibs[s+1]
assert F(".0005")*10**6/12>41
assert F(".612")*F("1.619")<F(".991")
print("756 exact no-three-sign sequence count and entropy constants")
# 757 true squared tent moments, F6 tail worst-case ratio exact guard.
def integral_pow(p):
 return 2*16*(F(1,4)**(p+1)/(p+1)-8*F(1,4)**(p+2)/(p+2)+16*F(1,4)**(p+3)/(p+3))
assert integral_pow(0)==F(8,3) and integral_pow(2)==F(1,60)
assert (F(27,8)*integral_pow(0)+F(9,2)*integral_pow(2))/2==F(363,80)
u=F(3,40); assert F(40,17)*(u-F(1,20))/u**3<140
assert 256*(F(7,12)-F(1,10)/4)>142
assert 256*(F(7,12)-F(1,4)/4)>133
print("757 exact canonical reversed-sector moments and Fejer tail slack")
# 758 exact fixed point Hessian sign contrast.
assert -49+F(98,10)+F(2,100)*F(-3,5)<0<49+F(2,10)+F(98,100)*F(-3,5)
print("758 exact critical Hessian sign contrast")
# 759 uniform combinatorial counts for short-hole expansion.
cnt=0
for m in range(5,25):
 for R in range(2,m):
  for p in range(1,m//R+1):
   n=m-p*R
   assert comb(n+p-1,p-1)<=m**(p-1)
   cnt+=1
print("759 exact composition controls",cnt)
