#!/usr/bin/env python3
import numpy as np
import os,json
if not __debug__: raise RuntimeError('run without optimization')
# Independent root solve and derivative via angle differences, not the original integrated check.
def fields(n,angles,A,a,x,th):
 roots=np.exp(1j*angles); z=np.exp(-x/n+1j*th); r=np.exp(-(A+a*np.linspace(-1,1,65))/n)
 # Gauss-Legendre for continuous shape mixture, no log formula reused.
 t,w=np.polynomial.legendre.leggauss(40);r=np.exp(-(A+a*t)/n)
 q=z[...,None,None]*r[None,:,None]*roots[None,None,:]
 C=np.sum((1+q)/(1-q)*w[None,:,None],axis=(1,2))/(2*n)
 D=np.sum(2*q/(1-q)**2*w[None,:,None],axis=(1,2))/(2*n*n)
 return C,D

def solve(n,angles,A,a,k,b,th):
 lo=np.zeros_like(th)+b;hi=lo+k+np.sqrt(2*k*n)+3
 for _ in range(60):
  x=(lo+hi)/2; C,D=fields(n,angles,A,a,x,th); lower=x<b+k*C.real;lo=np.where(lower,x,lo);hi=np.where(lower,hi,x)
 x=(lo+hi)/2;C,D=fields(n,angles,A,a,x,th);return x,C,D
cases=0;worst=0.;false=0.;
for n in [3,5,9]:
 for angle in [np.zeros(n),np.arange(n)*2*np.pi/n,np.arange(n)**2/(n*n)*2*np.pi]:
  for a in [0.,.65]:
   th=np.linspace(.03,6.21,17);e=2e-6;A=1.6;k=.9;b=.4
   x,C,D=solve(n,angle,A,a,k,b,th);_,Cm,_=solve(n,angle,A,a,k,b,th-e);_,Cp,_=solve(n,angle,A,a,k,b,th+e)
   true=1+k*(Cp.imag-Cm.imag)/(2*e*n);den=1+k*D.real;pred=abs(1+k*D)**2/den;wrong=abs(1+k*D)**2
   err=np.max(abs(pred-true));adverse=np.max(abs(wrong-true));worst=max(worst,float(err));false=max(false,float(adverse));cases+=len(th)
   if float(err)>2e-6:raise RuntimeError(('independent pointwise derivative',n,a,err))
if false<1e-3:raise RuntimeError(('denominator-erasure adverse not detected',false))
print(json.dumps(dict(status='PASS',pointwise_nodes=cases,max_derivative_error=worst,max_wrong_denominator_error=false,scope='Independent shape quadrature, monotone radial bisection and numerical angular derivative. Finite control only.')))
