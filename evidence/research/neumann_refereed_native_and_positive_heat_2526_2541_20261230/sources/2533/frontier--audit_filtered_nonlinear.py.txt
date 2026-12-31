#!/usr/bin/env python3
"""Independent all-dimensional exact block/angle and cap tests."""
from collections import Counter
import json,numpy as np
from scipy.linalg import expm
r=np.random.default_rng(433018);counts=Counter();errors={}
def ok(b,k):
 if not b:raise ArithmeticError(k)
 counts[k]+=1
def err(x,k,t=2e-10):
 errors[k]=max(abs(float(x)),errors.get(k,0));ok(abs(x)<t,k)
def cen(H):return H-np.trace(H)*np.eye(len(H))/len(H)
for n in [7,11,23,41]:
 ell=4/n; phases=[-.12*ell,.12*ell,2*ell,2.1*ell,2.2*ell]+list(np.linspace(4*ell,2*np.pi-3*ell,n-5));ph=np.array(phases);wrap=lambda t:abs((t+np.pi)%(2*np.pi)-np.pi); dd=wrap(ph[:,None]-ph);m=np.maximum(0,1-dd/ell)
 # Fourier transform of actual triangle, no using analytic coefficients as initial values.
 for j in [0,1,2,7,23]:
  from scipy.integrate import quad
  p=quad(lambda u:np.cos(j*u)*(1-u/ell),0,ell)[0]/np.pi
  err(p-ell/(2*np.pi)*np.sinc(j*ell/(2*np.pi))**2,'true_filter_Fourier')
 for rep in range(24):
  C=r.normal(size=(n,n))+1j*r.normal(size=(n,n));H=(C+C.conj().T)/2;HH=m*H;V=expm(1j*.08*HH)@np.diag(np.exp(1j*ph))
  for I in [np.array([0,1]),np.array([2,3,4])]:
   J=np.array([i for i in range(n) if i not in I]);err(np.max(abs(V[np.ix_(I,J)])),'actual_global_invariant_blocks');X=cen(HH[np.ix_(I,I)]);Y=cen(H[np.ix_(I,I)]);ok(np.linalg.norm(X)>=.5*np.linalg.norm(Y)-1e-12,'pathwise_traceless_cov_floor')
   B0=np.diag(ph[I]-np.mean(ph[I]));ang=np.angle(np.linalg.eigvals(expm(1j*.08*X)@expm(1j*B0)));err(ang.sum(),'true_angle_lifts_zero_sum');ok(np.linalg.norm(.08*X+B0)<=np.pi/2*np.linalg.norm(expm(1j*.08*X)-expm(-1j*B0))+1e-12,'noncommutative_inverse_angle_HS')
   ok(np.linalg.norm(.08*X+B0)<=np.pi/2*np.sqrt(len(I))*(max(ang)-min(ang))+1e-12,'true_all_cluster_inverse_bound')
  e=.45;L=np.zeros_like(H);L0=cen(HH[:2,:2]);L[:2,:2]=L0/(1+np.linalg.norm(L0));VV=expm(1j*e/n*L)@np.diag(np.exp(1j*ph));new=np.angle(np.linalg.eigvals(VV[:2,:2]));ok(np.min(wrap(new[:,None]-ph[2:]))>=(4-2*e)/n-1e-11,'bounded_perturbation_no_cross_components')
for _ in range(300):
 x,y=r.normal(),abs(r.normal());f=lambda x:x/(1+np.hypot(x,y));der=(f(x+1e-5)-f(x-1e-5))/2e-5
 err(der-(1+y*y/np.hypot(x,y))/(1+np.hypot(x,y))**2,'nonatom_radial_density_derivative',3e-8)
print(json.dumps({'counts':dict(counts),'errors':errors,'scope':'finite nonlinear block perturbations vs exact comparison controls, not original unfiltered spacings'},indent=2))
