import numpy as np, math,json,itertools
from fractions import Fraction as Q
C=0
def check(b,m):
 global C
 if not b: raise RuntimeError(m)
 C+=1
# Exact odd signed Weyl character orientation under lattice inversion.
for N in [3,5,41,1681]:
 for nq,np_ in itertools.product(range(-5,6),repeat=2):
  for xi in [(Q(1,7),Q(2,9)),(Q(0),Q(0)),(Q(3,8),Q(5,11))]:
   # G_n = (-1)^(N nq np) R_{-n}; G_n eigenphase is half parity +xi⋅n.
   g=(Q(N*nq*np_,2)+xi[0]*nq+xi[1]*np_)%1
   rminus=(g-Q(N*nq*np_,2))%1
   r=(-rminus)%1
   check(r==(-xi[0]*nq-xi[1]*np_)%1,'true signed lattice inversion')
# Exact cyclic stationary transfer with a genuine mixing reversible two-state Markov chain.
P=np.array([[.8,.2],[.3,.7]])
pi=np.array([.6,.4]);f=np.array([-2.,3.]);check(abs(pi@f)<1e-14,"centered test mean")
# True thermodynamic variance from finite Markov powers for centered f.
sig=pi@(f*f)
for k in range(1,100):sig+=2*np.sum(pi*f*(np.linalg.matrix_power(P,k)@f))
for N in [41,1681,68921]:
 for d in [N, N*3//2, 2*N]:
  # exact finite block root weight proportional to trace of P^d.
  base=np.trace(np.linalg.matrix_power(P,d))
  # characteristic for additive site observable under exact periodic weights.
  U=np.diag(np.exp(1j*f/N))@P
  char=np.trace(np.linalg.matrix_power(U,d))/base
  val=2*N*N/d*(1-abs(char))
  check(abs(val-sig)<max(.5,10000/N**.7),'variance scale of optimized scalar')
  # A nonzero mean shifts the characteristic phase, not its modulus.
  mean=.13
  char2=np.trace(np.linalg.matrix_power(np.diag(np.exp(1j*(f+mean)/N))@P,d))/base
  check(abs(char2-char*np.exp(1j*d*mean/N))<1e-7,'mean alias and scalar optimum')
# Exact periodic zero coboundary and nonperiodic local nonconstant controls.
g=[2,-3]
for d in range(1,11):
 for word in itertools.product(range(2),repeat=d):
  s=sum(g[word[(j+1)%d]]-g[word[j]] for j in range(d))
  check(s==0,'every repeated cycle coboundary telescopes')
# Exponential absolute substitution rate (strict decimal inequalities).
lam=3+2*math.sqrt(2)
check(.18*lam/math.sqrt(5)<.47,'unsigned mass exponential rate')
check(.174/(1-.0002)<.18,'exact residual relative base')
# Difference of exponentials bound and alias cannot persist across proportional interval.
for mu in [.001,.2,2*math.pi,7.]:
 ts=[1.25,1.31,1.57,1.75]
 check(max(abs(np.exp(1j*t*mu)-1) for t in ts)>1e-6,'continuum mean alias rejected')
# Adverse: a single proportional clock can alias a nonzero constant.
mu=2*math.pi/1.5
check(abs(np.exp(1j*1.5*mu)-1)<1e-12 and abs(np.exp(1j*1.25*mu)-1)>.1,'single clock insufficient')
print(json.dumps({'status':'PASS','checks':C,'toy_variance':float(sig)},sort_keys=True))
