if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite actual-angle tests and exact conditional vacuum budgets; not an asymptotic proof."""
import itertools,math,json
from fractions import Fraction as Q
from collections import Counter
import numpy as np
C=Counter();E=Counter()
def ok(k,v):
 if not v:raise RuntimeError(k)
 C[k]+=1
def near(k,e,tol):
 err=float(np.max(abs(e))); E[k]=max(E[k],err); ok(k,err<tol)
for N,age in [(4001,31),(8191,49),(16001,71)]:
 t=age/N
 for d0,d1 in [(.5,1.35),(.71,1.07),(0.,1.4)]:
  n0=round(N*d0/2);n1=round(N*d1/2)
  aa=np.r_[np.pi*(np.arange(n0)+.33)/max(n0,1),np.pi+np.pi*(np.arange(n1)+.57)/max(n1,1),np.full(N-n0-n1,2.88)]
  def H(z):
   w=np.exp(1j*(z-aa));return np.mean((1+w)/(1-w))
  def V(x,y):return y/2+np.log(abs(1-np.exp(-y+1j*(x-aa)))).mean()
  for a,d in [( .72,d0),(1.41,d0),(4.07,d1),(5.5,d1)]:
   v=H(a+1j*t).imag
   if d==0:ok('vacuum_real_but_not_necessarily_zero_drift',H(a+1j*t).real<.04 and abs(v)>.04);continue
   for x in [-1.4,-.17,.71,2.1]:
    for y in [.31,.76,1.,2.71]:
     near('nonunit_locally_flat_centered_shape',H(a+t*(x+1j*y))-1j*v-d,.11)
   z=a+t*(-v+1j*d)/2
   for _ in range(50):z=a+1j*t*H(z)/2
   near('complex_stationary_drift',z-a-1j*t*H(z)/2,1e-12)
   c=float(z.real);b=float(z.imag)
   near('nonunit_saddle_density',2*b/t-d,.06)
   ok('positive_saddle_height',b>t*d*.45)
   # Finite true potential, all integer windings and both remote/vacuum sectors.
   p0=V(c,b)
   for dr in list(np.linspace(-4*np.pi,4*np.pi,101))+[2.88-c,2.88-c+2*np.pi]:
    delta=dr*dr/(2*t)+(c-a)*dr/t+V(c+dr,b)-p0
    ok('full_wrapped_horizontal_nonunit',delta>=dr*dr/(4*t)-1e-13)
   for k in [.07,.24,.66,1.09,2.9,11.]:
    y=k*b;loss=(-b*b+y*y)/(2*t)+p0-V(c,y)
    ok('full_wrapped_vertical_nonunit',loss>=.12*(y-b)**2/t-1e-12)
   for delta in [-.79,.16,.63,1.04]:
    K=np.exp(2*np.pi*delta*((c-a)/t-np.pi*delta/(N*t)))*(2*b/t)*np.sinc(2*delta*b/t)
    ref=np.exp(-np.pi*v*delta)*d*np.sinc(delta*d)
    ok('gauged_crossing_finite',abs(np.exp(np.pi*v*delta)*(K-ref))<.55)
for d in [.25,.5,1.5,2.7]:
 for v in [-1.1,-.36,.62,1.43]:
  for n in [2,3,5,7]:
   x=np.linspace(-.6,.7,n)+.077*np.sin(np.arange(n))
   S=d*np.sinc(d*(x[:,None]-x[None,:]));h=np.exp(np.pi*v*x);G=h[:,None]/h[None,:]*S
   near('conjugating_gauge_exact_determinant',np.linalg.det(G)-np.linalg.det(S),2e-11)
for n in [2,3,4,5]:
 for ids in itertools.product(range(3),repeat=n):
  if 0 not in ids:continue
  p=[Q(2*i+1,n*n) for i in range(n)];rho=sum(w*d for w,d in zip(p,ids))
  for extra in [Q(),Q(1,9),Q(1)]:
   actual=sum(w*(d if d else extra) for w,d in zip(p,ids))
   ok('exact_zero_sector_budget',(actual<=rho)==(extra==0))
ok('unit_budget_alone_cannot_dispose_vacuum',Q(1,2)+Q(1,4)<=1 and Q(1,2)+Q(1,4)>Q(1,2))
for d in [.25,.8,1.3,1.92]:
 for age in [9.,21.,53.]:
  for x in [-1.7,-.2,.51,1.23]:
   z=np.exp(-d*age+2j*np.pi*d*age*x);D=d*((1+z)/(1-z)).real
   ok('moving_origin_ergodic_smoothing_lattice',abs(D-d)<=2*d*abs(z)/(1-abs(z))+1e-14)
print(json.dumps({'counts':dict(sorted(C.items())),'total':sum(C.values()),'numerical_max_errors':dict(sorted(E.items())),'scope':'finite deterministic mixed-density/vacuum arrays, true stationary and winding controls; no proof of analytic compactness or order of limits'},sort_keys=True,indent=2))
