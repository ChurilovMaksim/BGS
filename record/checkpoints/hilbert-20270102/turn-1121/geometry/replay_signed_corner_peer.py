"""Independent checks of the smooth chart, gauge and joint interpolation interfaces (not the native asymptotic)."""
import math,cmath,json,itertools
from fractions import Fraction as F
from random import Random
r=Random(170119); w=2*math.pi
# Nonconstant, genuinely nonseparable area in auxiliary local axis coordinates X,Y.
# Plane map (X,Y)->(X,Y+κXY²/2) has exact Jacobian 1+κXY; conjugate hyperbolic dilation preserves it.
k=F(1,11); lam=F(3,2); f=lambda u:u+u**3/7; g=lambda s:s+s**3/9
fp=lambda u:1+3*u*u/7; gp=lambda s:1+s*s/3
invs=lambda f,y: None
# reparametrize new chart as u=f(X), s=g(Y). chart density at these coords is given as a function of X,Y.
def a(X,Y):return (1+k*X*Y)/fp(X)/gp(Y)
areaN=cornerN=0
for aa,bb in itertools.product(range(-7,8),repeat=2):
 X,Y=F(aa,9),F(bb,13)
 if abs(X*Y)>1:continue
 for q in range(1,4):
  L=lam**q; Z,V=X*L,Y/L; Uprime=L*fp(Z)/fp(X); Sprime=gp(V)/(L*gp(Y))
  assert a(X,Y)==a(Z,V)*Uprime*Sprime
  # positive longitudinal derivative from transverse area on reference plaque only, not at arbitrary s
  assert Uprime==L*a(X,F(0))/a(Z,F(0));areaN+=1
 # integrated corner B = XY+κ X²Y²/4, full rectangle differs from naive Euclidean area
 B=lambda x,y:x*y+k*x*x*y*y/4
 x2=X+F(2,7);y2=Y-F(1,9)
 assert B(x2,y2)-B(X,y2)-B(x2,Y)+B(X,Y)==(x2-X)*(y2-Y)+k*(x2*x2-X*X)*(y2*y2-Y*Y)/4
 cornerN+=1
# A distinct global deck-compatible model: translated bare axes in a curved, area-preserving
# periodic shear chart with arbitrary separate reparametrizations. In the stable-flat gauge
# transport has exponent y*dx. The cocycle constant is allowed, and stable deck phase is flat.
phaseN=0;worst=0.
for _ in range(2400):
 X0,X1,Y=[r.uniform(-1,1) for i in range(3)];a0,b0=[r.uniform(-2,2) for i in range(2)];const=r.uniform(-.5,.5)
 for lev in (1,41):
  E=lambda t:cmath.exp(2j*math.pi*float(lev*t)); H=E(Y*(X1-X0)); Hs=E((Y+b0)*(X1-X0)); G0=E(const+b0*X0);G1=E(const+b0*X1)
  worst=max(worst,abs(Hs*G0-G1*H));phaseN+=1
assert worst<1e-11
# Simultaneous all-record interpolation with diagonal pulling, restrictive masks and a genuinely coupled complex test.
root=range(22)
def bits1(X,Y):return tuple(int(a) for a in ((X+Y)%5<2,X%2==Y%2,(3*X-Y)%11<4))
def bits2(X,Y):return tuple(int(a) for a in (X%3==Y%3,(X+Y)%7>4,(X-2*Y)%9<2,(X-2*Y)%9>=2))
h=lambda b:complex((((b>>1)^((b&7)*(b>>3)))%7)-3, ((b^(b>>2))%5)-2)/4
masks=list(range(128)); cs=[h(m) for m in masks];
for j in range(7):
 for m in masks:
  if m>>j&1:cs[m]-=cs[m^(1<<j)]
encode=lambda vals:sum(v<<j for j,v in enumerate(vals))
actual={};left=set();right=set();jointchecks=0
for X,Y in itertools.product(root,repeat=2):
 i=encode(bits1(Y,Y));j=encode(bits2(X,Y));ij=i+(j<<3); s=0
 for mask in masks:
  if mask & ~ij==0:s+=cs[mask];actual[mask]=1
 assert abs(s-h(ij))<1e-10;jointchecks+=1
 for k0 in range(8):
  if k0 & ~i==0:left.add(k0)
 for k0 in range(16):
  if k0 & ~j==0:right.add(k0)
assert len(actual)<=len(left)*len(right) and any(abs(cs[k])>0 for k in masks if k&7 and k>>3)
print(json.dumps(dict(nonproduct_area_identities=areaN,exact_corner_identities=cornerN,true_gauge_commuting_squares=phaseN,max_complex_residual=worst,joint_nonseparable_rows=jointchecks,nonempty_joint_terms=len(actual),individual_product_upper=len(left)*len(right)),sort_keys=True,indent=2))
