"""Exact finite coefficient controls on noncommutative random unitary and repeated motif."""
import numpy as np,json
rng=np.random.default_rng(20270102);checks=0;worst=0.
def check(x,y,tol=8e-9):
 global checks,worst
 e=float(np.max(np.abs(x-y)))
 if e>tol: raise ValueError((e,tol))
 checks+=1;worst=max(worst,e)
for N in range(3,10):
 for r in range(1,N):
  U,_=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))
  P=np.diag([0]*(N-r)+[1]*r);Q=np.eye(N)-P
  J=np.eye(N)[:,-r:];A=U[:-r,:-r];B=U[:-r,-r:];C=U[-r:,:-r];D=U[-r:,-r:]
  K=9
  Rs=[np.zeros((r,r),complex),D]+[C@np.linalg.matrix_power(A,n-2)@B for n in range(2,K+1)]
  c={(0,0):np.eye(r)}
  for k in range(1,K+1):
   for m in range(k,K+1):
    c[k,m]=sum((Rs[n]@c.get((k-1,m-n),np.zeros((r,r))) for n in range(1,m+1)),start=np.zeros((r,r),complex))
  ds={0:np.eye(N)}
  for m in range(1,K+1):
   ds={k:Q@U@ds.get(k,np.zeros((N,N)))+P@U@ds.get(k-1,np.zeros((N,N))) for k in range(m+1)}
   check(np.trace(ds[0]),np.trace(np.linalg.matrix_power(A,m)))
   check(J.T@ds[0]@J,0)
   check(sum(np.linalg.norm(d,'fro')**2 for d in ds.values()),N)
   if sum(np.linalg.norm(J.T@d@J,'fro')**2 for d in ds.values())>r+1e-8: raise ValueError('compression budget')
   checks+=1
   for k in range(1,m+1):
    check(J.T@ds[k]@J,c[k,m])
    check(np.trace(ds[k]),m/k*np.trace(c[k,m]))
   check(sum(c[k,m] for k in range(1,m+1)),J.T@np.linalg.matrix_power(U,m)@J)
for N in [45,75,105,125]:
 for b in [5,15,25]:
  if N%b:continue
  motif=np.zeros(b);motif[[0,1,b//2]]=1
  p=np.tile(motif,N//b);alpha=p.mean()
  for m in [N//2,N+1,2*N+2]:
   h=sum(np.roll(p,-t) for t in range(1,m+1))
   if max(abs(h-alpha*m))>2*p[:b].sum()+1e-10:raise ValueError('motif visits')
   checks+=1
print(json.dumps(dict(checks=checks,max_error=worst),sort_keys=True))
