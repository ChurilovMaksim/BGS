import numpy as np, json
rng=np.random.default_rng(814885)
err=[0.,0.]
for _ in range(500):
 r=rng.uniform(.51,1.99); t=rng.uniform(.05,2*np.pi-.05); h=1e-6
 f=lambda rr,tt: np.log(abs(1-rr*np.exp(1j*tt)))
 p=min(r,1/r); den=1-2*p*np.cos(t)+p*p
 P=(1-p*p)/den; Q=2*p*np.sin(t)/den
 a=(f(r,t+h)-f(r,t-h))/(2*h)
 b=(f(r+h,t)-f(r-h,t))/(2*h)
 e=[abs(a-Q/2)/max(1,abs(a)),abs(b-(1-np.sign(1-r)*P)/(2*r))/max(1,abs(b))]
 err=[max(x,y) for x,y in zip(err,e)]
assert max(err)<1e-6
out=[]
z=np.exp(1j*np.linspace(.000271,2*np.pi+.000271,32768,endpoint=False))
for typ in ('clock','cluster','random'):
 for n in (16,64,128):
  angles=2*np.pi*(np.arange(n)+.13)/n if typ=='clock' else np.zeros(n)+.071 if typ=='cluster' else rng.uniform(0,2*np.pi,n)
  x=np.exp(1j*angles)
  delta=.1/n**2
  y=(1+delta)*x; x=(1-delta)*x*np.exp(1j*delta)
  d=float(np.sum(abs(x-y)))
  # product of factor quotients directly avoids catastrophic underflow of repeated spectra
  q=np.prod((1-z[:,None]*x)/(1-z[:,None]*y),axis=1)
  log=np.log(abs(q))
  w=max(float(np.mean(abs(log)>h)*h/d) for h in (.01,.05,.1,.25,.5,1.))
  p=max(float(np.mean(abs(q-1)>h)*h/d) for h in (.01,.05,.1,.25,.5,.9))
  out.append(dict(kind=typ,n=n,total_chord=d,weak_log_ratio=w,weak_complex_ratio=p))
  assert max(w,p)<5
print(json.dumps(dict(radial_angular_identity_cases=500,max_relative_error=err,adverse=out),indent=2))
