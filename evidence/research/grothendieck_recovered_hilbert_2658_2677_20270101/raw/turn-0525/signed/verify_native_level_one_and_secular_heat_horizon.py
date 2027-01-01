#!/usr/bin/env python3
"""Real level-one Fourier derivative, microscopic physical matrices, cut/join versus hook heat,
rational cap/clock challenges, and distinct limiting thermodynamic horizons. Never substitutes for proof."""
if not __debug__: raise RuntimeError("Run without -O or -OO")
import math, json, itertools, collections
from fractions import Fraction
from functools import lru_cache
import numpy as np
from scipy.linalg import expm
import mpmath as mp
mp.mp.dps=145
def req(b,s):
 if not b: raise ArithmeticError(s)
tau=mp.mpf('1e-80');lam=3+2*mp.sqrt(2);d=mp.pi/mp.sqrt(2)
f=lambda q:mp.sin(q)-q*mp.cos(q)
# Independent high-precision evaluation of TRACE-827 input, NOT an independent proof of its contour/spectral estimate.
s=sum(mp.mpf(c)*f(k*d) for c,k in [('0.1',1),('-.05',36),('.9',49),('-.05',64)])
vert={0:1,1:.5,-1:.5,7:-.5,-7:-.5,6:-.25,-6:-.25,8:-.25,-8:-.25}
s-=mp.mpf('.006')*sum(mp.mpf(b)*f((k*k-mp.mpf('.5'))*d) for k,b in vert.items())
req(mp.mpf('39.83472672416914698852')<s<mp.mpf('39.83472672416914698865'),'genuine GC derivative')
Tlow=2*mp.log1p(38*tau);req(Tlow>75*tau and Tlow<76*tau,'actual tiny but positive times')
@lru_cache(None)
def parts(k,max0=None):
 if k==0:return [()]
 return [(p,)+rest for p in range(min(max0 or k,k),0,-1) for rest in parts(k-p,p)]
def perm(rho):
 labels=[];v=0
 for a in rho:
  labels+=list(range(v+1,v+a))+[v];v+=a
 return labels
def cyc(p):
 a=set(range(len(p)));s=[]
 while a:
  i=next(iter(a));n=0
  while i in a:a.remove(i);i=p[i];n+=1
  s.append(n)
 return tuple(sorted(s,reverse=True))
@lru_cache(None)
def cutjoin(k):
 rr=parts(k);out=np.zeros((len(rr),len(rr)),int);rd={r:i for i,r in enumerate(rr)}
 for i,r in enumerate(rr):
  a=perm(r)
  for j,l in itertools.combinations(range(k),2):
   b=a[:];b[j],b[l]=b[l],b[j];out[i,rd[cyc(b)]]+=1
 req(np.all(np.sum(out,axis=1)==k*(k-1)//2),'unoriented transposition count')
 return out
def he(p):
 h=[1];e=[1]
 for k in range(1,len(p)+1):
  h.append(sum(h[k-j]*p[j-1] for j in range(1,k+1))/k)
  e.append(sum(e[k-j]*(-1)**(j-1)*p[j-1] for j in range(1,k+1))/k)
 return h,e
def hooks(p):
 k=len(p);h,e=he(p)
 return [sum((-1)**i*h[k-l+i]*e[l-i] for i in range(l+1)) for l in range(k)]
def traces(U,k):
 V=mp.eye(U.rows);p=[]
 for j in range(k):
  V=V*U;p.append(sum(V[i,i] for i in range(U.rows)))
 return p
def nat(n):
 r=lambda u:(1-mp.cos(14*mp.pi*u))*(1+mp.cos(2*mp.pi*u));A=mp.matrix(n);M=mp.matrix(n);inv=pow(8,-1,n)
 for k in range(n):
  q=mp.mpf(k)/n
  A[k,k]=mp.cos(14*mp.pi*q)+r(q)/10+r(q)*mp.sin(2*mp.pi*q)/100-mp.mpf('.1')
  j=(k+1)%n;A[k,j]=r(mp.mpf((k+(n+1)//2)%n)/n)*(-3-4j)/1000;A[j,k]=mp.conj(A[k,j])
  for l in range(n):M[k,l]=mp.exp((2j*mp.pi/n)*((-inv*(3*k*k-2*k*l+3*l*l))%n))/mp.sqrt(n)
 return mp.expm(mp.j*n*tau*A)*M,M
nmc=ntrue=ntime=nrow=0;worst=0;far=[]
for n in (5,9):
 U,M=nat(n);pp=traces(U,min(n,7));bare=traces(M,len(pp))
 req(max(abs(a-b) for a,b in zip(pp,bare))>tau/100 and mp.norm(U.H*U-mp.eye(n))<mp.mpf('1e-140'),'literal native, not bare')
 for k in range(1,len(pp)+1):
  p=pp[:k];rr=parts(k);v=mp.matrix([mp.fprod(p[j-1] for j in r) for r in rr]);C=cutjoin(k)
  G=mp.matrix([[-mp.mpf(k)/2*(i==j)-mp.mpf(int(C[i,j]))/n for j in range(len(rr))] for i in range(len(rr))]);hh=hooks(p)
  req(abs(sum((-1)**l*h for l,h in enumerate(hh))-p[-1])<mp.mpf('1e-137'),'Frobenius sum')
  # Exponential at threshold-scale t computed by two actual Taylor terms (remainder <1e-215).
  for t in (tau,Tlow*mp.mpf('.9'),Tlow):
   VV=v+t*(G*v)+t*t*(G*G*v)/2
   ans=mp.exp(-k*t/2)*sum((-1)**l*mp.exp(-t*k*(k-1-2*l)/(2*n))*h for l,h in enumerate(hh))
   req(abs(VV[0]-ans)<mp.mpf('1e-130'),'full tiny-time native operator vs cut-and-join')
   ntrue+=1
  # Non-infinitesimal time direct all-conjugacy-class exponential with actual native initial vector.
  for t in (.013,.37,1.3,3.8):
   g=np.array(G.tolist(),float);vc=np.array([complex(x) for x in v]);got=(expm(t*g)@vc)[0]
   vv=math.exp(-t*k/2)*sum((-1)**l*math.exp(-t*k*(k-1-2*l)/(2*n))*complex(h) for l,h in enumerate(hh))
   er=abs(got-vv);worst=max(worst,er);req(er<1e-11,'cut-and-join vs actual finite hook evolution');nmc+=1
  nrow+=len(rr)
# Quantile-free literal ridge and vanishing-energy endpoint: verified on true integer N clock multiples.
ncomb=npoly=nHardy=0
for a in (Fraction(3,2),Fraction(9,5),Fraction(2),Fraction(11,5)):
 for k in (21,31,45,71,91):
  ak=a**k; n=(ak//k)//k*k
  if n%2==0:n-=k
  req(n>k and n%k==0 and n%2==1 and 0<=ak/k-n<2*k,'true integral repeated-clock endpoint')
  for j in range(1,7*k):
   p=n if j%k==0 else 0
   req(p<=a**j/j,'all tested frequencies satisfy quantitative cap (incl aliases)')
  for r in (1,2,3):
   q=ak**(-2*r);ener=n*n*q/(r*k)
   req(ener<=ak**(-2*(r-1))/k**3,'endpoint displaced energy')
  t=.6*2*math.log(float(a));g=np.arange(k);hs=np.exp(-t*k*(k-1-2*g)/(2*n))
  expected=math.exp(-k*t/2)*n*np.mean(hs);z=t*k/(2*n)
  ref=n*math.exp(-k*t/2)*float(mp.sinh(k*z)/(k*mp.sinh(z)))
  req(abs(expected-ref)<=2e-14*max(1.,abs(ref)),'genuine first nonzero trace survives time');ncomb+=1
  # Careful finite ring identity: integral radial real log squared using n/k log|1−r0^k e^ikθ|.
  r0=mp.mpf('.71') if k<50 else mp.mpf('.891')
  energy=mp.mpf(n)**2*mp.polylog(2,r0**(2*k))/(2*k*k)
  I=mp.quad(lambda u: (mp.mpf(n)/k*mp.log(abs(1-r0**k*mp.exp(1j*u))))**2,[0,mp.pi,2*mp.pi])/(2*mp.pi)
  req(abs(energy-I)<mp.mpf('1e-100')*max(1,energy),'real secular logarithm Hardy identity')
  nHardy+=1
# Dominant-record coefficient majorization (finite algebra) with nontrivial complex phases.
gen=np.random.default_rng(41341)
for K in (4,7,13,22):
 for c in (1.,1.4,2.,4.1):
  for a in (1.01,1.4,2.1):
   p=np.array([(gen.uniform(-1,1)+1j*gen.uniform(-1,1))*c*a**j/math.sqrt(2) for j in range(1,K+1)])
   h,e=he(p);major=1.
   for j in range(1,K+1):
    major*=a*(c+j-1)/j
    req(max(abs(h[j]),abs(e[j]))<=major*(1+1e-12),'ordinary/elementary hook majorant')
    hh=hooks(p[:j]);B=sum(abs(h[j-l+q]*e[l-q]) for l in range(j) for q in range(l+1))
    req(sum(abs(z) for z in hh)<=B+1e-8,'finite hook products');npoly+=1
# Actual critical Gaussian hidden-angle event: invariant likelihood on a discrete rotation subgroup.
ninvar=ncritical=0
for R in (1.11,1.5,1.97):
 for L in (3,9,19):
  for n in (L+5,L+21):
   k=np.arange(L,n+1);W=gen.normal(size=len(k))+1j*gen.normal(size=len(k));W/=math.sqrt(2);S=512;jj=np.arange(S)
   E=np.exp(2j*np.pi*k[:,None]*jj/S);eval0=lambda z:np.mean(np.exp(2*np.real(np.sum(z[:,None]*E/np.sqrt(k[:,None]),axis=0))-np.sum(1/k)))
   val=eval0(W);vv=eval0(W*np.exp(2j*np.pi*87*k/S));req(abs(val-vv)<1e-11*max(1,val),'single circle not independent phases');ninvar+=1
   q=R**(-2*k);u=mp.fsum(-mp.mpf(v)-mp.log1p(-mp.mpf(v)) for v in q);req(0<u<=np.sum(q*q/(2*(1-q)))*(1+1e-9),'covariance KL tail')
   err=np.sum((.54/R)**(2*k)/k/(1-q));req(err<=(.54/R)**(2*L)/(L*(1-(.54/R)**2)*(1-q[0]))*(1+1e-11),'absolute native level-one tail after heat');ncritical+=2
print(json.dumps(dict(status='PASS; finite controls, not finite numerical evidence for an asymptotic threshold',level_one_derivative=mp.nstr(s,27),native_Tlower_div_tau=mp.nstr(Tlow/tau,27),exactly_tiny_thermal_native_crosschecks=ntrue,true_native_hook_cutjoins=nmc,cutjoin_conjugacy_classes=nrow,largest_finite_mean_error=worst,distinct_true_repeated_clocks=ncomb,Hardy_quadratures=nHardy,hook_polynomial_majorants=npoly,common_rotation_controls=ninvar,critical_tail_bounds=ncritical),indent=2))
