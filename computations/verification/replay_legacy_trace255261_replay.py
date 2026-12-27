"""Independent exact finite controls TRACE255–261, no spectral rerun."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import factorial, isqrt, gcd
from collections import Counter
# split-coordinate character annihilator and Parseval (exact in Z[zeta_q]).
for q in [7,17,23]:
 A={(u,v):((3*u+v*v+u*v+1)%11)-5 for u,v in product(range(q),repeat=2)}
 tot=sum(A.values())
 def ft(a,b):
  c=Counter()
  for (u,v),w in A.items():c[(a*u+b*v)%q]+=w
  return c
 def reduce(c):return tuple(c[k]-c[q-1] for k in range(q-1))
 def adds(cs):return sumcs(cs)
 def sumcs(cs):
  d=Counter()
  for c in cs:
   for k,v in c.items():d[k]+=v
  return d
 def scalar(c):return reduce(Counter({0:c}))
 # ideal u=0, annihilator beta=(a,0); reverse for v=0.
 u0=sum(A[0,v] for v in range(q));v0=sum(A[u,0] for u in range(q));zero=A[0,0]
 assert reduce(sumcs(ft(a,0) for a in range(q)))==scalar(q*u0)
 assert reduce(sumcs(ft(0,b) for b in range(q)))==scalar(q*v0)
 assert reduce(sumcs(ft(a,b) for a,b in product(range(q),repeat=2)))==scalar(q*q*zero)
 d_u=F(u0)-F(tot,q);d_v=F(v0)-F(tot,q);d_iso=F(u0+v0-zero)-F((2*q-1)*tot,q*q)
 assert d_iso==d_u+d_v-(zero-F(tot,q*q))
 H=[sum(A[u,v] for v in range(q)) for u in range(q)]
 sq=Counter()
 for a in range(q):
  f=ft(a,0)
  for i,w in f.items():
   for j,v in f.items():sq[(i-j)%q]+=w*v
 assert reduce(sq)==scalar(q*sum(w*w for w in H))
 c=sum(w*w for w in H)-F(tot*tot,q)
 assert c>=0 and d_u*d_u<=F(q-1,q)*c
 print('split orthogonality Parseval',q,'PASS')
# 257 numerical exponents exact using outward constants.
xi=F('2.4586893');mu=F('1.9154753');T8=F('1.28359');T16=F('1.4742')
assert mu*T8<xi and F('1.6677')*T16<xi
# raw positive margin repair from prior batch remains enough for O=o(xi^m).
assert F('0.0099847')-2*F('.01')*F('0.0099848')>=F('.98')*F('0.009975')
# 258 good-block cyclic count and exponent; ensure saturation case rho^2k/2>T^{2k}
rlo=F('1.9154712');k=15
a=(T8/rlo)**(2*k)
assert a<F('6.1e-6') and 2*a<1
for r in [5,7,167,519,1000,10000]:
 I=(k+1)//2+(r*a.numerator+a.denominator-1)//a.denominator
 ngood=min(r,max(0,2*I-k+2))
 assert F(ngood,2*r)>a
 # exact cyclic projection count
 starts=range(-I,I-k+2)
 assert len({i%r for i in starts})==ngood
print('slow block count and 6.1e-6 constant PASS')
# G=J0+2sum_{n≥1}Jn at 1.8 with positive terms, alternating rationals
z=F(9,10)
def J_bounds(n,K=16):
 vals=[(-1)**j*z**(n+2*j)/(factorial(j)*factorial(n+j)) for j in range(K+1)]
 assert vals[0]+vals[1]>0
 return sum(vals[:-1]),sum(vals)
Glo=F(0);Ghi=F(0)
for n in range(31):
 l,h=J_bounds(n);coef=1 if n==0 else 2
 Glo+=coef*l;Ghi+=coef*h
# |Jn| <= z^n/n! because alternating, tail ratio ≤z/32.
Ghi+=2*z**31/factorial(31)/(1-z/32)
assert F('2.3693985')<Glo<Ghi<F('2.3693987')
rho_hi=F('2.414214')
assert (rho_hi-1)**2>2
for T,threshold in [(T8,F('3.4074')),(T16,F('2.5832'))]:
 assert (Glo/T)**2>threshold>rho_hi
 # corrected Cauchy Schwarz upper-bound obstruction: coarse all-|w| majorant for S, exact |Z| subtraction.
 # For m>=495, (mu/G)^2<1, hence S_abs - |Z|²/q >= G^{2m}/(2q) using |Z|<=mu^m,
 # and (1-1/q)>=1/2; then lower relative to T^{2m} at q<=h<rho_hi^m/2 exceeds 1.
 assert (mu/Glo)**(2*495)<F(1,2)
 assert ((Glo/T)**2/rho_hi)**495/2>1
print('phase-blind coarse upper-bound obstruction corrected PASS')
# For 8-family lower main term from actual TRACE199 bound with slack.
assert (1-F('5.8284')**-495)*(1-F('3012.30')*rlo**-495)/2>F('.49')
assert (rlo/T8)**2>F('2.2268')
# 261 actual outward counterexample in scope.
p=173;m=3*p;q=1039
assert all(q%d for d in range(2,isqrt(q)+1)) and all(p%d for d in range(2,isqrt(p)+1))
def mul(a,b):return (a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def pellpow(n,base=(3,2),mod=None):
 a=(1,0)
 for _ in range(n):
  a=mul(a,base)
  if mod:a=tuple(v%mod for v in a)
 return a
h,b= pellpow(m,(1,1))
assert h%q==0 and h%(q*q)==28053
assert pow(2,(q-1)//2,q)==1
r=next(i for i in range(1,m+1) if pellpow(i,mod=q)==(1,0))
assert r in [p,m]
# F=1+lambda+...+lambda^(r-1), exact norm in Q(sqrt2).
a=(1,0);u=(0,0)
for j in range(r):u=tuple(i+j for i,j in zip(u,a));a=mul(a,(3,2))
Norm=u[0]**2-2*u[1]**2
assert Norm>0 and Norm%q==0 and tuple(v%q for v in u)==(0,0)
# lambda^(r-1) irrational; compare exact norm - c*(x+y sqrt2)>0 by squaring.
x,y=pellpow(r-1)
c=F('1.4571');T=Norm-c*x
assert T>0 and T*T>2*(c*y)**2
c=F('1.4572');T=Norm-c*x
assert T<=0 or T*T<2*(c*y)**2
print('B1 actual counterexample p,m,q,r',p,m,q,r,'rounding corrected PASS')
# (lambda/(lambda-1))² = 3/4+sqrt2/2.
assert 2*(F('1.4571')-F(3,4))**2 < 1 < 2*(F('1.4572')-F(3,4))**2
assert mu*mu/xi<F('1.4923') and F('1.4923')**3<F('3.3233')
# 3.3233^{1.34}<5, exact rational exponent check.
assert F('3.3233')**67<5**50
print('B2 outward constants and height threshold PASS')
