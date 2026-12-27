if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from math import isqrt
a=F('1.846834');V=F('10672.622');E=F('1106.332')
s=10**50; sq2lo=F(isqrt(2*s*s),s);sq2hi=sq2lo+F(1,s)
# lambda exact in (lamlo, lamhi), sqrt lambda = 1+sqrt2
lamlo=3+2*sq2lo;lamhi=3+2*sq2hi;alo=1+sq2lo;ahi=1+sq2hi
g=a*a/ahi
assert g>=F('1.41279')
def ep(m):return (F('1.5')**(m-1)*V+3*F('1.45')**(m-1)*V+4*E)/a**m
def bound(m):
 e=ep(m);assert e<1
 C=(1-lamlo**(-m))**2*(1-e)**2/4
 return C*g**m/m,C
# Monotone since ep strictly decreases, 1-lambda^-m increases, and g*m/(m+1)>1 for m>=47.
assert g*47/48>1
B,C=bound(47);print('m47 simple bound F/2m',float(B),'W/m',float(2*B-4),'epsilon',float(ep(47)))
assert B>=7002
for m in [49,53,55,61,71,85,101,151,199,599]:
 B,C=bound(m); print(m,float(B),float(2*B-4),float(C))
assert C>=F('0.2499')
