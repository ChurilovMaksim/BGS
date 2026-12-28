#!/usr/bin/env python3
"""Cross-check finite DPP Laplace and Gaussian bit integral from enumerated full spatial configurations;
continuous real-argument remote means and Sobolev constants checked independently by integration."""
from collections import Counter
import itertools,json
import numpy as np
from scipy.integrate import quad
from scipy.special import ndtr
C=Counter()
def ck(x,s):
 if not x:raise ArithmeticError(s)
 C[s]+=1
# Exact discrete projection ensemble as a check of the characteristic determinant, including the phase and normalization.
for n,k,modes in [(7,3,[0,1,2]),(9,3,[-2,0,1]),(10,4,[-2,-1,0,1])]:
 j=np.arange(n);Y=np.exp(2j*np.pi*np.outer(j,modes)/n)/np.sqrt(n); K=Y@Y.conj().T
 S=list(itertools.combinations(range(n),k));w=np.array([abs(np.linalg.det(Y[list(s)]))**2 for s in S])
 ck(abs(w.sum()-1)<2e-14,'DPP_all_spectral_projection_configurations')
 x=(j-(n-1)/2)*.69;R=2.;t=np.array([.137,-.492]);chi=np.clip(2-abs(x)/R,0,1)
 h=chi[:,None]/(np.pi*(t[None,:]-x[:,None]));v=np.array([h[list(s)].sum(axis=0) for s in S])
 for s0,s1 in itertools.product([-.97,.31,1.77],[-.81,.49,2.1]):
  z=h@np.array([s0,s1]);a=np.linalg.det(np.eye(n)+(np.exp(1j*z)-1)[:,None]*K);b=np.sum(w*np.exp(1j*(s0*v[:,0]+s1*v[:,1])))
  ck(abs(a-b)<2e-14,'unbiased_true_configuration_characteristic_vs_Fredholm')
 # Independent pointwise Bernoulli CDF vs the damped 2D Fourier rectangle from the finite DPP.
 truth=np.sum(w*np.prod(ndtr(R*(1-v))-ndtr(R*(-1-v)),axis=1))
 s=np.arange(-24.,24.00001,.03);delta=s[1]-s[0]; ker=2*np.sinc(s/np.pi)*np.exp(-.5*(s/R)**2)
 p1=(ker@np.exp(1j*np.outer(s,v[:,0])))*delta/(2*np.pi);p2=(ker@np.exp(1j*np.outer(s,v[:,1])))*delta/(2*np.pi)
 ck(abs(w@(p1*p2)-truth)<2e-13,'two_offset_Gaussian_Fourier_Fredholm_box_target')
for R in [3.,9.,40.,200.]:
 for t in [-.44*R,0.,.39*R]:
  av=quad(lambda u:min(1.,u/R-1)*2*t/(np.pi*(t*t-u*u)),R,2*R)[0]+quad(lambda u:2*t/(np.pi*(t*t-u*u)),2*R,np.inf)[0]
  def f(x):return (1-np.clip(2-abs(x)/R,0,1))/(np.pi*(t-x))
  def df(x):
   q=abs(x)/R; h=(1-np.clip(2-q,0,1));sg=np.sign(x)/R if 1<q<2 else 0
   return (sg/(t-x)+h/(t-x)**2)/np.pi
  cut=[(-np.inf,-2*R),(-2*R,-R),(R,2*R),(2*R,np.inf)]
  n2=sum(quad(lambda u:f(u)**2,a,b,epsabs=1e-14)[0] for a,b in cut);d2=sum(quad(lambda u:df(u)**2,a,b,epsabs=1e-15)[0] for a,b in cut)
  ck(abs(av)<=3*abs(t)/R+1e-12 and n2<=8/R and d2<=64/R**3,'independent_remote_symmetric_mean_and_two_Sobolev_norms')
  ck((n2*d2)**.5/(2*np.pi)+av**2 <= (96+9*t*t)/R**2,'far_variance_and_squared_drift_no_near_pole_moment')
for R in [2.,5.,8.]:
 for S in [R,2*R,4*R]:
  f=lambda s:2*abs(np.sinc(s/np.pi))*np.exp(-.5*(s/R)**2)
  tail=2*quad(f,S,13*R,points=[x*np.pi for x in range(1,100) if S<x*np.pi<13*R],limit=150)[0]
  ck(tail<=4*(R/S)**2*np.exp(-.5*(S/R)**2)+1e-12,'Fourier_tail_guard')
print(json.dumps(dict(checks=dict(C),scope='finite projection DPP and continuous kernel constants, no finite native Sine convergence'),sort_keys=True))
