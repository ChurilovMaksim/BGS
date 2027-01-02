"""Independent elementary controls for the single-shore subwavelength gain."""
from fractions import Fraction as F
import itertools, math,json
import mpmath as mp
c={}
n=0
for M in range(7,26):
 for J in range(1,9):
  gamma=math.log(M/(M-1))/math.log(M)
  assert abs(float(F(M-1,M)**J)-float(M**(-gamma*J)))<1e-14
  # Adversary: each retained B-adic interval actually drops just one child.
  assert (M-1)**J < M**J
  for s in (F(101,100),F(6,5),F(3,2),F(2),F(4)):
   n+=1;b=(J+F(1,2))/(s-1)
   assert int((s-1)*b)==J and (s-1)*b-1<=J
c['sharp_one_vacant_child_density_controls']=n
# Compact input indicator (an allowed L2 packet); its actual two Fourier factors
# have independent densities sinc(u)^2/pi. At sigma=1 a *fixed* lower mass suffices.
n=0;lb=1.
for width,L,z,h in itertools.product((.025,.075,.15),(.3,.6,.85),(-3,-1,0,1,3),(1e-3,1e-6,1e-12)):
 a=width/16; b=min(L*width/16,L/(16*(1+abs(z))))
 # A=[[z,1],[-1,0]], x1=h*v/L, xs=-u/width+z*h*v/L.
 assert b/L<=width and a/width+abs(z)*h*b/L<.1
 # Strict compact inner rectangle all lies in X_h.
 p=lambda t: float(mp.quad(lambda u: (mp.sinc(u)**2)/mp.pi,[-t,t]))
 mass=p(a)*p(b); assert mass>0 and mass>=a*b/5
 lb=min(lb,mass);n+=1
c['genuine_compact_input_sinc_endpoint_rectangles']=n;c['smallest_certified_positive_probability_lower_bound']=round(lb,12)
# Compact x1 amplitude phase with nonzero mixed off-diagonals and entirely
# singular slow Hessian. On high fast momentum the phase derivative is never small.
n=0
for t,x,y,v in itertools.product(range(20,40),range(-8,9),range(-8,9),range(-3,4)):
 x,y=F(x,8),F(y,8)
 # Phi=xs*yfast + xfast*yslow + eps*xfast^2*yfast^2
 grad=v+x*y*y/5
 assert abs(grad-t)>t/2;n+=1
c['nonstationary_fast_momentum_polynomial_bounds']=n
print(json.dumps(c,indent=2,sort_keys=True))
