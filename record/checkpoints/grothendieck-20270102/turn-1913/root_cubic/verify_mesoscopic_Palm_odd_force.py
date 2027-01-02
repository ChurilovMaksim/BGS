import numpy as np,json
rng=np.random.default_rng(20270102+1911)
counts={'antisym':0,'BV':0,'weighted':0}
err={'antisym':0.,'BV_max':0.,'weighted_ratio_max':0.}
def h(q,t):return q*np.sin(t)/((1-q)**2+4*q*np.sin(.5*t)**2)
def principal(t):return (t+np.pi)%(2*np.pi)-np.pi
def bump(t):
 o=np.zeros_like(t);ok=abs(t)<1;o[ok]=np.exp(-1/(1-t[ok]**2));return o
for q in (0.,.5,.9,1-1e-4,1-1e-8,1-1e-12):
 x=np.unique(np.r_[0,np.geomspace(1e-15,np.pi,2000),np.linspace(0,np.pi,4001)])
 f=x*h(q,x);tv=2*np.abs(np.diff(f)).sum()
 if tv>6:raise RuntimeError('BV')
 err['BV_max']=max(err['BV_max'],float(tv));counts['BV']+=1
 for N in (21,61,101):
  for mode in ('clock','uniform','cluster','jitter'):
   if mode=='clock':th=2*np.pi*np.arange(N)/N
   elif mode=='uniform':th=2*np.pi*rng.random(N)
   elif mode=='cluster':th=np.repeat(2*np.pi*np.arange((N+4)//5)/((N+4)//5),5)[:N]
   else:th=2*np.pi*(np.arange(N)+.5*rng.random(N))/N
   th=np.sort(th%(2*np.pi));R=np.arange(N)/N-th/(2*np.pi);L=(np.arange(N)+1)/N-th/(2*np.pi);D=max(R.max(),L.max(),0)-min(R.min(),L.min(),0)
   t=principal(th[None,:]-th[:,None]);H=h(q,t);H[t==0]=0
   # At antipodal numerical endpoints ensure the exact odd kernel value.
   H=np.triu(H,1)-np.triu(H,1).T
   Y=H.sum(axis=1)/N
   for a in (.06,.2,.6):
    for omega in (.1,2.1,5.):
     g=bump(principal(th-omega)/a)
     ref=np.dot(g,Y)/N;rhs=np.sum((g[:,None]-g[None,:])*H)/(2*N*N)
     er=abs(ref-rhs)
     if er>2e-8:raise RuntimeError('antisym')
     err['antisym']=max(err['antisym'],float(er));counts['antisym']+=1
     ratio=abs(ref)*a*a/D
     if ratio>10:raise RuntimeError('discrepancy illustrative')
     err['weighted_ratio_max']=max(err['weighted_ratio_max'],float(ratio));counts['weighted']+=1
print(json.dumps({'counts':counts,'max_error':err},sort_keys=True))
