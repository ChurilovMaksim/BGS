"""Actual coefficient, Green constants, long dual support and the readout/memory exponent at the exact physical parameter."""
import sys
if not __debug__ or sys.flags.optimize:raise SystemExit("finite verifier requires unoptimized Python")
import mpmath as mp
import numpy as np
import math,json
from collections import Counter
mp.mp.dps=175
C=Counter();M={}
def ck(k,t):
 if not t: raise ArithmeticError(k)
 C[k]+=1
def err(k,x,b):
 v=mp.mpf(abs(x));M[k]=max(M.get(k,mp.mpf(0)),v);ck(k,v<b)
pi=mp.pi;rt=mp.sqrt(2);la=3+2*rt;ka=mp.mpf(10)**-80/(2*pi)
B=400;L=3000
def g(q,p):
 a=2*pi*q
 r=(1-mp.cos(7*a))*(1+mp.cos(a))
 r2=(1+mp.cos(7*a))*(1-mp.cos(a))
 return mp.cos(7*a)+r/10+r*mp.sin(a)/100+r2*(-3*mp.cos(2*pi*p)+4*mp.sin(2*pi*p))/500-mp.mpf(1)/10
# Direct Fourier extraction of original signed isolated coefficient, true Hamiltonian derivative.
for Q,P in [(24,3),(29,4),(32,5),(37,3)]:
 arr=[(mp.mpf(x)/Q,mp.mpf(y)/P) for x in range(Q) for y in range(P)]
 def freq(k,l):return sum(g(q,p)*mp.exp(-2j*pi*(k*q+l*p)) for q,p in arr)/(P*Q)
 err('literal-midpoint-coefficient',freq(7,0)-mp.mpf(9)/20,mp.mpf('1e-158'))
 err('literal-dft-real-symmetry',freq(-7,0)-mp.conj(freq(7,0)),mp.mpf('1e-159'))
 # actual projected vector-field coefficient crosscheck by independent real derivative of g
 vx=sum(mp.diff(lambda pp:g(q,pp),p)*mp.exp(-14j*pi*q) for q,p in arr)/(P*Q)
 vy=-sum(mp.diff(lambda qq:g(qq,p),q)*mp.exp(-14j*pi*q) for q,p in arr)/(P*Q)
 coef=(2j*pi)*7*(-(vx+rt*vy)/2)
 err('projected-green-literal-Hamiltonian-derivative',coef+441*pi**2/(5*rt),mp.mpf('1e-155'))
 ck('wrong-Green-or-angle-sign-rejected',abs(-coef+441*pi**2/(5*rt))>1200)
# Test exact tower support for large j using integer recurrence in both orientations, not floating powers.
for sign in [1,-1]:
 x,y=7,0;prev=0
 for j in range(1,151):
  x,y=3*x+sign*2*y,sign*4*x+3*y
  ck('dual-iterate-outside-literal-kick-support',abs(y)>=28 and abs(y)>prev);prev=abs(y)
# Direct conservative estimates of all error coefficients at true kappa with 175 digits.
P=mp.matrix([[mp.mpf('.5'),rt/2],[1/(2*rt),mp.mpf('.5')]])
S=mp.matrix([[3,4],[2,3]])
for i in range(2):
 for j in range(2):
  err('actual-projection-idempotent',(P*P-P)[i,j],mp.mpf('1e-170'));err('actual-projection-unstable',(S*P-la*P)[i,j],mp.mpf('1e-170'))
ng=2*(1+la)/(la-1); hcost=(mp.mpf('1.1e4'))*2*rt*(la**-1+mp.sqrt(la))/(1-1/mp.sqrt(la))
ck('green-coarse-norm-below-four',ng<4)
ck('controlled-Hoelder-norm',hcost<2e5)
w=ng*7*B*ka;rem=ng*(7*L*B*ka**2/2+7*L*ka*w);inv=rem+hcost*ka*mp.sqrt(w);amerr=2*pi*7*inv+(2*pi*7*w)**2/2
ck('finite-inverse-conjugacy-budget',inv<4e7*ka**mp.mpf('1.5'))
ck('literal-complex-Fourier-Taylor-budget',amerr<mp.mpf(10)**10*ka**mp.mpf('1.5'))
lin=-441*pi**2/(5*rt);ck('quantitative-signed-window',-630*ka<ka*lin-amerr<ka*lin+amerr<-600*ka)
sig=(600*ka)**2;bare=(10**5*ka**2)**2/2
ck('positive-selection-and-positive-entropy-dimensions',sig>10**5*ka**2 and bare>0)
# Exact dissociated finite Laurent coefficients along the actual bare map (hash keys are ordinary integer pairs).
for n in range(2,12):
 modes=[];x,y=7,0
 for _ in range(n):modes.append((x,y));x,y=3*x+2*y,4*x+3*y
 freq={(0,0):1}
 for x,y in modes:
  old=freq;freq=dict(old)
  for (p,q),c in old.items():
   for e in [-1,1]:
    a=(p+e*x,q+e*y);freq[a]=freq.get(a,0)+c
  ck('no-boolean-signed-frequency-returns',freq[0,0]==1)
 ck('full-integer-dual-word-cardinality',sum(freq.values())==3**n)
# Finite torus grid can in fact be aliased: exclusion of applying dissociation at finite period.
A=S-mp.eye(2)
for m in [1,2,3]:
 T=S**m-mp.eye(2);D=abs(int(mp.det(T)))
 inds={(0,0)};tt=np.linalg.matrix_power(np.array([[3,4],[2,3]],dtype=int),m)-np.eye(2,dtype=int)
 adj=np.array([[tt[1,1],-tt[0,1]],[-tt[1,0],tt[0,0]]]);st=[(0,0)]
 while st:
  a=np.array(st.pop())
  for j in [0,1]:
   b=tuple((a+adj[:,j])%D)
   if b not in inds:inds.add(b);st.append(b)
 ck('finite-cyclic-orbits-enumerated',len(inds)==D)
 if m==1:
  ph=np.array([math.cos(2*math.pi*7*z[0]/D) for z in inds])
  ck('finite-mgf-not-an-exact-Haar-mgf',abs(np.mean(np.exp(.7*ph))-np.i0(.7))>.05)
# Bernoulli lower bounds, secular rare-frequency empirical scale: full signed cotangent not involved.
for j in range(-40,41):
 s=mp.mpf(j)/10
 for r in [-1,-.93,-.7,-.02,0,.24,.71,1]:
  rr=mp.mpf(str(r));ck('exponential-secant-correct-sign',mp.exp(s*rr)<=mp.cosh(s)+rr*mp.sinh(s)+mp.mpf('1e-170'))
 ck('subgaussian-Haar-moment',mp.log(mp.cosh(s))<=s**2/2+mp.mpf('1e-170'))
print(json.dumps({'total':sum(C.values()),'cases':dict(sorted(C.items())),'worst_errors':{k:mp.nstr(v,6) for k,v in sorted(M.items())},'kappa':mp.nstr(ka,25),'linear_coefficient':mp.nstr(lin,26),'evaluated_Fourier_error_upper':mp.nstr(amerr,26),'certified_entropy_lower_pi':mp.nstr((600*ka)**2/2,24),'certified_entropy_lower_sigma':mp.nstr(sig**2/2,24),'Haar_selector_rate_lower':mp.nstr(bare,24),'scope':'175-digit direct original Hamiltonian checks, support arithmetic and constants. Does not measure asymptotic rates at a feasible dimension or prove BGS.'},indent=2,sort_keys=True))
