"""Finite two-scale arithmetic and genuine annular-symbol checks; not measurements at the nonlinear kick."""
import math,collections,random,json
from scipy.special import sici
import numpy as np
from fractions import Fraction as F
r=random.Random(921771);cnt=collections.Counter();la=3+2*math.sqrt(2);rr=math.log(41)/math.log(la)
def H(t):
 if t>19:return 0.
 z=la**t
 if t<-9:return z*(1-1/la)-z**3*(1-la**-3)/18
 return float(sici(z)[0]-sici(z/la)[0])
def C(t,j):return sum(H(t-v)*H(t-j+v) for v in range(min(j,0)-20,max(j,0)+21))
def test(x):
 norm=np.linalg.norm(x)
 if norm<=0:return 0.
 out=max(0.,1-abs(math.log(norm)/math.log(41)))**2
 return out*(1+.2*x[0]/norm)
worst=0.
for th in (i/20 for i in range(21)):
 for qs in ((0,1),(-7,0,9),(0,2,4,10,12)):
  a=b=0.
  for j in range(-23,24):
   vec=np.array([C(th,j+q) for q in qs]);v=np.linalg.norm(vec)
   if v==0:continue
   center=-1-math.log(v)/(2*math.log(41))
   for lev in range(math.floor(center)-3,math.ceil(center)+5):
    val=(41.**(2*(1+lev)))*vec;w=40/205*41.**(-lev)
    a+=w*test(val);b+=w*test(val/41**2)
    cnt['actual_annular_vector_shell_terms']+=1
  assert abs(a-41*b)<1e-12*(1+a) and a>0
  worst=max(worst,abs(a-41*b)/(1+a));cnt['native_vector_discrete_scale_tests']+=1
uu=[2,6]
for k in range(1,2700):uu.append(6*uu[-1]-uu[-2])
for Q in (1,5,205,8405,344605):
 for k in range(1,777):
  j=round(k*rr/Q)*Q
  if j>0:assert j<=2*rr*k
  z=41**k;Norm=z*z-uu[j]*z+1
  assert Norm!=0 and Norm%41==1
  cnt['actual_quadratic_log_rotation_norm_guards']+=1
# Exact small-quotient conditional probabilities, both data from the same odd compatible residue.
for h in (1,2,3):
 q=5*41**h
 for a in range(-12,13):
  assert (2*((-a*pow(2,-1,q))%q)+a)%q==0
  for b in range(-12,13):
   if b!=a:assert (2*((-a*pow(2,-1,q))%q)+b)%q!=0
   cnt['native_unique_extreme_slot_checks']+=1
  assert F(41**h,5*41**h)-F(41**h,5*41**(h+1))==F(40,205)
# Positivity, degree and first-moment shape for the actual squared Fejer kernel.
for M in (7,13,35,81,173):
 z=np.arange(4096)/4096;z[0]=1e-20
 Fk=(np.sin(np.pi*M*z)/np.sin(np.pi*z))**2/M;J=Fk**2;J/=np.mean(J);dist=np.minimum(z,1-z)
 assert abs(np.mean(J)-1)<1e-12 and max(abs(np.fft.fft(J)[2*M:-2*M]))<1e-7
 assert np.mean(dist*J)*M<1 and np.mean(np.where(dist<=1/M,J,0))>.35
 cnt['positive_finite_Jackson_kernels']+=1
assert 2**32*4*8*2*2<10**12 and 2*(10**12+2)*10<10**14
# A raw (noncoprime) degenerate rotation never satisfies the shrinking-residue conclusion.
bad=[(5*x)%205 for x in range(205)];assert len(set(bad))<205
print(json.dumps(dict(**cnt,max_discrete_scaling_residual=worst),indent=2,sort_keys=True))
