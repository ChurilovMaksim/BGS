"""Finite controls for the scalar secular-lift audit, independent of author code.
Use Cauchy Cayley moments, exact positive real rational locations on disk boundary,
periodic product via the sine pair formula, and explicit nonergodic harmonic identity.
No simulated score means (they do not exist)."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__:
    raise RuntimeError("Run without -O/-OO")
import cmath as cm,math as ma,itertools,random,json
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps=60
nchecks=cchecks=icheck=0
# Cut around each N-period translate symmetrically and compare to the closed sine quotient.
for N in (3,5,8,11):
 for deg in (0,1,2):
  points=[F(i+1,19)+F(i,2) if deg==0 else (F(7,5) if deg==1 or i%3 else F(i,5)) for i in range(N)]
  for origin in [F(1,7),F(4,9),F(51,37)]:
   x=[mp.mpf(v.numerator)/v.denominator-mp.mpf(origin.numerator)/origin.denominator for v in points]
   for z in [mp.mpc('.44','.08'),mp.mpc('-.07','.5'),mp.mpc('.91','-.31')]:
    E=lambda z: mp.exp(2j*mp.pi*z/N)
    Q=mp.fprod((1-E(z-y))/(1-E(-y)) for y in x)
    sine=mp.exp(1j*mp.pi*z)*mp.fprod(mp.sin(mp.pi*(y-z)/N)/mp.sin(mp.pi*y/N) for y in x)
    assert abs(Q/sine-1)<mp.mpf('1e-53')
    h=sum((mp.pi/N)/mp.tan(mp.pi*y/N) for y in x)
    shift=sum((mp.pi/N)/mp.tan(mp.pi*(y-z)/N) for y in x)
    # First tail-error constant from symmetric-difference bound; covers repeated angles.
    L=8;trunc=sum(1/(y+j*N-z)-1/(y+j*N) for y in x for j in range(-L,L+1))
    e=max(map(abs,x))+abs(z)
    assert e < N
    assert abs(shift-h-trunc)< 2*abs(z)/(N*(L-1))
    nchecks+=1
# Exact Cayley transform at origin and boundary via Gaussian rational pairs using complex arithmetic in Q(i).
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def neg(a):return (-a[0],-a[1])
def inv(a):
 d=a[0]**2+a[1]**2;return(a[0]/d,-a[1]/d)
def div(a,b):return mul(a,inv(b))
def unit(t):
 t=F(t);return ((1-t*t)/(1+t*t),2*t/(1+t*t))
zero=(F(0),F(0));one=(F(1),F(0));rng=random.Random(277)
for count in [1,2,4,7,11,21]:
 for _ in range(8):
  lam=[unit(rng.randrange(-7,8)) for j in range(count)]
  a=[add(div(add(l,zero),add(l,neg(zero))),zero) for l in lam]
  assert all(q==one for q in a)
  for w in (unit(12),unit(13),unit(15),unit(F(5,3))):
   s=zero
   for l in lam:s=add(s,div(add(l,w),add(l,neg(w))))
   assert s[0]==0
   A=div(add(s,(-F(count),F(0))),add(s,(F(count),F(0))))
   assert A[0]**2+A[1]**2==1;cchecks+=1
# Integral of exp(itD-pi R|t|) for D=-pi c sin and R=1+c cos;
# R is nonconstant and sometimes >1, not a componentwise lost-width formula.
for c,t in itertools.product((.12,.4,.86),(-1.1,-.38,.29,1.43)):
 M=601;a=[2*ma.pi*j/M for j in range(M)]
 lhs=sum(cm.exp(1j*t*(-ma.pi*c*ma.sin(x))-ma.pi*abs(t)*(1+c*ma.cos(x))) for x in a)/M
 assert abs(lhs-ma.exp(-ma.pi*abs(t)))<2e-15
 assert max(1+c*ma.cos(x) for x in a)>1;icheck+=1
print(json.dumps(dict(status='PASS',periodic_sine_ratio_and_resolvent_tail_checks=nchecks,exact_finite_cayley_boundary_checks=cchecks,nonergodic_mixture_identity_controls=icheck),sort_keys=True))
