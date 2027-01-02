import numpy as np,math,json
rng=np.random.default_rng(20270102);err={'dirichlet_L1_scaled':0.,'spectral_endpoint_scaled':0.,'height_difference_tail':0.};checks=0
x=np.linspace(-np.pi,np.pi,131073);ex=np.exp(1j*x)
for k in [1,2,5,10,20,50,100,200,500,1000]:
 den=1-ex; f=np.empty_like(ex); mask=np.abs(den)>1e-8
 f[mask]=ex[mask]*(1-(k+1)*ex[mask]**k+k*ex[mask]**(k+1))/den[mask]**2;f[~mask]=k*(k+1)/2
 val=np.trapezoid(abs(f),x)/(k*math.log(2+k));err['dirichlet_L1_scaled']=max(err['dirichlet_L1_scaled'],val);checks+=1
for N in [53,101,257]:
 for _ in range(10):
  ph=np.sort((rng.uniform(0,2*np.pi,N)+rng.normal(0,.1,N))%(2*np.pi));u=ph/(2*np.pi);D=max(np.arange(1,N+1)/N-u)-min(np.arange(N)/N-u)
  for k in [1,3,7,15,int(math.sqrt(N))]:
   z=np.exp(-.6/N+1j*rng.uniform(-np.pi,np.pi));val=abs(sum(z**j*np.exp(1j*j*ph).mean() for j in range(1,k+1)))
   err['spectral_endpoint_scaled']=max(err['spectral_endpoint_scaled'],val/(D*k*math.log(k+2)));checks+=1
  # exact normalized resolvent height-difference tail comparison scalar envelope
  delta=np.abs((ph+np.pi)%(2*np.pi)-np.pi);zs=np.exp(-.6/N);zt=np.exp(-1.3/N)
  value=np.abs(zs*np.exp(1j*ph)/(1-zs*np.exp(1j*ph))-zt*np.exp(1j*ph)/(1-zt*np.exp(1j*ph)))/N
  err['height_difference_tail']=max(err['height_difference_tail'],max(value*(1+N*delta)**2));checks+=1
assert err['dirichlet_L1_scaled']<20 and err['spectral_endpoint_scaled']<20 and err['height_difference_tail']<20
print(json.dumps({'scope':'finite derivative L1/discrepancy endpoint and height-difference pointwise tail model checks','checks':checks,'max_errors':err},indent=2))
