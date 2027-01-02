import json, math
from fractions import Fraction as F
import numpy as np

def require(c):
 if not c:raise RuntimeError('check failed')

# Exact rational geometry of disk endpoints and clock deficit.
exact=0
for R in (F(1,10),F(1,3),F(3,5),F(9,10)):
 for S in (F(1,7),F(1,2),F(3,4),F(19,20)):
  center=R*S*(2-R*R-S*S)/(1-R*R*S*S)
  rad=(1-R*R)*(1-S*S)/(1-R*R*S*S)
  require(center+rad==1-(R-S)**2/(1-R*S))
  require(center+rad==R*S+(1-R*R)*(1-S*S)/(1-R*S))
  require(center-rad==R*S-(1-R*R)*(1-S*S)/(1+R*S))
  for x in (F(-1),F(-1,4),F(1,4),F(1)):
   c=R*S
   require((1-x)/(1-c*x)>=(1-c)*(1-x)/(1+c)**2)
   exact+=4

# General inner disk and exact boundary extremizers on fine quadrature.
rng=np.random.default_rng(4137)
theta=2*np.pi*np.arange(32768)/32768; z=np.exp(1j*theta)
def phi(R,u):return (R+u)/(1+R*u)
def inner():
 a=rng.uniform(0,.8,4)*np.exp(1j*rng.uniform(0,2*np.pi,4)); u=z.copy()
 for x in a:u=u*(x-z)/(1-x.conjugate()*z)
 return np.exp(1j*rng.uniform(0,2*np.pi))*u
maxerr=0.; cases=0
for R,S in ((.1,.2),(.5,.8),(.95,.9),(.2,.97)):
 center=R*S*(2-R*R-S*S)/(1-R*R*S*S);rad=(1-R*R)*(1-S*S)/(1-R*R*S*S)
 for j in range(25):
  u=inner();v=inner();f=phi(R,u);g=phi(S,v)
  Z=np.mean(f*g.conjugate());require(abs(Z-center)<=rad+1e-10);cases+=1
 for angle in (0,np.pi/3,np.pi,5*np.pi/3):
  u=inner();f=phi(R,u);g=phi(S,np.exp(1j*angle)*u)
  Z=np.mean(f*g.conjugate());maxerr=max(maxerr,abs(abs(Z-center)-rad))
  require(abs(abs(Z-center)-rad)<1e-8);cases+=1

# Retain extreme near-boundary S with degree-one coordinate and sufficient resolution.
R,S=.2,.999;center=R*S*(2-R*R-S*S)/(1-R*R*S*S);rad=(1-R*R)*(1-S*S)/(1-R*R*S*S)
zext=np.exp(2j*np.pi*np.arange(262144)/262144)
for angle in (0,np.pi/3,np.pi,5*np.pi/3):
 f=phi(R,zext);g=phi(S,np.exp(1j*angle)*zext);Z=np.mean(f*g.conjugate())
 maxerr=max(maxerr,abs(abs(Z-center)-rad));require(abs(abs(Z-center)-rad)<1e-8);cases+=1

# Independent CUE via Heine/Toeplitz determinant of scalar phase ratio.
cue_cases=0;cue_err=0.
for n in (1,2,3,5,8,12):
 for A,B,delta in ((.1,.2,0),(.3,1.2,.7),(1.,2.,-2.),(.025,.083,.15)):
  r=np.exp(-A/n);s=np.exp(-B/n);w=np.exp(1j*delta/n)
  xr=z*w;xs=z
  f=(1-r*xr.conjugate())/(1-r*xr)*(1-s*xs)/(1-s*xs.conjugate())
  hat=np.fft.fft(f)/len(f)
  mat=np.array([[hat[(j-k)%len(f)] for k in range(n)] for j in range(n)])
  target=((r*s)**n + (1-r*r)*(1-s*s)*w*(np.exp(1j*delta)-(r*s)**n)/((1-r*s*w)*(w-r*s)))*np.exp(-1j*delta)
  err=abs(np.linalg.det(mat)-target);cue_err=max(cue_err,err)
  require(err<5e-9);cue_cases+=1

# Exact bare curvature finite sum against direct periodic levels.
curv=[]
for n in range(1,8):
 N=41**n;A=.01
 bare=2/N**2/np.expm1(2*A/N)
 bare+=2*(1-41**-2)*sum(41.**(-2*j)/np.expm1(2*A*(5/41)*41.**(-j)) for j in range(n))
 cue=(1-np.exp(-2*A))/(2*A*A)
 require(bare>cue+600)
 curv.append([n,bare,cue])
print(json.dumps({'exact_disk_checks':exact,'inner_disk_cases':cases,'inner_extremizer_error':maxerr,'CUE_Toeplitz_cases':cue_cases,'CUE_max_error':cue_err,'bare_curvature_cases':curv,'scope':'finite algebra and independent exact-moment numerical quadrature; no asymptotic native inference'},sort_keys=True))
