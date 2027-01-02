"""Finite polar Taylor, signed similarity, and radial coefficient controls."""
import numpy as np,json
from math import comb
rng=np.random.default_rng(20270102);checks=0;worst=0.
def check(x,y,tol=4e-9):
 global checks,worst
 e=float(np.max(np.abs(x-y)))
 if e>tol:raise ValueError((e,tol))
 checks+=1;worst=max(worst,e)
for c in np.linspace(0,1,41):
 for u in [-.003,0,.002]:
  for th in [-.02,-.005,0,.01]:
   z=u+1j*th;h=-np.log(abs(1+c*np.expm1(z)))
   err=abs(h-(-u*c+(th*th-u*u)*c*(1-c)/2))
   if err>2*abs(z)**3+1e-14:raise ValueError((c,u,th,err))
   checks+=1
for d in range(2,9):
 U,_=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
 H=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));H=(H+H.conj().T)/200
 for L in [2,3,7]:
  Ht=[np.linalg.matrix_power(U,j)@H@np.linalg.matrix_power(U.conj().T,j) for j in range(L)]
  # W= -sum (L-1-j)/L H_t gives H+W-U W U* = Havg
  W=-sum(((L-1-j)/L)*Ht[j] for j in range(L))
  check(H+W-U@W@U.conj().T,sum(Ht)/L)
  # exact trace exp bound for diagonal coherent frame test (scalar Jensen)
  Z=rng.normal(size=(d,d));A=Z@Z.T;ev,E=np.linalg.eigh(A)
  weights=abs(E)**2
  if np.any(np.exp(weights@ev)>weights@np.exp(ev)+1e-7):raise ValueError('Jensen')
  checks+=1
for n in [10,30,100,300,1000]:
 m=4*n; a=1.5*n/m
 for k in [n,n+n//4,n+n//2,n+3*n//4,2*n]:
  u=np.sign(k-a*m)*min(.02,np.log(m)**.1/m)
  coeff=2.**(-n)*comb(n,k-n)
  # Analytic circle Cauchy majorant can be checked with direct integral
  th=np.linspace(-np.pi,np.pi,8193)
  w=np.exp(u+1j*th)
  bound=np.trapezoid(abs(w**n*((1+w)/2)**n),th)/(2*np.pi)*np.exp(-u*k)
  if coeff>bound+2e-10:raise ValueError('Cauchy')
  checks+=1
print(json.dumps(dict(checks=checks,max_error=worst),sort_keys=True))
