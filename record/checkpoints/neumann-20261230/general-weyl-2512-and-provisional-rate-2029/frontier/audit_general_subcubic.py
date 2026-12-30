#!/usr/bin/env python3
import json, math, itertools
import numpy as np
from collections import Counter
C=Counter(); rng=np.random.default_rng(41397)
def ck(b,key):
 if not b:raise ArithmeticError(key)
 C[key]+=1
# The cubic Weyl commutator error and why the little-o restriction cannot be removed by this bound.
critical=[]
for N in [1009,16001,400009,10000019,1000000007]:
 for exp in [0.28,.49,.59,2/3]:
  r=int(N**exp); q=np.pi*r/N; rem=abs(N*(q-np.sin(q))); ck(rem<=np.pi**3*r**3/(6*N**2)*(1+1e-8)+1e-13,'actual_sine_cubic_bound');
  if exp==2/3:critical.append(rem)
ck(min(critical)>4.8,'critical_nonvanishing_single_mode');
for n in [19,41,71]:
 for draw in range(24):
  k=rng.integers(-6*n,6*n,size=(300,2));a=rng.normal(size=300)+1j*rng.normal(size=300); sig=rng.choice([-1,1],size=300);m=(k[:,0]%n)*n+(k[:,1]%n);wt=(1+np.linalg.norm(k,axis=1)/n)**6; ids=sorted(set(m));
  for idx in ids:
   I=m==idx;ck(abs((a[I]*sig[I]).sum())**2<=np.sum(1/wt[I])*np.sum(wt[I]*abs(a[I])**2)+1e-9,'residue_alias_weighted_cauchy')
for n in [73,197,433]:
 for power in [.37,.5,.61]:
  r=n**power; cen=(np.arange(n)+n//2)%n-n//2;u,v=np.meshgrid(cen/r,cen/r,indexing='ij');bb=.59*np.exp(-np.pi*((u+.29)**2+1.6*(v-.37)**2))*(.8+.2*np.cos(1.7*u+.31*v));d=n*n; a=bb.sum()/d;s0=-np.log1p(-bb/(1+a));sc=s0-np.log1p(a);
  ck(abs(sc.sum()/r**2-(s0.sum()/r**2-d/r**2*np.log1p(a)))<1e-12,'true_centered_trace_shift');ck(abs(((-np.log1p(-bb)).sum()-s0.sum())/r**2)<=a*bb.sum()/r**2/(1-bb.max())+1e-12,'normalized_center_profile_approximation')
  for t in [.1,1,2.4]:
   m=int(t*d/r**2);ck(np.mean(np.exp(-2*m*sc))>=np.exp(-2*m*sc.mean())-2e-12,'centered_absorption_clock_jensen');
# exact anisotropic displaced Gaussian overlap for arbitrary rotations of both singular axes
for draw in range(240):
 xy=rng.uniform(0,6.3,2); rot=lambda t:np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]]); sig=np.exp(rng.uniform(0,7)); A=rot(xy[0])@np.diag([sig,1/sig])@rot(xy[1]);H=np.array([[2.6,.6],[.6,1.3]]);z=np.array([.63,-.52]);M=H+A.T@H@A;rhs=H@z+A.T@H@z;c=2*z@H@z-rhs@np.linalg.solve(M,rhs);Q=math.pi*np.exp(-c)/np.sqrt(np.linalg.det(M));ck(Q*sig<=np.pi/np.linalg.eigvalsh(H)[0]+1e-7,'anisotropic_shifted_overlap')
print(json.dumps({'counts':dict(sorted(C.items())),'critical_endpoint_errors':critical,'scope':'finite kernel, analytic envelope and attention to cubic endpoint only'},indent=2))
