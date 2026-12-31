#!/usr/bin/env python3
"""Independent numerical audit of 222a6232 local complex column and far horizontal action.
Finite positive angular measures include repeated remote clusters. Not a proof of universality.
"""
import numpy as np, math, json
rng=np.random.default_rng(20261230); cases=cnt=0; minratio=1e9; maxrem=0; maxslope=0
wrap=lambda x:(x+np.pi)%(2*np.pi)-np.pi
for i in range(75):
 t=[.0005,.001,.005,.02,.1,.4,1][i%7]; Ngrid=2**16
 # exact finite uniform grid plus small mass in one or several remote, repeated teeth
 cl=rng.uniform(-np.pi,np.pi,[1,2,4,8][i%4]); cweight=rng.dirichlet(np.ones(len(cl)))*min(.02,.0003+0.001*(i%9)); uweight=1-cweight.sum()
 def F(z):
  z=np.asarray(z); a=np.exp(1j*Ngrid*z); b=np.exp(1j*(z[...,None]-cl));return uweight*(1+a)/(1-a)+np.sum(cweight*(1+b)/(1-b),axis=-1)
 def qp(x,y):
  x=np.asarray(x); return y/2+uweight/Ngrid*np.log(abs(1-np.exp(-Ngrid*y+1j*Ngrid*x)))+np.sum(cweight*np.log(abs(1-np.exp(-y+1j*(x[...,None]-cl)))),axis=-1)
 for alpha in rng.uniform(-np.pi,np.pi,19):
  # stronger checked local strip on radius modest 6t; remote clusters may make other origins bad.
  xx=alpha+np.linspace(-6*t,6*t,33); yy=t*np.geomspace(.125,20,12)
  if np.max(abs(F(xx[:,None]+1j*yy[None,:])-1))>.04:continue
  z=alpha+1j*t/2
  for _ in range(60):z=alpha+1j*t/2*F(z)
  resid=abs(z-alpha-1j*t*F(z)/2); assert resid<1e-11
  c=z.real;b=z.imag
  if not .375*t<b<.625*t:raise AssertionError((t,z))
  slope=-(c-alpha)/t
  s=np.r_[np.linspace(-min(6*t,np.pi),min(6*t,np.pi),51), t*np.geomspace(1,10*np.pi/t,180),-t*np.geomspace(1,10*np.pi/t,180)]
  s=s[np.abs(s)>1e-6*t]
  exact=qp(c+s,b)-qp(c,b)-s*slope
  action=s*s/(2*t)+exact
  ratio=action/(s*s/(4*t)); minratio=min(minratio,float(np.min(ratio))); maxslope=max(maxslope,abs(slope))
  assert np.min(ratio)>.98,(i,t,alpha,float(np.min(ratio)))
  rem=abs(exact)/(abs(s)*(1+np.log1p(abs(s)/t)));maxrem=max(maxrem,float(np.max(rem)))
  cases+=1;cnt+=len(s)
print(json.dumps(dict(source='222a623201e420ed34ff147ab189c056ea4265507758b3451dbc500dd4a5bd66',finite_source_cases=75,good_origin_saddles=cases,unwrapped_action_checks=cnt,min_action_to_required_gaussian_ratio=minratio,max_relative_potential_remainder=maxrem,max_stationary_slope=maxslope,result='PASS'),indent=2))
