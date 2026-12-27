if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from math import isqrt,factorial,ceil
import json
from pathlib import Path
P=str(Path(__file__).resolve().parents[2]/'computations/verification/lineJ')
def atan_bounds(x,N=500):
 assert abs(x)<=1
 s=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(N))
 t=s+(-1)**N*x**(2*N+1)/(2*N+1)
 return min(s,t),max(s,t)
a,b=atan_bounds(F(1,5),40);c,d=atan_bounds(F(1,239),12)
p0=16*a-4*d;p1=16*b-4*c
def sqrtlo(x):
 sc=10**80;return F(isqrt(x.numerator*sc*sc//x.denominator),sc)
def angle_width(x,y,r):
 u=r/(sqrtlo(x*x+y*y)-r)
 return u/sqrtlo(1-u*u)
# Line F center exactly decimals as in assembly (certified ball).
x=F('1.3572399242659728227708727178601298');y=F('-1.3516424762972735896036200390941797')
D=json.load(open(P+'/logs/cert/V_2_s4_b1_disc.json'))
u,v=map(F,D['best']['center']);r=F(1,10000000); r0=F('0.000002000000000000000000000001')
# product real positive, imag negative, ratio |imag|/real < 1.
R=x*u-y*v;I=x*v+y*u
assert R>0 and -R<I<0
a,b=atan_bounds(I/R,1000)
width=angle_width(x,y,r0)+angle_width(u,v,r)
# normalized θ from arg center add multiple of 2π
l=168*(a-width);h=168*(b+width)
k=ceil(-l/(2*p0))
l+=2*k*p0;h+=2*k*p1
assert 0<l<h<p0
print('angle lower upper conservative',float(l),float(h),'k',k)
assert l>F('1.1306771143') and h<F('1.13105411834')
# cosine lower using alternating series at θ upper
t=F('1.13105411834')/2
C=sum((-1)**j*t**(2*j)/factorial(2*j) for j in range(24))
assert C>F('0.8443062873')
print('cos lower',float(C),'N',ceil(2*p1/l))
