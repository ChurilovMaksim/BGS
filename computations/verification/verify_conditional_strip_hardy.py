#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if not __debug__ or sys.flags.optimize:raise SystemExit('refuses optimized Python')
import math,cmath,json,itertools
from collections import Counter
import numpy as np
import mpmath as mp
from scipy.integrate import quad
C=Counter();S={};pi=math.pi
def ck(b,key):
 if not b: raise AssertionError(key)
 C[key]+=1
def maxv(k,x): S[k]=max(S.get(k,0.),float(x))
def dens(L,v,x,top):
 a=pi*x/L;b=pi*v/L;e=math.exp(-abs(a));return math.sin(b)*e/(L*(1+e*e+(2 if top else -2)*math.cos(b)*e))
def green(L,v,x,delta=0):return math.log((x*x+(L+v+delta)**2)/(x*x+(L-v+delta)**2))/(4*pi)
def truncint(f,L): return quad(f,-150*L,0,epsabs=1e-11,epsrel=2e-12,limit=220)[0]+quad(f,0,150*L,epsabs=1e-11,epsrel=2e-12,limit=220)[0]
N=10001;unit=(np.arange(N)+.397)/N;cb=np.tan(pi*(unit-.5))
for L,u,sfac in itertools.product((.47,1.3,3.8),(.09,.31,.5,.73,.92),(.12,.45,1.3,2.4)):
 v=u*L;s=sfac*L;th=pi*u;xi=np.exp(-pi*s/L+1j*th);eta=((1+xi)/(1-xi))**2;real=eta.real+eta.imag*cb;root=np.sqrt(real.astype(complex));zz=(root-1)/(root+1);x=s+(L/pi)*np.log(abs(zz));vertical=real<0
 target=2/pi*math.atan(math.sin(th)/math.sinh(pi*s/L));ck(abs(vertical.mean()-target)<1.02/N and np.max(np.abs(x[vertical]-s))<2e-13 and np.all(x[~vertical]<s),'one-sided threshold directly attained on sampled upper half-disk vertical exit')
 t=math.cos(th)+math.sin(th)*cb;re=L/pi*np.log(abs(t));hi=t<0;ck(abs((re>s).mean()-target/2)<2.1/N and abs((re< -s).mean()-target/2)<2.1/N,'full strip physical exit at either sign has exactly half the optimized probability');ck(abs(hi.mean()-u)<1.1/N,'Cauchy-to-log map assigns correct edge masses')
for L,u in itertools.product((.47,1.3,3.8),(.09,.31,.5,.73,.92)):
 v=u*L;ex=lambda x:dens(L,v,x,True)+dens(L,v,x,False)
 for ht in (-.43,-.15,.22,.59):
  t=ht*pi/L;mg=truncint(lambda x:math.exp(t*x)*ex(x),L);exact=math.cos(t*(v-L/2))/math.cos(t*L/2);ck(abs(mg-exact)<2e-10,'two-edge integrated positive exponential attains sharp cosine ratio')
 ck(abs(truncint(lambda x:x*x*ex(x),L)-v*(L-v))<4e-11,'full strip horizontal variance equals vertical exit variance, yields squared coupling cost')
# Lost height with Cauchy horizontal drift: direct real-space signed edge measures vs logistic convolution.
for L,parent,loss in ((1.3,.91,.26),(2.1,1.74,.81),(3.3,2.1,.19)):
 v=parent-loss;la=lambda x:green(L,parent,x)-green(L,v,x,loss);ca=lambda x:loss/(pi*(loss*loss+x*x));K=lambda x:pi/(4*L*L)*4*math.exp(-pi*abs(x)/L)/(1+math.exp(-pi*abs(x)/L))**2
 ck(abs(quad(lambda x:la(x),-np.inf,np.inf,epsabs=2e-12)[0]-loss)<2e-11,'positive Green-deficit total mass equals exactly the nonsaturated imaginary loss')
 for x in (-7.1*L,-2.17*L,-.63*L,-.03*L,.17*L,.91*L,2.73*L,8.13*L):
  low=truncint(lambda a:dens(L,v,a,False)*ca(x-a),L)-dens(L,parent,x,False);up=truncint(lambda a:dens(L,v,a,True)*ca(x-a),L)-dens(L,parent,x,True);log=truncint(lambda a:K(a)*la(x-a),L)
  ck(la(x)>0 and low>0 and abs(log-low)<2.3e-11,'full nonsaturated lower-edge density equals explicit logistic convolution, pointwise');
  if abs(x)>7*L:ck(up>0,'upper-edge signed correction has positive far tail despite lower total mass')
  if abs(x)<.04*L:ck(up<0,'upper-edge signed correction is negative near center')
# Correlated variable widths rather than applying a fixed-height Cauchy shortcut.
a=2*pi*(np.arange(960)+.431)/960
for L,v0,delta,r in ((3.,1.4,.31,.4),(1.6,.7,.13,.19),(2.6,1.5,0,.47)):
 X=r*np.cos(a)+.21*r*np.cos(2*a+.41);v=v0-delta+r*np.sin(a)+.21*r*np.sin(2*a+.41);ck(v.min()>0 and v.max()<L,'correlated bent middle disc stays in strip')
 for k in (.02,.23,.7,1.4,2.2):
  ev=np.exp(1j*k*X-k*delta);Qlo=np.mean(ev*np.sinh(k*(L-v)))/np.sinh(k*L);Qhi=np.mean(ev*np.sinh(k*v))/np.sinh(k*L);gr=np.exp(-k*L)*(np.sinh(k*v0)-np.mean(ev*np.sinh(k*v)))/k
  ck(abs(Qlo-np.sinh(k*(L-v0))/np.sinh(k*L)-k/np.sinh(k*L)*gr)<1.1e-13 and abs(Qhi-np.sinh(k*v0)/np.sinh(k*L)+k*(1+1/np.tanh(k*L))*gr)<1.1e-13,'joint two edge Fourier identities preserving the correlation between X and variable heights')
  if not delta:ck(abs(gr)<1e-13,'massless positive deficit collapses causing joint two-edge equality')
 for xx in np.linspace(-7*L,7*L,49):
  got=green(L,v0,xx)-np.mean(np.log(((xx-X)**2+(L+v+delta)**2)/((xx-X)**2+(L-v+delta)**2)))/(4*pi);ck(got>=-2e-14 and (delta or abs(got)<5e-14),'Green positivity on nonergodic variable-height data')
# Finite sharp Pichorides extremal interval. E|cot(theta/2)|^q=sec(pi q/2).
mp.mp.dps=100
for p in (mp.mpf('1.2'),mp.mpf('1.5'),mp.mpf(2),mp.mpf(3),mp.mpf(4),mp.mpf(6)):
 for power in (20,40,60):
  a0=(1-mp.power(10,-power))/p; common=mp.cos(mp.pi*a0*p/2)**(-1/p);I=mp.sin(mp.pi*a0/2)*common;J=mp.cos(mp.pi*a0/2)*common;ratio=mp.tan(mp.pi/(2*p));lo=I/(J+1);hi=I/(J-1);ck(lo<ratio<hi and (hi-lo)<mp.mpf('.01'), 'bounded radial conjugate extremizers approach the exact zero-mean Pichorides ratio from both roles')
  if p in (2,4,6):
   ip=int(p);rv=sum(mp.binomial(ip,j)*(-1)**(ip-j)*mp.cos(mp.pi*a0/2)**j/mp.cos(mp.pi*a0*j/2) for j in range(ip+1));rr=I/rv**(1/p);ck(lo<rr<hi and abs(rr-ratio)<mp.mpf('.001'),'exact even-p centered moment including subtraction of the real mean')
# Pointwise conjugate weak bound survives arbitrarily concentrated upper clipping.
for mass,t in itertools.product((.0001,.02,.21,1.2),(.003,.12,.8,4,31)):
 ck(2/pi*math.atan(mass/t)<=2*mass/(t+mass)+1e-14,'removed concentrated positive height controls real shift without L2-smallness')
print(json.dumps({'scope':'Finite interface controls of strip geometry, optimal barrier and edge kernels, not fixed-map verification.','counts':dict(C)},sort_keys=True,indent=2))
