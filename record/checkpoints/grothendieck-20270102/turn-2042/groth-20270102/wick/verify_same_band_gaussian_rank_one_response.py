import numpy as np,json
from itertools import product
rng=np.random.default_rng(20270102);cnt=0;worst=0.
def check(a,b,tol=2e-8):
 global cnt,worst
 e=float(np.max(np.abs(a-b)));cnt+=1;worst=max(worst,e)
 if e>tol:raise RuntimeError((a,b,e))
for N in (2,3,4):
 for rank in range(1,N+1):
  Z=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));P=Z@Z.conj().T;P/=np.linalg.norm(P,2);a=np.trace(P).real/N
  ev,V=np.linalg.eigh(P);root=(V*np.sqrt(ev))@V.conj().T
  J=np.diag([1]*rank+[0]*(N-rank));C=J@P@J/a
  bs=[np.diag(np.r_[rng.normal(size=rank)+1j*rng.normal(size=rank),np.zeros(N-rank)]) for _ in range(2)];B=[N*b for b in bs]
  u=0j;v=0j;t=0j;s=0j
  vals=[0,np.sqrt(2),np.sqrt(2)*1j,-np.sqrt(2),-np.sqrt(2)*1j];probs=[.5,.125,.125,.125,.125]
  for inds in product(range(5),repeat=N):
   prob=np.prod([probs[k] for k in inds]);g=np.array([vals[k] for k in inds]);x=root@g/np.sqrt(a*N);y=J@x
   h=[np.vdot(x,b@x) for b in B];u+=prob*h[0];v+=prob*h[0]*h[1];t+=prob*np.vdot(x,x)*h[0];s+=prob*np.vdot(y,y)*h[0]
  check(u,np.trace(C@bs[0]));check(v,np.trace(C@bs[0])*np.trace(C@bs[1])+np.trace(C@bs[0]@C@bs[1]));check(t,np.trace(C@bs[0])+np.trace(P@P@B[0])/(a*a*N*N));check(s,(np.trace(C)*np.trace(C@bs[0])+np.trace(C@C@bs[0]))/N)
  for z in np.linalg.eigvalsh(C):
   if (np.sqrt(max(z,0))-1)**2>abs(z-1)+1e-10:raise RuntimeError('sqrt inequality')
   cnt+=1
for N in (5,31,101,1001):
 for s,t,u,v in ((.5,1.3,-.4,.7),(1,1,1,-1),(2,.8,0,0)):
  ds=np.linspace(-np.pi,np.pi,4001);z=np.exp(-s/N+1j*(ds-u/N));w=np.exp(-t/N+1j*(ds-v/N));bz=z/(1-z);bw=w/(1-w);bound=N/(1+N*abs(ds))**2
  outside=abs(ds)>4/N
  if np.max(abs((bz+.5).real[outside])/bound[outside])>50 or np.max(abs((bz-bw).imag[outside])/bound[outside])>100:raise RuntimeError('kernel bound')
  cnt+=2
# Deterministic near/far kernel and time multiplier bounds used by the full physical comparison.
for N,T in ((101,5),(1001,9),(10001,13)):
 for th1,th2 in rng.uniform(-np.pi,np.pi,(30,2)):
  ds=np.linspace(-np.pi,np.pi,8001)
  dist=lambda x: np.abs((x+np.pi)%(2*np.pi)-np.pi)
  gap=dist(th1-th2);q1=1/(1+(N*dist(th1-ds))**2);q2=1/(1+(N*dist(th2-ds))**2)
  if gap>1/(2*T):
   if np.any(q1*q2>16*(T/N)**2*(q1+q2)+1e-14):raise RuntimeError('far kernel overlap')
   cnt+=1
  else:
   D=np.mean(np.exp(1j*np.arange(T)*(th1-th2)))
   if abs(D)<.5:raise RuntimeError('near D')
   cnt+=1
# Finite directional trace derivative, including exact repeated eigenphases.
for N in (3,5,7):
 Q,_=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)));th=rng.uniform(-np.pi,np.pi,N);th[1]=th[0];U=(Q*np.exp(1j*th))@Q.conj().T
 x=rng.normal(size=N)+1j*rng.normal(size=N);x/=np.linalg.norm(x);weights=abs(Q.conj().T@x)**2
 for th0 in (-1.1,.2,2.4):
  z=np.exp(-1/N-1j*th0);I=np.eye(N);h=1e-6
  def trfield(t):
   V=(I+(np.exp(1j*t)-1)*np.outer(x,x.conj()))@U;B=z*V@np.linalg.inv(I-z*V);return np.trace(B)/N
  actual=(trfield(h)-trfield(-h))/(2*h);r=z*np.exp(1j*th);expected=np.sum(weights*1j*r/(1-r)**2)/N
  check(actual,expected,2e-8)
print(json.dumps({'checks':cnt,'result':'PASS','worst_absolute_error':worst},sort_keys=True))
