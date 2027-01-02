"""Exact finite variance, Fejer, and Weyl-center covariance identities."""
import numpy as np,json
rng=np.random.default_rng(2027);checks=0;worst=0.
def check(x,y,tol=4e-9):
 global checks,worst
 e=float(np.max(np.abs(x-y)))
 if e>tol:raise ValueError((e,tol))
 checks+=1;worst=max(worst,e)
for N in [3,5,7,9]:
 Q,_=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))
 th=rng.uniform(-np.pi,np.pi,N);U=Q@np.diag(np.exp(1j*th))@Q.conj().T
 C=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));C=(C+C.conj().T)/2
 C-=np.trace(C)/N*np.eye(N);M=Q.conj().T@C@Q
 gap=th[:,None]-th[None,:];mu=abs(M)**2/N
 variance=float(np.sum(abs(np.diag(M))**2)/N)
 for T in [2,3,7,20]:
  K=sum(np.linalg.matrix_power(U,-j)@C@np.linalg.matrix_power(U,j) for j in range(T))/T
  val=np.linalg.norm(K,'fro')**2/N
  fejer=abs(sum(np.exp(1j*j*gap) for j in range(T))/T)**2
  check(val,np.sum(mu*fejer))
  if variance>val+1e-10:raise ValueError('diagonal projection')
  checks+=1
 for rho in [.25,.8,.99]:
  kernel=(1-rho*rho)/abs(1-rho*np.exp(1j*gap))**2
  abel=np.sum(mu*kernel)
  if variance*(1+rho)/(1-rho)>abel+1e-9:raise ValueError('stationary cap')
  checks+=1
 # finite Weyl center average
 W=[np.roll(np.diag(np.exp(2j*np.pi*b*np.arange(N)/N)),a,axis=0) for a in range(N) for b in range(N)]
 coeff=np.array([np.trace(w.conj().T@C)/N for w in W])
 p=np.array([np.sum(abs(np.diag(Q.conj().T@w@Q))**2)/N for w in W])
 v=[]
 for w in W:
  V=Q.conj().T@w@C@w.conj().T@Q;v.append(np.sum(abs(np.diag(V))**2)/N)
 check(np.mean(v),np.sum(abs(coeff)**2*p))
 check(np.sum(p),N)
for T in [3,5,13,31]:
 z=np.exp(2j*np.pi*np.arange(T)/T)
 for k in range(1,T):check(np.mean(z**k),0)
 check(np.mean(abs(sum(z**j for j in range(T))/T)**2),1/T)
print(json.dumps(dict(checks=checks,max_error=worst),sort_keys=True))
