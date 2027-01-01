#!/usr/bin/env python3
import json, math
import numpy as np
import scipy.special as sp
from scipy.integrate import quad
if not __debug__: raise SystemExit('FAIL: optimized Python disables assertions')
rng=np.random.default_rng(20270101+348)
mx_bessel=mx_H=mx_secular=mx_weights=mx_comparator=mx_bound=0.; cases=bessel=shift=0
for re in (.1,.3,1.,2.,6.):
 for im in (-4.,-.5,0.,1.4,6.):
  for s in (.05,.7,2.):
   w=complex(re,im);e=.3
   def k(u):
    if u==0:return s
    return s*sp.j1(2*math.sqrt(s*u))/math.sqrt(s*u)
   reint=quad(lambda u:(k(u)*np.exp(-u*(w+e))).real,0,np.inf,epsabs=1e-10,epsrel=1e-10,limit=800)[0]
   imint=quad(lambda u:(k(u)*np.exp(-u*(w+e))).imag,0,np.inf,epsabs=1e-10,epsrel=1e-10,limit=800)[0]
   err=abs(1-reint-1j*imint-np.exp(-s/(w+e)));mx_bessel=max(mx_bessel,err);bessel+=1;assert err<5e-8
for N in (3,5,11,21,41):
 for trial in range(10):
  old=np.exp(1j*rng.uniform(-np.pi,np.pi,N));w=rng.exponential(size=N);w/=w.sum();v=np.sqrt(w);U=np.diag(old);V=(np.eye(N)-2*np.outer(v,v))@U
  vals,vecs=np.linalg.eig(V); # almost surely simple normal unitary, normalize each eigenvector
  vecs/=np.linalg.norm(vecs,axis=0);out_w=np.abs(vecs.conj().T@v)**2
  mx_weights=max(mx_weights,abs(out_w.sum()-1))
  assert abs(out_w.sum()-1)<1e-10
  theta=rng.uniform(-np.pi,np.pi);a=.7;b=1.8;z=np.exp(-b/N+1j*theta);u=np.exp(-a/N+1j*theta)
  H=lambda q:np.sum(w*(1+q*np.conj(old))/(1-q*np.conj(old)))
  Hp=lambda q:np.sum(out_w*(1+q*np.conj(vals))/(1-q*np.conj(vals)))
  for q in (u,z):
   err=abs(Hp(q)-1/H(q))/(1+abs(Hp(q)));mx_H=max(mx_H,err);assert err<2e-10
   Pold=np.prod(1-q*np.conj(old));Pnew=np.prod(1-q*np.conj(vals));err=abs(Pnew/Pold-H(q))/(1+abs(H(q)));mx_secular=max(mx_secular,err);assert err<2e-10
  Qold=np.exp(-(b-a))*abs(np.prod((1-u*np.conj(old))/(1-z*np.conj(old))))**2
  Qnew=np.exp(-(b-a))*abs(np.prod((1-u*np.conj(vals))/(1-z*np.conj(vals))))**2
  actual=Qold*abs(H(u)/H(z))**2;assert abs(actual-Qnew)<2e-10
  for eps,eta in ((.1,.3),(.001,.002),(.8,2.)):
   reg=Qold*abs(H(u)/(1+eta*H(u))/(H(z)+eps))**2
   assert 0<=reg<=Qnew+1e-10;mx_bound=max(mx_bound,reg/(Qnew or 1.))
  cases+=1
  for t in (0.,.1,1.3,4.):
   r=abs(z);A=1+r*r+t/N*(1-r*r);K=(A+math.sqrt(max(0,A*A-4*r*r)))/2
   q=np.prod(1+(t/N)*(1-r*r)/np.abs(1-z*np.conj(vals))**2)**-1
   fact=K**(-N)*abs(np.prod((1-z*np.conj(vals))/(1-z/K*np.conj(vals))))**2
   err=abs(q-fact);mx_comparator=max(mx_comparator,err);assert err<1e-11
   assert K>=1-1e-14;shift+=1
# Explicit reciprocal identity is also tested with exact coherent all-equal array.
for N in (3,9,41):
 U=np.eye(N,dtype=complex);v=np.ones(N)/math.sqrt(N);V=np.eye(N)-2*np.outer(v,v)
 z=np.exp(-1/N+.3j);H=(1+z)/(1-z);Hp=2*np.vdot(v,np.linalg.solve(np.eye(N)-z*V.conj().T,v))-1
 assert abs(Hp-1/H)<1e-12
print(json.dumps({'bessel_regularized_integrals':bessel,'max_bessel_abs_error':mx_bessel,'central_actual_matrix_cases':cases,'max_reciprocal_error':mx_H,'max_secular_error':mx_secular,'max_outgoing_weight_sum_error':mx_weights,'max_regularized_ratio_to_true':mx_bound,'one_probe_comparator_factor_cases':shift,'max_comparator_error':mx_comparator,'result':'PASS'},sort_keys=True,indent=2))
