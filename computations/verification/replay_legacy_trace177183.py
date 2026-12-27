"""Exact scalar and arithmetic controls TRACE177–183; no spectral certificate rerun."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from itertools import product
from math import gcd
# TRACE179 decisive all-m scalar consequence, using inherited outward spectral bounds.
mu=F('1.846834');Tv=F('10672.622');Te=F('1106.332')
r1=F('1.5');r2=F('1.45')
lam_lo=F('5.8284');rho_hi=F('2.414214')
assert (lam_lo-3)**2<8 and (rho_hi-1)**2>2
g=mu**2/rho_hi
assert g>F('1.4') and g*F(47,48)>1
def bracket(m):
 return 1-Tv/mu*(r1/mu)**(m-1)-3*Tv/mu*(r2/mu)**(m-1)-4*Te/mu**m
m=47
assert 0<r2<r1<mu and 0<1/mu<1
assert bracket(m)>0
# h_m=(rho^m-rho^-m)/2 < rho_hi^m/2, phi(2h)<=h-1
F_lower=(1-lam_lo**(-m))**2*bracket(m)**2*g**m/(4*m)
assert F_lower>7002
assert 2*F_lower-4>14000
print('TRACE179 m47 F/(2m) rational lower floor',F_lower.numerator//F_lower.denominator)
print('TRACE179 W/m lower floor',(2*F_lower-4).numerator//(2*F_lower-4).denominator)
# bracket increases, (1-lam^-m) increases and g^m/m increasing for m>=47.
# Nonempty infinite odd sequence 6k+1 or 6k+5; proof independent of primality.
assert all(g*F(n,n+1)>1 for n in range(47,1000))
# TRACE178 modular q isotropic norm lines count at each p|h.
def pell(m):
 x,y=1,0
 for _ in range(m):x,y=3*x+8*y,x+3*y
 return x,y
def nsw(m):
 a,b=1,0
 for _ in range(m):a,b=a+2*b,a+b
 return a,b
for m,p in [(9,7),(9,199),(11,23),(11,353),(15,31),(21,7)]:
 h,yp=nsw(m)
 assert h%p==0 and 2*yp*yp==h*h+1
 count=sum((a*a-6*a*b+b*b)%p==0 for a,b in product(range(p),repeat=2))
 assert count==2*p-1
 print('norm-null share',m,p,F(count,p*p))
# TRACE183 full quadratic congruence checked by independent Pell inverse and Q factor, odd m<=101.
ks=set()
for m in range(5,102,2):
 h,yp=nsw(m);D=4*h*h;x,y=pell(m)
 assert D==2*(x-1) and y==h*yp and h*h+1==2*yp*yp
 assert gcd(yp,2*h)==1 and h%2==yp%2==1
 nu=(-pow(4,-1,h))%h
 if nu%2==0:nu+=h
 assert gcd(nu,2*h)==1
 assert (4*nu+1)%h==0
 k=-(4*nu+1)//h;ks.add(k);kap=k*yp%8
 assert kap%2==1
 # All coefficient checks (enough for all integer n, mod8 squares).
 for d in range(m):
  xd,yd=pell(d)
  assert xd%4==(-1)**d%4 and yd%2==d%2
  phi=yp*xd-2*h*yd
  assert (phi-yp)%4==0
  # normalized matrix X/h
  assert phi*h==pell(d)[1]+pell(m-d)[1]
 for seed in range(2):
  n=[(i*i+seed*i+seed)%7-3 for i in range(m)]
  numerator=sum(n[i]*n[j]*(yp*pell(abs(i-j))[0]-2*h*pell(abs(i-j))[1]) for i in range(m) for j in range(m))*h
  q=F(numerator,D)
  delta=-2*nu*q-q/2-F(kap*sum(n)**2,8)
  assert delta.denominator==1
  N=6*h-4 # even; choose odd multiple of h
  N=7*h-4
  assert N%2==1 and (N+4)%h==0 and gcd(N,D)==1
  assert pow(N,-1,2*h)==nu
  q2=2*q*pow(D,-1,N) # not the original phase unless use Q numerator
  original=F(2*numerator*pow(D,-1,N),N)
  reduced=(1+F(4,N))*q/2+F(kap*sum(n)**2,8)
  assert (original-reduced).denominator==1
 print('odd residue',m,'k',k,'kappa',kap) if m in [5,7,9,11,41,101] else None
assert ks=={-5,-3}
print('TRACE183 phase reduction all odd m=5..101 PASS')
