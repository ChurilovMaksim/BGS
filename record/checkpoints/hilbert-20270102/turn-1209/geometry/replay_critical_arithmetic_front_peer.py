"""Independent exact Taylor certificates, profinite mixed-sign controls, and tower clock arithmetic."""
from fractions import Fraction as F
import math,itertools,random,collections,json
import numpy as np
from scipy.special import sici
import mpmath as mp
mp.mp.dps=100;la=3+2*math.sqrt(2);r=math.log(41)/math.log(la);beta=math.log(math.pi/math.sqrt(2))/math.log(la)
def T(z):
 poly=sum(((-1)**k*z**(2*k+1))/((2*k+1)*math.factorial(2*k+1)) for k in range(41))
 err=z**83/(83*math.factorial(83));return poly-err,poly+err
lo,hi=T(F(3));assert lo>F(46,25)
lo2,hi2=T(F(35,2));assert hi2<F(157,100)
sqmin=F(1414213,10**6);sqmax=F(1414214,10**6);assert sqmin**2<2<sqmax**2
assert 3/(3+2*sqmin)<F(13,25) and 3*(3+2*sqmin)>F(35,2)-F(1,50) and 3*(3+2*sqmax)<F(35,2)+F(1,50)
t0=math.log(3)/math.log(la)
def H(t):
 if t>19:return 0.
 z=la**t
 if t<-9:return z*(1-1/la)-z**3*(1-la**-3)/18
 return float(sici(z)[0]-sici(z/la)[0])
def C(t,j):return sum(H(t-v)*H(t-j+v) for v in range(min(j,0)-20,max(j,0)+21))
def vp(x):
 assert x
 k=0
 while x%41==0:k+=1;x//=41
 return k
def kt(x):
 return 1 if x%5 else 41**(2*(1+vp(x//5)))
assert C(t0,-1)<-.25 and C(t0,0)>.5
cnt=collections.Counter();R=90
for s in (4,5,7,9):
 for j0 in (-1,11):
  for m in (1,3,7):
   for t in ((t0,t0-.01,t0+.01) if j0==-1 else (.07,.47,.86)):
    coeff=[0.,0.]
    for j in range(-R,R+1):
     # w=-j0+5·41^s m/2 in actual Z/5 x Z_41: odd numerator prevents an infinite-valuation site.
     val=kt(5*41**s*m+2*(j-j0))
     if j!=j0: assert val<=1681*(1+abs(j-j0))**2
     for i in [0,1]:coeff[i]+=val*C(t,j+i)
    if j0==-1:assert coeff[0]<0 and coeff[1]>0
    else:assert min(coeff)>0
    cnt['genuine_compatible_profinite_two_parity_sign_witnesses']+=1
# Exact empirical upper count counting the possible d first (the bound is uniform before taking X->infinity).
X=35000;u=np.floor(beta+r*np.arange(1,X+1)).astype(np.int64)
z=2*u;D=int(max(z))+76
for Q in (5,205):
 cell=(u%Q)*4+np.floor((beta+r*np.arange(1,X+1)-u)*4).astype(int)
 counts=np.bincount(cell,minlength=4*Q)
 assert np.max(abs(counts-X/(4*Q)))<21
 cnt['real_fraction_by_odd_residue_cells']+=len(counts)
for j in range(-40,41):
 d=z+j
 for s in (1,2,3):
  valid=(d>0)&(d%(5*41**s)==0)
  assert np.count_nonzero(valid)<=D//(5*41**s)
  cnt['empirical_rare_center_bounds']+=1
# Finite-quotient conditional probability versus a single high order (correct shared residue, not iid K's).
for v in (0,1,2):
 M=5*41**(v+2);interval=range(v+1,19)
 ev=[w for w in range(0,M,5*41**v) if (w//(5*41**v))%41]
 assert len(ev)==(M//(5*41**v))-(M//(5*41**(v+1)))
 for e in interval:
  if e<41**v:
   for w in ev[::9]:
    assert math.gcd((w+e)%M,M)==math.gcd(e,M)
    cnt['finite_shared_residue_native_offpeak_controls']+=1
out=dict(cnt);out.update(exact_Taylor_rational_brackets=5,critical_C_minus1=C(t0,-1),critical_C_zero=C(t0,0))
print(json.dumps(out,sort_keys=True,indent=2))
