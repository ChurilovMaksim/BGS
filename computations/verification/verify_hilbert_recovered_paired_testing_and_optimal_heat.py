#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json,math
from itertools import product,combinations
import numpy as np
from scipy.special import ndtr
from scipy.integrate import quad
from scipy.stats import norm
rng=np.random.default_rng(4135119)
# Exact two proper complex shifts reduced independently by rotation to real normal integrals;
# also check all expressions directly under the Gaussian full densities using Gauss-Hermite.
p=aff=hs=gap=classes=zero=0
for s in [.15,.34,.8,1.3,2.1]:
 for d in [0,.001,.1,.7,1.9,4.2]:
  # s is complex variance, d is separation. Re coordinate variance s/2.
  v=np.sqrt(s/2);aa=d*d/s
  t=quad(lambda u: norm.pdf(u,d,v)-norm.pdf(u,0,v),d/2,np.inf,epsabs=2e-13)[0]
  h=quad(lambda u: np.exp(.5*(norm.logpdf(u,d,v)+norm.logpdf(u,0,v))),-np.inf,np.inf,epsabs=2e-13)[0]
  assert abs(t-(2*ndtr(np.sqrt(aa/2))-1))<2e-13 and abs(h-np.exp(-aa/4))<2e-13;p+=1
# Exact circle heat entropy and derivative independently using both integration by parts and wrapped normal convolution.
def ht(t,x):return sum(np.exp(-.5*m*m*t)*np.exp(1j*m*x) for m in range(-19,20)).real
xx=2*np.pi*np.arange(2048)/2048
for t in [.9,1.3,1.9,2.8,4.2,6.1]:
 h=ht(t,xx);hp=sum(1j*m*np.exp(-m*m*t/2+1j*m*xx) for m in range(-19,20)).real
 e=lambda v:(ht(v,xx)*np.log(ht(v,xx))).mean()
 eps=2e-5;der=(e(t+eps)-e(t-eps))/(2*eps)
 assert abs(der+.5*(hp*hp/h).mean())<4e-9;hs+=1
 for d in [-np.pi,-1.2,0,.7,2.8]:
  hh=ht(t,xx+d);af=np.mean(np.sqrt(h*hh));H=np.mean(h*(np.log(h)-np.log(hh)));assert 0<af<=1+1e-14 and H>=-1e-14
  af2=quad(lambda z:float(np.sqrt(ht(t,z)*ht(t,z+d))),0,2*np.pi)[0]/(2*np.pi);assert abs(af2-af)<3e-13;aff+=1
# Genuine finite full class N3: Weyl alternants at a deterministic x, with independent analytic clock potential.
N=3;grid=29;ang=2*np.pi*np.arange(grid)/grid;ix=np.array(list(combinations(range(grid),N)))
y=ang[ix];base=np.arange(-1,2);D=np.linalg.det(np.exp(1j*y[:,:,None]*base));ref=abs(D)**2/grid**3
assert abs(ref.sum()-1)<4e-15
ks=np.array(list(combinations(range(-9,10),3)));c=(np.sum(ks**2,1)-2)/3
chars=np.array([np.linalg.det(np.exp(1j*y[:,:,None]*v))/D for v in ks])
def row(x,t):
 dem=np.linalg.det(np.exp(1j*x[:,None]*base));z=np.array([np.linalg.det(np.exp(1j*x[:,None]*v))/dem for v in ks])
 r=(np.conj(z)*np.exp(-.5*t*c))@chars;assert max(abs(r.imag))<2e-13 and min(r.real)>-1e-9;return r.real
clock=np.arange(3)*2*np.pi/3;K=47;j=np.arange(1,K+1);Ym=abs(np.exp(1j*y[:,:,None]*j).sum(1))**2;rows=[]
for t in [1.7,2.9,4.8,7.5]:
 q=np.exp(-t*j);pot=Ym@(q/(j*(1-q)));hc=ht(t,y.sum(1));logf=np.log(hc)-sum(np.log1p(-q))-pot;f0=row(clock,t)
 assert max(abs(f0-np.exp(logf)))<(7e-6 if t<2 else 4e-8)
 for x in [np.array([.173,.96,2.14]),np.array([-.91,.24,.67]),np.array([1.,2.,-3.]),np.array([.09,2.31,-2.4])]:
  f=row(x,t);assert abs(f@ref-1)<2e-14
  Pr=f*ref;first=(Pr*(np.log(f)-logf)).sum();by=(Pr*np.log(f)).sum()-(Pr*np.log(hc)).sum()+sum(np.log1p(-q))+(Pr*pot).sum()
  direct=(Pr*np.log(f/f0)).sum();assert abs(first-by)<5e-14 and abs(first-direct)<3e-6;classes+=1
  # Circle factor at actual determinant includes none of the projective leakage.
  for l in [1,2,3]:
   assert abs(Pr@np.exp(1j*l*y.sum(1))-np.exp(1j*l*x.sum()-.5*l*l*t))<2e-13
  rows.append(dict(t=t,matched=bool(abs(np.exp(1j*x.sum())-1)<1e-10),D_native_to_clock=float('%.8g'%first),actual_TV=float('%.8g'%(.5*(ref@abs(f-f0))))))
# Five invariants: finite Weyl character formula and Casimir, with arbitrary dimensions and nonconstant phases, and precise optimizing-source cancellation.
for N in [5,7,9,13,19,25]:
 s0=np.arange(N)[::-1]
 for _ in range(10):
  x=np.exp(2j*np.pi*(np.arange(N)+rng.uniform(-.24,.24,N))/N)
  x1=x.sum();x2=sum(x*x);A=abs(x1)**2-1;H={s:(x1*x1+s*x2)/2 for s in [-1,1]};den=np.linalg.det(x[:,None]**s0);tot=0;ws=[abs(A)]
  for s,r in product([-1,1],repeat=2):
   a=[2] if s==1 else [1,1];b=[2] if r==1 else [1,1];w=np.array(a+[0]*(N-len(a)-len(b))+[-v for v in b[::-1]])
   z=H[s]*np.conj(H[r])-abs(x1)**2+(s!=r);rat=np.linalg.det(x[:,None]**(s0+w))/den;assert abs(z-rat)<4e-12
   assert sum(w*w+(N-1-2*np.arange(N))*w)==4*N+2*(s+r)
   tot+=z;ws.append(abs(z));gap+=1
  assert abs(tot-(abs(x1)**4-4*abs(x1)**2+2))<5e-13 and max(ws)>=.125
 x=np.r_[np.exp(2j*np.pi*np.arange(N-2)/(N-2)),np.exp(1j*np.array([np.pi/3,-np.pi/3]))]
 hp=(x.sum()**2+sum(x*x))/2;hm=(x.sum()**2-sum(x*x))/2
 assert abs(hp)<2e-13 and abs(hm-1)<2e-13
 for s,r in product([-1,1],repeat=2):
  h={1:hp,-1:hm};z=h[s]*np.conj(h[r])-abs(x.sum())**2+(s!=r)
  assert abs(z+(s==1 and r==1))<3e-13;zero+=1
# Direct brute low balanced weights: centered dominant Cartan labels with at most 5 boxes per edge (no assumed diagonal pairing).
def parts(n,m=None):
 if n==0:yield ();return
 for a in range(min(n,m or n),0,-1):
  for b in parts(n-a,a):yield (a,)+b
stable=0
for N in [17,23,41,91,201]:
 for k in range(1,6):
  for a,b in product(parts(k),repeat=2):
   w=np.array([*a,*(0 for _ in range(N-len(a)-len(b))),*(-z for z in reversed(b))])
   cas=sum(w*w+(N-1-2*np.arange(N))*w)/N
   if k>=3:assert cas>=5
   stable+=1
print(json.dumps(dict(complex_Gaussian_binary_TV_and_affinity_quadratures=p,circle_affinities=aff,circle_Fisher_derivatives=hs,
genuine_full_N3_source_clock_KL_and_circle_crosschecks=classes,full_N3_cases=rows,balanced_literal_character_Weyl_pairs=gap,
optimal_clock_plus_two_source_zero_and_survivor_coefficients=zero,independent_stable_charge_zero_gap_checks=stable),sort_keys=True,indent=2))
