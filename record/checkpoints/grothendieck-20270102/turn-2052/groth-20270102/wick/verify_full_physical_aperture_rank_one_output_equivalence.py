import numpy as np,json
rng=np.random.default_rng(20270102);cnt=0;worst=0.
def check(a,b,tol=2e-8):
 global cnt,worst
 e=float(np.max(np.abs(a-b)));cnt+=1;worst=max(worst,e)
 if e>tol:raise RuntimeError((a,b,e))
for N in (3,5,11,17):
 Q,_=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)));th=rng.uniform(-np.pi,np.pi,N);th[1]=th[0];U=(Q*np.exp(1j*th))@Q.conj().T;I=np.eye(N)
 for r in range(3):
  v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v);P=np.outer(v,v.conj())
  for phi in (0.,.01,-.4,1.3,np.pi):
   c=np.exp(1j*phi)-1;Up=(I+c*P)@U
   for height,offset in ((.1,-.4),(.7,.5),(2.,1.4)):
    z=np.exp(-height/N-1j*offset);R=np.linalg.det(I-z*Up)/np.linalg.det(I-z*U);B=z*U@np.linalg.inv(I-z*U);Bp=z*Up@np.linalg.inv(I-z*Up);h=np.vdot(v,B@v);hp=np.vdot(v,Bp@v);k=np.vdot(v,(B+B@B)@v)/N
    check(R,1-c*h);check(1/R,1-(np.exp(-1j*phi)-1)*hp);check(np.trace(Bp)/N,np.trace(B)/N+c*k/R)
print(json.dumps({'checks':cnt,'result':'PASS','worst_absolute_error':worst},sort_keys=True))
