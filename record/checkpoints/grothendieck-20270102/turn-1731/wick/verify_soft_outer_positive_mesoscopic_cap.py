import json
import numpy as np
def check(x):
 if not x: raise RuntimeError("failed")
rng=np.random.default_rng(20270102)
checks=0
maxerr=0.
for n in (7,19,41,97):
 for repeat in range(12):
  # Include regular and clustered grids and dense positive aperture, noncommuting cotangent.
  th=(np.arange(n)*2*np.pi/n if repeat%3==0 else rng.uniform(-np.pi,np.pi,n))
  if repeat%3==2: th[:n//2]=rng.normal(0,.01,n//2)
  q,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
  c=rng.uniform(0,1,n); C=(q*c)@q.conj().T; D=(q*np.sqrt(c))@q.conj().T
  r=np.sum(c); s=.8; h=np.tanh(s/(2*r))
  cot=1/np.tan((th-.023)/2); H=(D*cot)@D; ev=np.linalg.eigvalsh(H)
  K=np.eye(n)-C+1j*H; yy=np.sort(np.linalg.eigvals(K).imag)
  check(np.sum((yy-ev)**2)<=np.sum(c*c)+1e-8); checks+=1
  for t in (1,2,5,20,100):
   check(np.sum(ev>t)<=np.sum(cot>t)); checks+=1
   check(np.sum(ev<-t)<=np.sum(cot<-t)); checks+=1
  f=lambda x:(h*x)**2/(1+(h*x)**2)
  check(np.sum(f(yy))<=2*np.sum(f(ev))+2*h*h*np.sum(c*c)+1e-8); checks+=1
  xs=np.sort(np.abs(ev)); layer=np.sum((n-np.arange(n))*np.diff(np.r_[0.,f(xs)]))
  err=abs(layer-np.sum(f(ev)));maxerr=max(err,maxerr);check(err<1e-10);checks+=1
  T=max(2,int(np.log(n))); theta=.123
  A=np.exp(1j*np.arange(T)[:,None]*(th-theta)); fejer=np.sum(abs(np.sum(A,axis=0))**2)/T
  tr=np.sum(np.exp(1j*np.arange(1,T)[:,None]*(th-theta)),axis=1)
  rhs=n+2*np.real(np.sum((1-np.arange(1,T)/T)*tr));err=abs(rhs-fejer);maxerr=max(err,maxerr);check(err<1e-10);checks+=1
print(json.dumps(dict(checks=checks,maxerr=maxerr)))
