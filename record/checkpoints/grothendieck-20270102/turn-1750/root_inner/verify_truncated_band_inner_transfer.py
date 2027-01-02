import numpy as np,json
rng=np.random.default_rng(20270102)
cnt=dict(band_kernel=0,inner_bad_factors=0,weak_label_permutation=0)
minratio=1e9;maxerr=0.
for n in (16,41,101,257,1000,4096):
 m=np.arange(n,2*n+1)
 delta=np.r_[np.geomspace(1e-8/n,10/n,100),rng.uniform(0,np.pi,128)]
 for d in delta:
  band=np.sum(4*np.sin(m*d/2)**2)/n
  ratio=band/min(1,(n*d)**2)
  if ratio<.03:raise RuntimeError(('band',n,d,ratio))
  minratio=min(minratio,ratio);cnt['band_kernel']+=1
# Exact scalar normalized inner factor, approximate H2 quadrature at radial distance s/N.
s=.7
for n in (128,512,1024,4096):
 r=np.exp(-s/n);q=max(1,int(np.sqrt(n)))
 th=np.linspace(0,2*np.pi,max(32768,32*n),endpoint=False);z=np.exp(1j*th)
 p=rng.choice(n,size=q,replace=False);angles=2*np.pi*p/n
 angles2=angles+.4
 B=np.ones_like(z);B2=np.ones_like(z)
 for a,b in zip(angles,angles2):
  w=np.exp(-1j*a)*z;w2=np.exp(-1j*b)*z
  B*= (r-w)/(1-r*w); B2*=(r-w2)/(1-r*w2)
 target=2*(1-r**q)
 e=max(abs(np.mean(abs(B-1)**2)-target),abs(np.mean(abs(B2-1)**2)-target))
 if e>2e-6:raise RuntimeError(('bad inner',n,q,e))
 maxerr=max(maxerr,float(e));cnt['inner_bad_factors']+=2
 if np.mean(abs(B-B2)**2)>4*target+1e-5:raise RuntimeError('triangle')
 cnt['weak_label_permutation']+=1
print(json.dumps({'counts':cnt,'min_band_ratio':round(float(minratio),12),'max_bad_inner_error':round(maxerr,12)},sort_keys=True))
