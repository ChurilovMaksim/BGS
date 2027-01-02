import numpy as np,json
rng=np.random.default_rng(20270102);cnt=0;worst=0.
def check(a,b,tol=2e-8):
 global cnt,worst
 e=float(np.max(np.abs(a-b)));cnt+=1;worst=max(worst,e)
 if e>tol:raise RuntimeError((a,b,e))
for N in (3,5,11,101):
 th=rng.uniform(-np.pi,np.pi,N);theta=np.linspace(-np.pi,np.pi,8192,endpoint=False)
 weights=rng.random(N);weights/=weights.sum()
 for s in (.1,.8,2.):
  z=np.exp(-s/N+1j*(th[None,:]-theta[:,None]));C=np.sum(weights*(1+z)/(1-z),axis=1);g=(C-1)/(C+1)
  for R in (2.,8.,16.,32.):
   h=1-1/R;v=((1+h*g)/(1-h*g)).real;mask=abs(C)>=R
   if np.any(v[mask]<R/9-1e-8):raise RuntimeError('Herglotz pointwise')
   cnt+=1
  # Signed centered measure exact diagonal mean error.
  d=rng.normal(size=N);d-=d.mean();b=z/(1-z)/N
  check(np.sum(d*b,axis=1),.5*np.sum(d*(1+z)/(1-z)/N,axis=1))
for N,T in ((101,5),(1001,9),(10001,13)):
 for th1,th2 in rng.uniform(-np.pi,np.pi,(30,2)):
  ds=np.linspace(-np.pi,np.pi,8001);dist=lambda x:np.abs((x+np.pi)%(2*np.pi)-np.pi)
  q1=1/(1+N*dist(th1-ds));q2=1/(1+N*dist(th2-ds))
  if dist(th1-th2)>1/(2*T):
   if np.any(q1*q2>4*T/N*(q1+q2)+1e-14):raise RuntimeError('far kernel overlap')
  else:
   if abs(np.mean(np.exp(1j*np.arange(T)*(th1-th2))))<.5:raise RuntimeError('near D')
  cnt+=1
for N in (3,5,9):
 Z=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));C=Z@Z.conj().T;C*=N/np.trace(C).real;E=C-np.eye(N)
 b=np.diag(rng.normal(size=N)+1j*rng.normal(size=N));check(np.trace(C@b@C@b.conj().T),np.trace(b@b.conj().T)+np.trace(E@b@b.conj().T)+np.trace(b@E@b.conj().T)+np.trace(E@b@E@b.conj().T))
 check(np.trace(E@b@E@b.conj().T),sum(abs(E[i,j])**2*b[j,j]*np.conj(b[i,i]) for i in range(N) for j in range(N)))
 vals=np.linalg.eigvalsh(C)
 if np.any((np.sqrt(vals)-1)**2>np.abs(vals-1)+1e-10):raise RuntimeError('sqrt inequality')
 cnt+=N
print(json.dumps({'checks':cnt,'result':'PASS','worst_absolute_error':worst},sort_keys=True))
