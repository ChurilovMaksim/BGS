"""Finite/reduced external-to-proof diagnostics. Real circular block coefficients; conditional, not annealed."""
import math, json, itertools, collections
import numpy as np
import mpmath as mp
from scipy.special import expit
from scipy.integrate import quad
from scipy.special import roots_legendre
C=collections.Counter();E={};g=np.random.default_rng(864929)
def ck(k,t):
 if not t:raise RuntimeError(k)
 C[k]+=1
def err(k,x,t):
 x=float(abs(x));E[k]=max(E.get(k,0.),x);ck(k,x<t)
pi=math.pi;B=1/(9*pi);P=6*pi;d=2*pi;f=lambda x:x/(1+x*x)
mp.mp.dps=55
x10=mp.mpf('1e-8')
def im(s):
 if abs(s)<mp.mpf('1e-20'):return mp.mpf('0.5')-s/12+s**3/720
 return (1-s/mp.expm1(s))/s
# s=u^2, so the unfactored integrand at u=0 is 1.
a=mp.quad(lambda u:2*im(u*u),[0,mp.mpf('.1'),1,5,20,mp.inf])
K1=-mp.zeta(mp.mpf('.5'))/3
err('mellin_one_field_zeta_constant',mp.sqrt(1/(9*mp.pi))*a-K1,1e-40)
ck('one_field_constant_positive',0<K1<1)
for s in np.geomspace(.0001,35,80):
 h=quad(lambda v:-np.exp(-v)*np.logaddexp(-v,np.log(-np.expm1(-v))-s),0,100,epsabs=2e-13,epsrel=2e-13)[0]
 err('uniform_beta_mixture_integral',h-(1-s/np.expm1(s)),1e-11)
 # An annealed replacement is wrong even with one row.
 ck('strict_conditioned_log_jensen',h>-np.log((1+np.exp(-s))/2))
for rep in range(10):
 V=g.uniform(0,P);j=np.arange(-4,5);bb=2*abs(f(V+P*j)-f(V+P*j+d));q=g.uniform(.015,.985,len(j));lr=np.log(q)-np.log1p(-q)
 for bits in [(q,'upper'),(1-q,'lower')]:
  r,tag=bits
  xx=np.array([sum(b*e for b,e in zip(bb,A))for A in itertools.product((0,1),repeat=len(j))]);prob=np.array([np.prod([r[k] if e else 1-r[k] for k,e in enumerate(A)])for A in itertools.product((0,1),repeat=len(j))])
  for t in (0.,3.4,14.,53.):
   lf=np.log(np.dot(prob,np.exp(-t*xx)));rlog=-np.sum(-np.logaddexp(np.log1p(-r),np.log(r)-t*bb))
   err('full_small_posterior_laplace_enumeration',lf-rlog,6e-14)
   for B0 in (.08,.23,.54):
    pr=prob[xx<=B0].sum();ck('tilted_chernoff_true_bound',pr<=np.exp(lf+t*B0)+1e-13)
   cf=np.dot(prob,np.exp(1j*t*xx));corr=np.sum(r*(1-r)*np.sin(.5*t*bb)**2)
   ck('fourier_suppression_pointwise',abs(cf)<=math.exp(-2*corr)+5e-14)
jj=np.arange(-125000,125001);V=2.81;bb=2*abs(f(V+P*jj)-f(V+P*jj+d));Q=g.uniform(0,1,len(jj))
for r in (Q,1-Q):
 for T in (200,400,850,1600):
  t=T*T;z=t*bb
  h=-np.logaddexp(np.log1p(-r),np.log(r)-z);D=-np.log1p(-r)+np.log(r)
  K=h.sum()/T
  err('quenched_laplace_positive_and_negative_edges',K-float(K1),.115)
  mu=np.dot(bb,expit(D-z))*T
  err('tilted_drift_halves_kappa',mu-float(K1)/2,.038)
  lo=math.sqrt(B/(.94*pi));hi=math.sqrt(B/(.57*pi));band=(jj>=T*lo)&(jj<=T*hi)
  ck('true_coefficient_positive_frequency_band',np.min(np.sin(z[band]/2)**2)>.4)
  if T>=850:ck('nontrivial_posterior_mass_on_critical_band',np.mean(r[band]*(1-r[band]))>.11)
# Many-probe constant, averaged over the *physical gamma likelihood* then integrated by u=sqrt(s).
# k>=1, r calculated with no division by tiny likelihoods.
z,w=roots_legendre(120)
for k in (1,8,32,128):
 n=5000;D=(np.log(g.gamma(2,size=(n,k)))-np.log(g.gamma(1,size=(n,k)))).sum(axis=1)
 # symmetrising the true equiprobable swapped bit avoids odd sampling bias.
 R=math.sqrt(3*k+16*math.sqrt(k)+25);u=R*(z+1)/2
 m=.5*(expit(D[:,None]-u[None,:]**2)+expit(-D[:,None]-u[None,:]**2)).mean(axis=0)
 A=4*math.sqrt(B)*R/2*np.dot(w,m)
 if k==1:err('one_field_direct_posterior_integration',A-float(K1),.012)
 if k>=32:err('large_probe_conditional_edge_cost',A**2/(4*k*B)-1,.075)
print(json.dumps({'scope':'finite actual conditional-series diagnostics; no numerical proof of analytic asymptotics','total':sum(C.values()),'counts':dict(sorted(C.items())),'errors':E,'kappa_one':str(K1),'cost_one':str(K1**2/4)},sort_keys=True,indent=2))
