import json, math,itertools
import numpy as np

def require(c):
 if not c:raise RuntimeError('check failed')

rng=np.random.default_rng(4137)
# Exact up-to-roundoff fixed covariance copy and arbitrary scalar realization.
checks=0;maxerr=0.
for d in (3,7,11):
 P=rng.uniform(size=(d,5));P=P/P.sum(axis=0)[None,:]
 b=rng.uniform(.1,2,size=5);D=(P*b)@(P*b).T
 pstar=(P*b**2).sum(axis=1)/sum(b**2)
 for t in (0.,1.,-2j,10+3j,100.):
  c=t*b**2/sum(b**2)
  K=max(2,2*math.ceil(max(abs(c)/b)**2/2)+2)
  out=np.zeros(d,complex);Dcopy=np.zeros((d,d))
  for j in range(5):
   target=c[j]/(b[j]*math.sqrt(K))
   mag=abs(target);ang=np.angle(target);phi=math.acos(min(1.,mag))
   # K/2 copies each of two conjugate pair phases around mean angle.
   zsum=K/2*(np.exp(1j*(ang+phi))+np.exp(1j*(ang-phi)))
   out+=P[:,j]*b[j]*zsum/math.sqrt(K)
   Dcopy+=K*(b[j]**2/K)*np.outer(P[:,j],P[:,j])
  err=max(np.linalg.norm(Dcopy-D),np.linalg.norm(out-t*pstar),abs(out.sum()-t))
  maxerr=max(maxerr,err);require(err<1e-10);checks+=1

# Exact finite Weyl Parseval for actual polynomial matrices K_w^m.
energy_checks=0;max_energy_error=0.
for N in (3,5,7):
 U=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
 V=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
 C=V@np.diag(rng.uniform(size=N))@V.conj().T
 P0=(np.eye(N)-C)@U;P1=C@U
 m=5
 coeff=[np.eye(N,dtype=complex)]
 for _ in range(m):
  nxt=[np.zeros((N,N),complex) for _ in range(len(coeff)+1)]
  for k,A in enumerate(coeff):nxt[k]+=P0@A;nxt[k+1]+=P1@A
  coeff=nxt
 Ws=[]
 for a,bv in itertools.product(range(N),repeat=2):
  W=np.zeros((N,N),complex)
  for j in range(N):W[(j+a)%N,j]=np.exp(2j*np.pi*bv*j/N)
  Ws.append(W)
 lhs=sum(abs(np.trace(W.conj().T@A))**2 for W in Ws for A in coeff)
 rhs=N*sum(np.linalg.norm(A,'fro')**2 for A in coeff)
 rhs2=0.
 for j in range(2*m+1):
  w=np.exp(2j*np.pi*j/(2*m+1));K=(np.eye(N)+(w-1)*C)@U
  rhs2+=N*np.linalg.norm(np.linalg.matrix_power(K,m),'fro')**2/(2*m+1)
 err=max(abs(lhs-rhs),abs(lhs-rhs2));max_energy_error=max(max_energy_error,err)
 require(err<1e-9);energy_checks+=1
print(json.dumps({'fixed_D_phase_checks':checks,'fixed_D_max_error':maxerr,'Weyl_energy_checks':energy_checks,'Weyl_energy_max_error':max_energy_error,'scope':'finite abstract covariance realization and exact toy Weyl Parseval only'},sort_keys=True))
