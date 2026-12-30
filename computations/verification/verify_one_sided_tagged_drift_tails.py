#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if not __debug__ or sys.flags.optimize:raise SystemExit('refuses optimized Python')
import math,cmath,itertools,json
from collections import Counter
from fractions import Fraction as Q
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
C=Counter();S={};pi=math.pi
def ck(b,k):
 if not b:raise AssertionError(k)
 C[k]+=1
def maxv(k,x):S[k]=max(S.get(k,0.),float(x))
# Macro atoms plus genuinely variable AC loss. No tiny Monte-Carlo tail bins:
# condition analytically on the ordinary origin, resolve each cotangent pole,
# and integrate the exact conditional Cauchy tail or truncated first moment.
ac=.57; beta=.27; atoms=[(.177,.19),(.639,.24)];edges=[atoms[0][0],atoms[1][0],1+atoms[0][0]]
def f(a):return ac*(1+beta*math.cos(2*pi*a))
def los(a):return f(a)*(.32+.19*math.sin(4*pi*a))
def h(a):return -pi*ac*beta*math.sin(2*pi*a)-sum(pi*w/math.tan(pi*(a-x)) for x,w in atoms)
def hp(a):return -2*pi*pi*ac*beta*math.cos(2*pi*a)+sum(pi*pi*w/math.sin(pi*(a-x))**2 for x,w in atoms)
def integral(fun,cuts):
 return sum(quad(fun,a,b,epsabs=5e-12,epsrel=5e-12,limit=180)[0] for a,b in zip(cuts,cuts[1:]) if b>a)
ps=[(1,{},{}),(1.2,{1:.31},{2:-.23}),(1.8,{2:-.42,3:.13},{1:.37}),(2.3,{1:.2,3:-.19},{1:-.39,4:.32})]
for p0,pc,psin in ps:
 p=lambda a:p0+sum(y*math.cos(2*pi*k*a) for k,y in pc.items())+sum(y*math.sin(2*pi*k*a) for k,y in psin.items());sing=sum(q*p(a) for a,q in atoms);missing=integral(lambda a:p(a)*los(a),edges);E=sing+missing;bp=0.
 for k in set(pc)|set(psin):
  Hk=2j*pi*(sum(q*cmath.exp(-2j*pi*k*a) for a,q in atoms)+(ac*beta/2 if k==1 else 0));bp+=((pc.get(k,0)+1j*psin.get(k,0))/2*Hk).real
 for x in (24.,93.,310.,1050.):
  cuts=edges.copy();roots={}
  for lo,hi in zip(edges,edges[1:]):
   for sign in (-1,1):
    root=brentq(lambda a:h(a)-sign*x,lo+1e-13,hi-1e-13,xtol=5e-15);roots[(lo,sign)]=root
    width=pi*los(root)/hp(root)
    for k in (-8,-1,0,1,8):
     q=root+k*width
     if lo<q<hi:cuts.append(q)
  cuts.sort()
  for s in (-1,1):
   tail=x*integral(lambda a:p(a)*math.atan2(pi*los(a),x-s*h(a))/pi,cuts)
   pure=x*sum(integral(p,([roots[lo,1],hi] if s==1 else [lo,roots[lo,-1]])) for lo,hi in zip(edges,edges[1:]));res=x*integral(lambda a:p(a)*math.atan(pi*los(a)/x)/pi,edges)
   ck(abs(tail-E)<3/x and abs(pure-sing)<3/x,'both uncentered singular and pure Hilbert tails recover the atom-tag weight with correct separate signs');ck(0<=missing-res<3/x**2,'each centered conditional Cauchy tail isolates only the diffuse missed density');
   if x>1000:maxv('max_absolute_uncentered_tail_error_at_1050',abs(tail-E))
  def trunc(a):
   u=h(a);v=pi*los(a); mass=1-(math.atan2(v,x-u)+math.atan2(v,x+u))/pi
   return p(a)*(u*mass+v/(2*pi)*math.log(((x-u)**2+v*v)/((x+u)**2+v*v)))
  bm=integral(trunc,cuts);ck(abs(bm-bp)<7/x,'symmetric physical cutoff retains genuine distributional Hilbert coefficient rather than a naive mean');
  if x>1000:maxv('max_abs_truncated_Hilbert_coefficient_error_at_1050',abs(bm-bp))
# Nonergodic, correlated (D,R), analytic disk. Add independent Cauchy loss
# after the disk and see that only its mean intensity deficit remains in tails.
angles=2*pi*(np.arange(1024)+.397)/1024
for f0,r0,eps in itertools.product((.6,1.3,2.1),(.41,.89),(.18,.37)):
 m=f0*r0; W=m*(eps*np.exp(1j*angles)+(.3+.23j)*np.exp(2j*angles));R=m+W.imag/pi;d=W.real;ck(R.min()>0 and abs(d.mean())<1e-14 and abs(R.mean()-m)<1e-14,'analytic conditional middle law with variable actual component widths')
 for x in (13,41,131,401):
  for sign in (-1,1):
   v=x*np.mean(np.arctan2(pi*(f0-m),x-sign*d))/pi;ck(abs(v-(f0-m))<8/x**2,'nonergodic dependent analytic disk with a Cauchy loss, both exact conditional tails')
 ck(abs(np.mean(d*d)-pi**2*np.var(R))<1e-13 and abs(np.mean(d*(R-m)))<1e-13,'lossless second-moment covariance and nonzero variance exact')
 for t in (1e-3,.017,.24,.8):
  z=np.mean(np.exp(1j*t*d-pi*t*R));ck(abs(z-math.exp(-pi*t*m))<2e-15,'bounded analytic mean for correlated intensity and real center')
  phi=np.mean(np.exp(1j*t*d))*math.exp(-pi*t*(f0-m));ck(abs((phi-1)/t+pi*(f0-m))<21*t,'uncentered complex characteristic slope recovers precisely pi times missing intensity')
# Lossless integrable density but divergent ordinary positive drift. Substitution
# z=1/log(1/u) computes the singular integral without excluding near-zero mass.
delta=.095; T=1/math.log(1/delta); c=.31
for l in (4,5,7,9,12,16,21,28,36):
 x=math.exp(-l);H=pi*c*quad(lambda z: 1/math.tan(pi*(math.exp(-1/z)+x)),0,T,points=[1/l],epsabs=5e-12,epsrel=5e-12)[0];ck(H*x*l>.44*c,'explicit nonintegrable saturated Hilbert transform lower at exponentially separated scales')
# Justification for the off-zero Fourier lemma: the exact Levy kernel in the
# double smoothed integral is positive, and finite truncation mean for Cauchy
# with location b converges to b although neither one-sided mean exists.
for b in (-2.4,-.17,0,.7,1.9):
 for scale in (.23,.93,2.7):
  for x in (10,30,101,407):
   pos=math.atan2(scale,x-b)/pi;neg=math.atan2(scale,x+b)/pi;tr=b*(1-pos-neg)+scale/(2*pi)*math.log(((x-b)**2+scale**2)/((x+b)**2+scale**2));ck(abs(tr-b)<8*scale*(abs(b)+1)/x,'known singular Cauchy principal mean agrees with imaginary linear term');ck(abs(x*pos-scale/pi)+abs(x*neg-scale/pi)<(3+4*abs(b))*scale/x,'independently resolved asymmetric positive/negative tails')
for u in np.linspace(1,10,501):ck(1-np.sin(u)/u>=1-math.sin(1)-1e-14,'off-zero probability tightness via positive sinc minorant')
print(json.dumps({'scope':'Finite interface controls of analytic mean, singular tagging, and actual two-sided events, not native BGS.','counts':dict(C),'metrics':S},sort_keys=True,indent=2))
