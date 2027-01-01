#!/usr/bin/env python3
import json, math
import numpy as np
if not __debug__: raise SystemExit('FAIL: optimized Python disables assertions')
rng=np.random.default_rng(20270101+81)
mx_coeff=mx_fact=mx_open=mx_bound=0.; cases=coeffs=0
for N in (3,7,13,31):
 for trial in range(8):
  old=np.exp(1j*rng.uniform(-np.pi,np.pi,N));w=rng.exponential(size=N);w/=w.sum();v=np.sqrt(w);U=np.diag(old)
  basis=np.linalg.qr(np.column_stack([v,np.eye(N)[:,:N-1]]))[0][:,1:];C=basis.conj().T@U@basis;cv=np.linalg.eigvals(C)
  theta=rng.uniform(-np.pi,np.pi);a=rng.uniform(.4,1.3);b=a+rng.uniform(.3,1.5);z=np.exp(-b/N+1j*theta);u=np.exp(-a/N+1j*theta)
  def H(q):return np.sum(w*(1+q*np.conj(old))/(1-q*np.conj(old)))
  A=(H(u)-1)/(H(u)+1);B=(H(z)-1)/(H(z)+1)
  Qo=np.exp(-(b-a))*abs(np.prod((1-u*np.conj(cv))/(1-z*np.conj(cv))))**2
  Qold=np.exp(-(b-a))*abs(np.prod((1-u*np.conj(old))/(1-z*np.conj(old))))**2
  mx_fact=max(mx_fact,abs(Qo-Qold*abs((1-B)/(1-A))**2));assert Qo<=1+2e-10
  d=(b-a)/(b+a);delta=(A-B)/(1-np.conj(B)*A);assert abs(delta)<=d+1e-12
  Cn=d/(1-d)**2
  M=8192;phi=2*np.pi*np.arange(M)/M;f=np.abs(1-np.exp(-1j*phi)*A)**2/np.abs(1-np.exp(-1j*phi)*B)**2
  # numpy ifft uses positive exponential: coefficient of e^-ikφ.
  actual=np.fft.ifft(f)
  f0=1+abs(A-B)**2/(1-abs(B)**2);mx_coeff=max(mx_coeff,abs(actual[0]-f0));assert abs(actual[0]-f0)<1e-10
  for k in (1,2,3,7,19):
   pred=B**(k-1)*(B-A)*(1-np.conj(A)*B)/(1-abs(B)**2)
   mx_coeff=max(mx_coeff,abs(pred-actual[k]));assert abs(pred-actual[k])<1e-10
   proof=Cn*(1-abs(B)**2)*abs(B)**(k-1)
   mx_bound=max(mx_bound,abs(pred)/(proof or 1.));assert abs(pred)<=proof+1e-10;coeffs+=1
  # Direct actual finite reflection at phases.
  for ph in (.1,.9,math.pi,4.7):
   V=(np.eye(N)+(np.exp(1j*ph)-1)*np.outer(v,v))@U
   Pnewu=np.linalg.det(np.eye(N)-u*V.conj().T);Pnewz=np.linalg.det(np.eye(N)-z*V.conj().T)
   direct=np.exp(-(b-a))*abs(Pnewu/Pnewz)**2;pred=Qo*abs((1-np.exp(-1j*ph)*A)/(1-np.exp(-1j*ph)*B))**2
   mx_open=max(mx_open,abs(direct-pred));assert abs(direct-pred)<1e-9
  cases+=1
# Reproducible rigid-clock adverse fixed phase modes (statistical, not asymptotic proof).
adverse=[]
for N in (11,41,101):
 a=.6;b=1.8;ns=24000;vals=[];old=np.exp(2j*np.pi*np.arange(N)/N)
 for st in range(0,ns,1000):
  m=min(1000,ns-st);theta=rng.uniform(-np.pi,np.pi,m);w=rng.exponential(size=(m,N));w/=w.sum(axis=1,keepdims=True)
  z=np.exp(-b/N+1j*theta);u=np.exp(-a/N+1j*theta)
  H=lambda q:np.sum(w*(1+q[:,None]*np.conj(old))/(1-q[:,None]*np.conj(old)),axis=1)
  A=(H(u)-1)/(H(u)+1);B=(H(z)-1)/(H(z)+1)
  Qold=np.exp(-(b-a))*abs((1-u**N)/(1-z**N))**2
  Qo=Qold*abs((1-B)/(1-A))**2
  f1=(B-A)*(1-np.conj(A)*B)/(1-abs(B)**2)
  vals.append(np.column_stack([Qo*(B**(k-1))*f1 for k in (1,2,3)]))
 V=np.concatenate(vals);mu=V.mean(axis=0);se=V.real.std(axis=0)/math.sqrt(ns)
 adverse.append({'N':N,'samples':ns,'phase_coeff_re':[float(x.real) for x in mu],'phase_coeff_im':[float(x.imag) for x in mu],'real_SE':[float(x) for x in se]})
assert mx_fact<1e-9
print(json.dumps({'actual_compression_cases':cases,'phase_coefficients':coeffs,'maximum_coefficient_error':mx_coeff,'maximum_open_factor_error':mx_fact,'maximum_direct_phase_error':mx_open,'max_schwarz_pick_bound_ratio':mx_bound,'clock_adverse_statistical_not_proof':adverse,'result':'PASS'},sort_keys=True,indent=2))
