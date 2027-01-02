"""Finite algebra tests including adverse non-invariant-character reroot; not native dynamic verification."""
import numpy as np,json
rng=np.random.default_rng(625)
checks=0; maxerr=0.; adverse=0; matrix_adverse=0
def check(x,y,tol=3e-9):
 global checks,maxerr
 err=float(np.max(np.abs(x-y)))
 if err>tol: raise ValueError((err,tol))
 maxerr=max(maxerr,err);checks+=1
for d in range(2,12):
 for ell in range(1,11):
  for m in [ell+1,ell+4]:
   E=(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))/(3*np.sqrt(d))
   T=(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))/(3*np.sqrt(d))
   H=E-T
   s=sum((H@np.linalg.matrix_power(T,a)@np.linalg.matrix_power(E,m-a-1) for a in range(ell)),start=np.zeros_like(E))
   target=np.linalg.matrix_power(E,m)-np.linalg.matrix_power(T,ell)@np.linalg.matrix_power(E,m-ell)
   rot=sum((np.linalg.matrix_power(T,a)@H@np.linalg.matrix_power(E,m-a-1) for a in range(ell)),start=np.zeros_like(E))
   check(rot,target)
   check(np.trace(s),np.trace(target))
   if np.max(np.abs(s-target))>1e-8: matrix_adverse+=1
for q in range(3,60):
 # F=+1 on 3 independent cyclic orbits; Fourier test along cyclic direction
 g=rng.random((3,q)); beta=(rng.normal(size=(3,1))+1j*rng.normal(size=(3,1)))*np.ones((3,q))
 D=1+0.001*rng.normal(size=(3,1))*np.ones((3,q))
 for ell in [1,2,min(5,q),q]:
  A=1-np.prod([1-np.roll(g,-j,axis=1) for j in range(ell)],axis=0)
  L=g*sum((np.prod([1-np.roll(g,j,axis=1) for j in range(1,a+1)],axis=0) if a else np.ones_like(g)) for a in range(ell))
  check(np.sum(beta*(D-1)*A),np.sum(beta*(D-1)*L))
  check(np.sum(np.abs(np.sum(beta*A,axis=1))**2),np.sum(np.abs(np.sum(beta*L,axis=1))**2))
  check(abs(np.sum(beta*A))**2- np.sum(np.abs(np.sum(beta*A,axis=1))**2),abs(np.sum(beta*L))**2- np.sum(np.abs(np.sum(beta*L,axis=1))**2))
  chi=np.exp(2j*np.pi*np.arange(q)/q)
  if ell>1 and abs(np.sum(beta*A*chi)-np.sum(beta*L*chi))>1e-8: adverse+=1
 # quotient Fourier compression test: alias gather cannot increase l1
 co=rng.normal(size=7*q)+1j*rng.normal(size=7*q)
 quotient=co.reshape(7,q).sum(axis=0)
 if np.sum(abs(quotient))>np.sum(abs(co))+1e-12: raise ValueError('alias norm growth')
 checks+=1
print(json.dumps(dict(checks=checks,max_error=maxerr,adverse_noninvariant_character=adverse, adverse_matrix_telescope=matrix_adverse),sort_keys=True))
