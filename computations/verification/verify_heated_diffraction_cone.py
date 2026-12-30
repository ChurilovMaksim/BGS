if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""Finite diagnostics for the atom construction/selection. No continuum limit is certified by sampling."""
from collections import Counter
from fractions import Fraction
import json, math
import numpy as np
R=np.random.default_rng(20261230); C=Counter(); worst={}
def ck(b,key):
 if not b: raise ArithmeticError(key)
 C[key]+=1
def maxerr(k,x): worst[k]=max(abs(float(x)),worst.get(k,0.))
freq=np.array([.75,1.3,1.95]); mass=np.array([1/3,1/7,1/5]); C0=60.; norm=5/7; b=2*np.sqrt(mass/(C0*norm)); ck(b.sum()<.5,'positivity_margin')
for L in [16,24,36,54,76]:
 n=2**16; span=8*L; dx=span/n; xs=dx*(np.arange(n)-n//2); us=np.fft.fftshift(np.fft.fftfreq(n,dx)); du=1/span
 g=np.maximum(0,1-(xs/L)**2)**2*15/16; h=g/L*(1+np.cos(2*np.pi*xs[:,None]*freq)@b); h=h/(dx*h.sum()); ck(h.min()>=0,'nonnegative_modulated_density');
 P=np.fft.fftshift(np.fft.fft(np.fft.ifftshift(h)))*dx; sp=C0*L*abs(P)**2
 for j in range(len(freq)):
  for sign in [-1,1]:
   win=abs(us-sign*freq[j])<=.19; a=sp[win].sum()*du; maxerr('atom_mass',a-mass[j]); ck(abs(a-mass[j])<.001,'two_sided_atom_mass');
  ck(abs((us[(abs(us-freq[j])<=.19)]*sp[(abs(us-freq[j])<=.19)]).sum()*du-freq[j]*mass[j])<.001,'atom_first_moment')
 zero=abs(us)<.19; ck(abs(sp[zero].sum()*du-C0*norm)<.01,'mandatory_dc_companion');
 for r in [31,127,509,2003]:
  z=np.interp((np.arange(r)+.5)/r,np.cumsum(h)*dx,xs); ck(np.all(np.diff(z)>0) and np.max(np.abs(z))<=L,'distinct_cloud_quantiles');
  for u in [-3.1,-.75,-.1,0.,.17,.54,1.3,3.8]:
   exact=np.sum(np.exp(2j*np.pi*u*xs)*h)*dx; approx=np.mean(np.exp(2j*np.pi*u*z)); err=abs(approx-exact); ck(err<=2*np.pi*abs(u)*(2*L/r+dx)+1e-10,'quantile_fourier_discrepancy')
  for u,v in R.uniform(-2,2,size=(12,2)):
   a=np.mean(np.exp(2j*np.pi*u*z)); c=np.mean(np.exp(2j*np.pi*v*z)); ck(abs(a-c)<=2*np.pi*L*abs(u-v)+1e-12,'empirical_frequency_variation')
for N in [37,71,109,173,257]:
 for T in [2,3,5]:
  center=np.arange(T)*N/T+R.uniform(-.1,.1,size=T); cloud=R.uniform(-.4,.4,size=7); m=np.arange(1,2*N+1); u=m/N
  v=np.maximum(0,1-abs(u-1.42)/.4)**3; Z=np.exp(2j*np.pi*np.outer(u,cloud)).sum(axis=1); D=np.exp(2j*np.pi*np.outer(u,center)).sum(axis=1)
  allx=(center[:,None]+cloud[None,:]).ravel(); score=np.exp(2j*np.pi*np.outer(u,allx)).sum(axis=1)
  ck(np.max(abs(score-D*Z))<1e-10,'clock_cloud_factorization'); w=v*abs(Z)**2; TV=abs(w[0])+abs(w[-1])+abs(np.diff(w)).sum()
  for i in range(T):
   for j in range(T):
    if i==j: continue
    phase=np.exp(2j*np.pi*m*(center[i]-center[j])/N); ck(abs(phase@w)<=TV/abs(1-phase[0])+1e-9,'complex_cross_center_abel')
for n in range(1,18):
 for depth in range(1,14):
  I=R.integers(-50,51,size=n+1); a=R.integers(-25,26,size=n); M=np.r_[0,np.cumsum(np.diff(I)-a)]; MR=np.r_[0,np.cumsum(np.diff(I[::-1])-a[::-1])];
  for s in range(n+1): ck(2*(I[s]-I[0])==M[s]-(MR[-1]-MR[n-s]),'exact_forward_backward_cancellation');
  costs=[Fraction(0) if j==0 else Fraction(int(R.integers(0,3*depth+1)),depth) for j in range(n+1)]; prob=sum(v/2**j for j,v in enumerate(costs));
  for j,v in enumerate(costs):ck(v<=2**j*prob,'weighted_stage_diagonal')
for N in [47,79,113]:
 loops=R.uniform(0,N,size=(19,12)); a=np.linspace(0,N,4096,endpoint=False)
 for pts in loops:
  d=(pts[:,None]-a+N/2)%N-N/2; z=np.maximum(0,1-(d/1.6)**2); g=z**3; gp=-6/1.6**2*d*z**2; D=(abs(d)<1.6).sum(axis=0)
  for Q in [2,3,4,5]:
   grad=Q*(g.sum(axis=0)**(Q-1)*gp).mean(axis=1); c=Q**2*max(abs(gp).max(),1)**2*(3.2+N/4096)
   ck(np.sum(grad**2)<=c*(D**(2*Q-1)).mean()/N+1e-11,'rooted_moment_energy_cauchy')
print(json.dumps({'scope':'finite atom/quantile/interference and time-selection controls; not asymptotic evidence','counts':dict(sorted(C.items())),'worst':worst},sort_keys=True,indent=2))
