import math, json, random
import numpy as np
rng=random.Random(30122026)
# deterministic high-frequency regular circular configurations; include seam and almost collisions
cases=0; max_drift_ratio=0.; max_external=0.
for N in (3,5,11,31,101,501):
 for r in sorted(set((2, min(N,3), max(2,N//2),N))):
  for rep in range(75):
   x=sorted(rng.random()*N for _ in range(N))
   if rep%4==0 and N>=3:
    x[1]=x[0]+min(1e-8,(x[2]-x[0])/3)
   start=rng.randrange(N); lift=np.array(x[start:]+[v+N for v in x[:start]])
   y=lift[:r]; z=lift[r:]; off=y-y.mean(); c=math.pi/N
   internal=0.
   for i in range(r):
    for j in range(i):
     d=y[i]-y[j]; v=c*d/math.tan(c*d)
     if v>1+1e-10:raise RuntimeError('internal')
     internal+=2*v
   external=0.
   for t in z:
    f=c/np.tan(c*(y-t)); v=2*np.dot(off,f)
    if v>1e-6*max(1,np.linalg.norm(off)*np.linalg.norm(f)):raise RuntimeError('external')
    external+=v; max_external=max(max_external,v)
   drift=r-1+internal+external; max_drift_ratio=max(max_drift_ratio,drift/(r*r-1))
   if drift>r*r-1+1e-6:raise RuntimeError('drift')
   cases+=1
# finite grid stress of full balanced rational ratio envelope; analytic proof handles supremum/infinite tails
log_cases=0; max_envelope_ratio=0.
for p in (2,3,4,5):
 sig=np.array([1]*p+[-1]*p,dtype=float)
 for R in (2,5,20,100,500,2000):
  for rep in range(10):
   real=np.array([rng.uniform(-R,R) for _ in sig]); real-=sig*np.dot(sig,real)/len(sig); real-=real.mean()
   im=np.array([(-1)**j*(1+j/5) for j in range(len(sig))]); im-=sig*np.dot(sig,im)/len(sig)
   # avoid zero height while keeping centroid; retry pathological height choices
   if min(abs(im))<.05: im=im+1.23
   w=real+1j*im; rr=1+max(abs(w)); J=int(12*rr)+1
   bins=np.arange(-J,J); t=bins[:,None]+np.linspace(0,1,7)[None,:]
   val=np.sum(np.log(np.abs(t[:,:,None]-w[None,None,:]))*sig[None,None,:],axis=2)
   est=np.sum(np.max(np.maximum(val,0),axis=1)); max_envelope_ratio=max(max_envelope_ratio,float(est/rr));log_cases+=1
# mixed heat plane waves: variable positive variance convolution conserved, real and complex exponent
mix_cases=0; max_mix=0.
for d in (2,4,6,8):
 eps=np.array([(-1)**j for j in range(d)])
 for rep in range(100):
  a=np.array([rng.uniform(-1,1)+1j*rng.uniform(-1,1) for _ in range(d)])
  s0=rng.uniform(.1,5); L=s0+2; x=np.array([rng.uniform(-2,2) for _ in range(d)])
  target=np.exp(np.dot(a,x)+.5*s0*np.dot(eps,a*a)+.5*L*np.dot(a,a))
  for s in (0,s0*.3,s0*.8,s0):
   v=L+eps*(s0-s)
   value=np.exp(np.dot(a,x)+.5*s*np.dot(eps,a*a)+.5*np.dot(v,a*a))
   err=abs(value-target)/max(1,abs(target));max_mix=max(max_mix,err)
   if err>1e-12:raise RuntimeError('mixed')
   mix_cases+=1
print(json.dumps(dict(cluster_cases=cases,max_external=max_external,max_internal_drift_ratio=max_drift_ratio,envelope_grid_cases=log_cases,max_observed_envelope_scale=max_envelope_ratio,mixed_heat_cases=mix_cases,max_convolution_relative_error=max_mix),sort_keys=True))
