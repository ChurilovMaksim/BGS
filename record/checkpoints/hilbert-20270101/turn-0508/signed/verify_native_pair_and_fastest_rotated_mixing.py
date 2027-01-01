#!/usr/bin/env python3
if not __debug__: raise RuntimeError('No optimized mode')
import math,json,numpy as np
from scipy.integrate import quad
from scipy.special import ndtr
from itertools import product
R=np.random.default_rng(6258913); corex=0;slots=0;low=0;clocks=0;gaus=0;geom=0;cf=0;holder=0;circles=0
T2=2*math.pi
def req(t,s):
 if not t: raise ValueError(s)
def field(p,v):
 u=abs(p)**2;h=(p*p+v)/2;g=(p*p-v)/2;return np.array([u-1,h*np.conj(h)-u,h*np.conj(g)-u+1,g*np.conj(h)-u+1,g*np.conj(g)-u])
for n in (5,7,9,13,17,29):
 for b in range(13):
  theta=T2*(np.arange(n)+R.uniform(-.26,.26,size=n))/n;x=np.exp(1j*theta);p=x.sum();s=(x*x).sum();f=field(p,s);den=np.linalg.det(x[:,None]**np.arange(n-1,-1,-1)[None,:]);wps=[([1],[-1]),([2],[-2]),([2],[-1,-1]),([1,1],[-2]),([1,1],[-1,-1])]
  for i,(l,r) in enumerate(wps):
   sh=np.array(l+[0]*(n-len(l)-len(r))+r);wv=np.linalg.det(x[:,None]**(sh+np.arange(n-1,-1,-1))[None,:])/den;req(abs(wv-f[i])<2e-10,'five exact characters vs Weyl alternant');c=np.sum(sh*sh+(n+1-2*np.arange(1,n+1))*sh)/n;theo=[2,4+4/n,4,4,4-4/n][i];req(abs(c-theo)<1e-14,'five Casimirs');slots+=1
  req(np.max(abs(f))>=.125-1e-12 and abs(f[1:].sum()-(abs(p)**4-4*abs(p)**2+2))<5e-12,'non-vanishing universal balanced shock');low+=1
 for t in (1,3,n/2,2*n,5*n):
  y=np.r_[np.exp(1j*T2*np.arange(n-2)/(n-2)),np.exp(1j*math.pi*np.array([-1/3,1/3]))];p=y.sum();s=(y*y).sum();f=field(p,s);req(np.max(abs(f-[0,-1,0,0,0]))<5e-12,'optimally tuned exact clock 2-defect');clocks+=1
 # nonvanishing purely scalar across repeated/coalesced/input-changing examples
 for i in range(80):
  x=R.uniform(0,2.1)*np.exp(1j*R.uniform(0,T2));v=R.normal()+1j*R.normal();req(np.max(abs(field(x,v)))>.125,'arbitrary complex traces');low+=1
# Grade >=6 complement really has c>=5; sample all finite low-edge shapes via binary expanded gaps.
for n in (17,31,43,67,101):
 for _ in range(1000):
  l=R.integers(1,min(11,n//2),size=int(R.integers(1,11)));r=R.integers(1,min(11,n//2),size=int(R.integers(1,11)));d=int(l.sum()+r.sum());
  if int(l.sum()-r.sum())!=0:continue
  en=d-(l@l+r@r)/n
  if n>=43 and d>=6:req(en>=5,'balanced high gap');corex+=1
# independent exact normal calculation (complex mean shifts on one/many modes): integrate the two real normal densities under the threshold.
for A in (.0004,.07,.5,1.3,4.,13.):
 for ph in (0.,.17,.92,2.8):
  m=math.sqrt(A)*np.exp(1j*ph); mean=abs(m); g=lambda u,b:math.exp(-(u-b)**2)/math.sqrt(math.pi); tv=quad(lambda u:g(u,mean)-g(u,0),mean/2,mean+15)[0];aff=quad(lambda u:math.sqrt(g(u,mean)*g(u,0)),-15,mean+15)[0];req(abs(tv-(2*ndtr(math.sqrt(A/2))-1))<2e-12 and abs(aff-math.exp(-A/4))<5e-12,'Gaussian pair testing affinity');gaus+=1
for k in range(1,7):
 for t in (.38,.83,1.7,3.8):
  v=math.exp(-k*t); z0,z1=R.normal(size=2)+1j*R.normal(size=2);nodes,w=np.polynomial.hermite.hermgauss(9);W=(nodes[:,None]+1j*nodes[None,:]).ravel();ww=np.outer(w,w).ravel()/math.pi;Y=math.sqrt(v)*z0+math.sqrt(1-v)*W
  lratio=(abs(Y-math.sqrt(v)*z1)**2-abs(Y-math.sqrt(v)*z0)**2)/(1-v);A=v/(1-v)*abs(z0-z1)**2;req(abs(ww@lratio-A)<3e-13 and abs(ww@((lratio-A)**2)-2*A)<5e-12,'Cameron-Martin factor two');geom+=1
for tm in (1,1.7,3,7,21,111,1200):
 for n in (7,35,501,7123):
  p=max(2,tm+1);L=2+2/n;logratio=-(L*tm+math.log(8*p*p))*p/(p-1)+L*tm+2*math.log(1+tm);req(logratio>-10,'uniform polynomial Holder cost');holder+=1
# Identity for the exact circle entropy and between shifted circle factors using direct Fourier series differentiation.
for t in (1.,2.,3.,5.,8.):
 th=T2*np.arange(2048)/2048;d=R.uniform(-math.pi,math.pi);k=np.arange(1,18);h=lambda u:1+2*np.exp(-t*k*k/2)@np.cos(k[:,None]*u[None,:]);h0=h(th);h1=h(th-d);D=np.mean(h1*np.log(h1/h0));req(min(h0)>0 and D>=-1e-14,'real determinant KL');circles+=1
print(json.dumps(dict(status='PASS; finite conditions only',balanced_Weyl_character_and_Casimir=slots,five_witness_nonvanishing=low,exact_two_defect_clocks=clocks,balanced_large_Casimir=corex,Gaussian_pair_overlap_quadrature=gaus,Gaussian_shift_likelihood_and_KL=geom,uniform_Holder_polynomial_cost=holder,determinant_circle_KL=circles),sort_keys=True,indent=2))
