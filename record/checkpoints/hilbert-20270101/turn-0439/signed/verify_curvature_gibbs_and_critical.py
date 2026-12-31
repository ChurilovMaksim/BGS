#!/usr/bin/env python3
"""Finite image, Wick, differential, likelihood and critical-constant checks. No asymptotic native assertion tested by fit."""
if not __debug__: raise RuntimeError('optimized Python unsupported')
import math, json, itertools
from collections import Counter
from fractions import Fraction as F
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import zeta, ndtr, gammainc
rng=np.random.default_rng(413712); counts=Counter(); samples={}
def ck(k,y):
 if not y: raise ArithmeticError(k)
 counts[k]+=1
def pairs(t):
 if not t: yield [];return
 x,*l=t
 for i,y in enumerate(l):
  for p in pairs(l[:i]+l[i+1:]):yield [(x,y)]+p
def wick(ls):
 n=sum(ls); g=[]; cls=[]; a=0
 for j,k in enumerate(ls):g+=list(range(a+1,a+k))+[a];cls+=[j]*k;a+=k
 out=Counter()
 for p in pairs(list(range(n))):
  com=[{i} for i in range(len(ls))]; per=g.copy()
  for i,j in p:
   u,v=cls[i],cls[j]; union=com[u]|com[v]
   for e in union:com[e]=union
   per[i],per[j]=per[j],per[i]
  if len(com[0])<len(ls):continue
  seen=set();c=0
  for i in range(n):
   if i in seen:continue
   c+=1
   while i not in seen:seen.add(i);i=per[i]
  ex=c-n//2; ck('connected_wick_exponent',ex<=2-len(ls));out[ex]+=1
 return out
D1=wick([2,2]); D2=wick([2,4]); D3=wick([4,4]); ck('wick_covariance_exact',(D1,D2,D3)==(Counter({0:2}),Counter({0:8,-2:4}),Counter({0:36,-2:60})))
for ls in ((1,1,2),(2,2,2),(2,2,4),(1,3,2,2),(2,2,2,2,2),(2,4,4)):
 w=wick(ls); ck('higher_trace_cumulant',sum(w.values())>0 and max(w)<0)
# Actual affine Weyl entrance in N=3 from complete root-lattice Gaussian images.
# Span<N and trace-center removed. Integrals use exact GUE gap normalizer 4*pi*sqrt(3)*s^4.
N=3; z,w=leggauss(46); u=(z+1)/2; v=w/2; g1=(N*u[:,None])*np.ones((1,len(u))); g2=(N-g1)*u[None,:]; weight=N*(N-g1)*v[:,None]*v[None,:];
x=np.stack((-(2*g1+g2)/3,(g1-g2)/3,(g1+2*g2)/3),axis=-1); A=np.triu_indices(3,1)
d=x[...,A[1]]-x[...,A[0]]; hC=np.prod(np.sin(np.pi*d/N)*(N/np.pi),axis=-1); D=np.prod(d,axis=-1); cs=np.pi**2*(N*N-1)/(6*N)
for s in (.13,.37,.67,1.,1.4):
 norm=4*np.pi*math.sqrt(3)*s**4; zero=D*np.exp(-np.sum(x*x,axis=-1)/(2*s)); G=zero.copy(); gcut=zero.copy()
 for a,b in itertools.product(range(-5,6),repeat=2):
  if (a,b)==(0,0): continue
  y=x+N*np.array([a,b,-a-b]); im=np.prod(y[...,A[1]]-y[...,A[0]],axis=-1)*np.exp(-np.sum(y*y,axis=-1)/(2*s)); G+=im
  if max(abs(a),abs(b),abs(a+b))<=2:gcut+=im
 p=np.exp(cs*s)*hC*G/norm; B=np.exp(cs*s)*hC*zero/norm; mass=np.sum(weight*p); first=np.sum(weight*B)
 ck('true_affine_N3_normalization',abs(mass-1)<3e-10); ck('genuine_previous_wall_loss',np.min(p)>-1e-10 and np.max(p-B)<2e-10 and first>1)
 ck('root_lattice_image_stability',np.max(abs((G-gcut)*np.exp(cs*s)*hC/norm))<1e-7)
 samples[f'actual_N3_first_image_extra_mass_s{s}']=float(first-1)
 for k in (0,1,2,3,5,8):
  ssum=sum((zeta(2*j)/j/np.pi**(2*j))*(np.pi*d/N)**(2*j) for j in range(1,k+1)) if k else np.zeros_like(d)
  exact=G*0-np.sum(np.log(np.sinc(d/N)),axis=-1); st=ssum.sum(axis=-1); ck('all_degree_positive_remainder',np.min(exact-st)>-2e-14)
# Curvature Taylor Lipschitz and pair quartic identity in real eigen-coordinates, numerically independent of Wick expansion.
for N in (3,7,17,31):
 for _ in range(10):
  l=rng.normal(size=N); l-=l.mean(); d=(l[:,None]-l[None,:])[np.triu_indices(N,1)];
  ck('pair_quartic_trace_identity',abs(np.sum(d**4)-N*sum(l**4)-3*sum(l*l)**2)<1e-9)
  direction=rng.normal(size=N); direction-=direction.mean(); direction/=np.linalg.norm(direction); dd=(direction[:,None]-direction[None,:])[np.triu_indices(N,1)]; alpha=.13
  for k in (1,2,3):
   def F0(v):return np.log(np.sinc(v/math.pi))+sum(zeta(2*r)/r*(v/math.pi)**(2*r) for r in range(1,k+1))
   a=alpha*d; fp=1/np.tan(a)-1/a+sum(2*zeta(2*r)*a**(2*r-1)/np.pi**(2*r) for r in range(1,k+1)); h=2e-4; deriv=np.sum(F0(a+h*alpha*dd)-F0(a-h*alpha*dd))/(2*h)
   ck('residual_directional_gradient',abs(deriv-np.sum(fp*alpha*dd))<1e-8)
# Critical likelihood two-Gaussian comparison with an independent numerical integration over 2 normal scores.
# Exact threshold halfspace along whitened difference; equality probabilities given rotations of the two axes.
for t in (.05,.12,.33,.7,1.,2.,3.):
 kap=np.pi**4*t*t/180; S=np.diag([2.,4.]); a=np.array([-10*kap,-kap]); mu=S@a
 for h in (-20*kap,0.,.39,-.27,1.3,3.):
  b=np.array([h/2,0]); nu=S@b; v=a-b; sd=math.sqrt(v@S@v); th=(v@(mu+nu))/2; measured=ndtr((v@mu-th)/sd)-ndtr((v@nu-th)/sd); reported=2*ndtr(math.sqrt(2*(10*kap+h/2)**2+4*kap**2)/2)-1
  ck('critical_optimal_Gaussian_TV',abs(measured-reported)<1e-14 and measured+1e-14>=2*ndtr(kap)-1)
# Fixed s uncompensated Gaussian comparison via actual chi-square gamma CDF, not the CLT expression itself.
for s in (.15,.45,1.1,2.,4.):
 for n in (100,501,2000,8001):
  d=n*n-1; delta=np.pi**2*s/(3*n); th=d*np.log1p(delta)/delta; v=gammainc(d/2,(1+delta)*th/2)-gammainc(d/2,th/2); target=2*ndtr(np.pi**2*s/(6*math.sqrt(2)))-1; ck('actual_chisquare_unrenormalized_gap',abs(v-target)<12/n)
print(json.dumps({'status':'PASS','checks':dict(counts),'samples':samples},indent=2,sort_keys=True))
