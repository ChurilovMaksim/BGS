"""Finite models: genuine smooth rectangle holonomies of the linear base; exact symbolic temporal interval and bridging."""
if not __debug__:
 raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import itertools, math, json, cmath
from fractions import Fraction as Q
import mpmath as mp
mp.mp.dps=72
L=3+2*mp.sqrt(2); tw=2*mp.pi; neg=lambda z:1-mp.exp(1j*tw*z)
def rect(s,t,base=mp.mpf('.12'),J=24):
 # One Fourier mode along the two eigendirections of S, first-coordinate eigenvalues L^-1,L.
 return mp.re(sum(mp.exp(1j*tw*base*L**n)*neg(s*L**(-n))*neg(t*L**n) for n in range(-J,J+1)))
def norm(x):return abs(float(x))
rects=0; phases=0
for s,t in ((mp.mpf('.065'),mp.mpf('.103')),(mp.mpf('.025'),mp.mpf('.071')),(mp.mpf('.014'),mp.mpf('.063'))):
 A=rect(s,t); assert abs(A)>.05
 # Remove either known short Fourier tail at ±N and bound it by the product of first factors.
 for j in (5,8,11,15,20):
  assert abs(A-rect(s,t,J=j))<=2*tw*(s+t)*L**(-j)/(L-1)
  rects+=1
 for m in (1,3,7):
  # Same connected rectangle, target choice sign A, simple bisection regardless of monotonicity.
  b=m*2*mp.pi/abs(A); target=mp.sign(A)*mp.pi; left=mp.mpf(0);right=t
  for _ in range(63):
   mid=(left+right)/2
   if mp.sign(A)*(b*rect(s,mid)-target)>0:right=mid
   else:left=mid
  assert abs(mp.exp(1j*b*rect(s,(left+right)/2))+1)<mp.mpf('1e-11')
  phases+=1
# Exact future-dependent full-shift potential x0 sum_{n>=1} x_n /2^n.
# Infinite all-1 versus all-0 predecessor histories; finite suffix lengths j give exact dyadic truncation.
symbols=0
for h in range(2,7):
 X=[(0,)+s for s in itertools.product((0,1),repeat=h)]
 def pot(seq):return seq[0]*sum(Q(bit,2**i) for i,bit in enumerate(seq) if i)
 def value(seq):return sum(Q(bit,2**i) for i,bit in enumerate(seq))
 # A finite set of futures, followed by zeroes. Infinite loop interval includes their dense union.
 for x in X:
  for y in (X[0],X[-1]):
   for n in (1,4,8):
    sm=sum(pot((1,)*j+x)-pot((1,)*j+y)-pot((0,)*j+x)+pot((0,)*j+y) for j in range(1,n+1))
    assert sm==(1-Q(1,2**n))*(value(x)-value(y))
    symbols+=1
# Fibonacci shift. Every admissible cylinder reaches either terminal symbol with one zero connector.
br=0
for r in range(1,10):
 for w in itertools.product((0,1),repeat=r):
  if any(w[i]==w[i+1]==1 for i in range(r-1)):continue
  for z in (0,1):
   p=w+(0,z)
   assert p[:r]==w and p[-1]==z and not any(p[i]==p[i+1]==1 for i in range(len(p)-1))
   br+=1
sq=0
for theta in (Q(1,2),Q(2,3),Q(7,8)):
 for p in (Q(1,3),Q(1,8),Q(2,11)):
  a=abs(math.log(float(p))/math.log(float(theta)))
  for b in (3,15,60,230,901,4001):
   n=math.ceil(2*math.log(2+b)/-math.log(float(theta)));r=math.ceil((2*a+2)*math.log(2+b)/-math.log(float(theta)))
   assert (n+r+2)*math.log(float(p))>=4*math.log(float(p))-(2*a*a+4*a)*math.log(2+b)-1e-10
   assert math.log(b+1)+r*math.log(float(theta)) < -2*a*math.log(2+b)
   sq+=1
print(json.dumps(dict(status='PASS',linear_torus_summable_leaf_tail_bounds=rects,physical_continuous_rectangle_antiphase_witnesses=phases,
 exact_symbolic_temporal_truncations=symbols,primitive_graph_cylinder_bridges=br,polynomial_block_and_cylinder_exponent_checks=sq),sort_keys=True))
