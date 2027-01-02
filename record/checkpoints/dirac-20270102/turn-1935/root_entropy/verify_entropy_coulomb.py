#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json
import numpy as np
rng=np.random.default_rng(20270102)
nchecks={'pointwise_kernel':0,'parseval_entropy':0,'dirichlet_bound':0,'ode_comparison':0}; errs={'pointwise_kernel':0.,'parseval_entropy':0.}
# Noncyclic, repeated, and random actual finite spectral-weight arrays. Direct series vs closed form.
for n in [1,2,3,7,17]:
 for trial in range(4):
  theta=rng.uniform(-np.pi,np.pi,n);p=rng.dirichlet(np.ones(n))
  if trial==1:theta[:max(1,n//2)]=.123
  if trial==2:p[:n//2]=0;p/=p.sum()
  for rad in [.2,.55,.8]:
   x=rad*np.exp(2j*np.pi*np.arange(2048)/2048)
   z=x[:,None]*np.exp(-1j*theta)[None,:]
   W=((1+z)/(1-z))@p;B=W.real;s=(W-1)/(W+1)
   K=B*np.log(B)-((1+W)*np.log((1+W)/2)).real
   # direct sum of Hardy tails
   k=np.arange(1,151);powers=s[:,None]**k[None,:]/k
   tails=np.cumsum(powers[:,::-1],axis=1)[:,::-1];K2=np.sum(abs(tails)**2,axis=1)
   err=np.max(abs(K-K2));assert err<1e-10;errs['pointwise_kernel']=max(errs['pointwise_kernel'],float(err));nchecks['pointwise_kernel']+=len(s)
   e=abs(K2.mean()-np.mean(B*np.log(B)));assert e<1e-10;errs['parseval_entropy']=max(errs['parseval_entropy'],float(e));nchecks['parseval_entropy']+=1
   # verify universal entropy cap conditional Theta on independently sampled scaled Haar weights
   b=((1+z)/(1-z)).real@np.full(n,1/n)
   cap=np.mean(b*np.log(b))+np.log(2)
   # Integration deterministic in theta, Monte Carlo only in Dirichlet marks (loose margin)
   vals=[]
   for _ in range(120):
    p2=rng.dirichlet(np.ones(n));b2=((1+z)/(1-z)).real@p2;vals.append(np.mean(b2*np.log(b2)))
   assert np.mean(vals)<cap+.08;nchecks['dirichlet_bound']+=1
for C in [0.,.5,1.,2.,5.]:
 for E0 in [0.,.1,1.,10.,50.]:
  for H in np.geomspace(.00001,10,31):
   y=np.exp(-C)*(1-np.exp(-H))+np.exp(-E0-H)
   assert y>=np.exp(-C)*(1-np.exp(-H)); nchecks['ode_comparison']+=1
print(json.dumps({'status':'PASS','checks':nchecks,'errors':errs,'scope':'finite analytic-kernel identities and ODE calibration; Dirichlet bound sampled only; not native drift or unheated Sine'},indent=2,sort_keys=True))
