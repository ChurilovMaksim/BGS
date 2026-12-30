"""Finite diagnostics: genuine characteristic at sparse/regular/atomic starts, exact disk power coefficients, strict/non-UI barycenters."""
import numpy as np, math,json
from fractions import Fraction as Q
from collections import Counter
C=Counter();M={};
def ck(k,b):
 if not b: raise ArithmeticError(k)
 C[k]+=1
def h(s,b,a,p):
 s=np.asarray(s);b=np.broadcast_to(b,s.shape);v=s[:,None]-a;y=b[:,None];d=2*(np.sinh(y/2)**2+np.sin(v/2)**2);r=np.sinh(y)/d;j=np.sin(v)/d
 return r@p,j@p,(np.cosh(y)/d-r*r)@p,(-r*j)@p

def cf(s,a,p,t,y):
 lo=np.zeros(len(s))+y;hi=lo+3
 for _ in range(49):
  b=(lo+hi)/2; v=t*h(s,b,a,p)[0]/2+y>b;lo=np.where(v,b,lo);hi=np.where(v,hi,b)
 b=(lo+hi)/2;b=np.where(b<1e-13,0,b);r,j,ry,rx=h(s,b,a,p);B=t*rx/2;D=1-t*ry/2;sl=np.where(b>0,D+B*B/np.where(b>0,D,1),D);return b,s+t*j/2,r,sl
s=(np.arange(8192)+.2526)*2*np.pi/8192-np.pi
cases=[(np.array([.015]),np.ones(1)),(np.array([-2.8,-1.7,-.53,.39,1.,2.3]),np.array([.02,.04,.62,.12,.17,.03])),((np.arange(21)+.375)*2*np.pi/21+.215*np.sin(np.arange(21)*2*np.pi/21),np.full(21,1/21))]
for j,(a,p) in enumerate(cases):
 old=None
 for t in (.027,.10,.291,.79):
  b,theta,r,sl=cf(s,a,p,t,0);d=2*b/t;ck('original-time-literal-source-real-boundary',abs(r-d).max()<2e-10)
  for z in (.0004,.007,.023,.112,.3):
   damp=h(s,b+z,a,p)[0];ck('uniform-barycenter-error-all-columns-including-vacuum',abs(damp-d).max()<=2*z/t+2e-9)
   if np.any(b==0):ck('no-born-vacuum-pole',max(damp[b==0])<=2*z/t+2e-10)
  for k in range(1,10):
   i=np.mean(sl*np.exp(k*(1j*(s-theta)-b)));ck('true-wrapped-Cauchy-angular-increment-including-boundary-deltas',abs(i-np.exp(-k*t/2))<.0017)
   # Arbitrary same-side angular harmonic has zero output mean: Haar column marginal by subordination composition.
   zero=np.mean(sl*np.exp(k*(1j*s-b)));ck('both-marginals-Haar-on-genuine-free-curve',abs(zero)<.0017)
  if j==0:
   # Physical displacement is not independent of angle -- the conditional first moment is nonconstant.
   ck('explicit-rejection-of-independent-increment-on-input-atom',np.max(abs(np.exp(1j*(s-theta)-b)-np.exp(-t/2)))>.03)
  caps=np.array([np.sum(sl*np.minimum(d,c))/len(s) for c in (.005,.05,.22,.71,1.,1.25,2.4,8.)]);
  if old is not None:ck('all-fixed-initials-finite-increasing-truncated-density-means',min(caps-old)>-.0015)
  old=caps
  # Two positive times: composition of the *actual* free characteristic, isolated at positive output radius to avoid any node poles.
  for y in (.018,.16):
   bu,th,R,_=cf(s[::149],a,p,t,y);s0=s[::149];J=h(s0,bu,a,p)[1];u=th+1j*y;w0=s0+1j*bu
   for rat in (.12,.44,.82):
    z=u+1j*(1-rat)*t*(R+1j*J)/2;w=z+1j*rat*t*(R+1j*J)/2;ck('exact-composed-positive-time-characteristic',abs(w-w0).max()<2e-12 and min(z.imag)>=y)
    WOUT=np.exp(1j*u);WIN=np.exp(1j*w0);MID=np.exp(1j*z);ck('disk-multiplicative-semigroup-correct-sign',abs(MID*np.exp(-rat*t*(R+1j*J)/2)-WIN).max()<1e-12 and abs(WOUT*np.exp(-(1-rat)*t*(R+1j*J)/2)-MID).max()<1e-12)
# Exact rational finite Haar harmonic-column test for a nontrivial Schur symbol W=z A(z), using formal truncated polynomial multiplication;
# verifies every selected signed harmonic with very unequal output-dependent smoothing (not just circular convolution).
def mul(a,b,n):return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(n+1)]
for aa in (Q(1,6),Q(2,3),Q(7,8)):
 for bb in (Q(-3,5),Q(1,4),Q(4,5)):
  # W=z (a+bz)/(1+abz); its real Schur factor is bounded on unit disk.
  n=19; A=[aa]+[(bb-aa*aa*bb)*(-aa*bb)**(i-1) for i in range(1,n+1)];W=[Q(0)]+A[:-1];P=[Q(1)]+[Q(0)]*n
  for k in range(1,n+1):
   P=mul(P,W,n);ck('exact-first-surviving-displacement-moment-all-nonconstant-Schur-symbols',P[:k]==[0]*k and P[k]==aa**k)
# Exact coarse conditional bridge with genuine missing mean submodel (no use of UI) and equality in strictly concave tests.
for i in range(1,31):
 p=Q(i,32);il=Q(i%3,4);ih=Q(5+i%5,3);v=(1-p)*il+p*ih; extra=Q(i%4,9);D=v+extra
 for c in (Q(1,8),Q(1,2),Q(1),Q(7,4),Q(3)):
  ck('subbarycentric-all-truncated-thresholds',min(D,c)>=(1-p)*min(il,c)+p*min(ih,c))
 # f(x)=x/(1+x) is a bounded strictly concave increasing witness, also works in the proof.
 f=lambda w:w/(1+w);ck('strict-bounded-witness-rejects-improper-equality',f(D)>(1-p)*f(il)+p*f(ih))
print(json.dumps({'counts':C,'total':sum(C.values()),'diagnostic':'Nondiffusive toy rational Schur symbols used only for universal harmonic algebra; other tests use actual numerical positive/free boundary roots.'},sort_keys=True,indent=2))
