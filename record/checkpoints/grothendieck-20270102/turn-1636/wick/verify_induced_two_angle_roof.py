"""Exact finite cyclic-return branch geometry and generic colligation budget."""
import numpy as np,json
rng=np.random.default_rng(20270102);checks=0;worst=0.
def check(x,y,tol=5e-9):
 global checks,worst
 e=float(np.max(np.abs(x-y)))
 if e>tol:raise ValueError((e,tol))
 checks+=1;worst=max(worst,e)
for N in [11,21,31,43]:
 for r in [2,3,5,7]:
  n=np.ones(r,dtype=int)+rng.multinomial(N-r,np.full(r,1/r))
  idx=np.r_[0,np.cumsum(n[:-1])]
  U=np.roll(np.eye(N),1,axis=0);q=np.array([i for i in range(N) if i not in idx],int)
  A=U[np.ix_(q,q)];B=U[np.ix_(q,idx)];C=U[np.ix_(idx,q)];D=U[np.ix_(idx,idx)]
  bs=[D];X=B.copy()
  for k in range(2,max(n)+1):bs.append(C@X);X=A@X
  check(sum(b.T@b for b in bs),np.eye(r))
  for j,b in enumerate(bs):
   for k,c in enumerate(bs):
    if j!=k:check(b.T@c,0);check(b@c.T,0)
  for theta in [-.8,0,.4,1.3]:
   for s in [-2,0,1.3]:
    a=r/N
    v=sum(np.exp(1j*theta*(k+1))*b for k,b in enumerate(bs))
    w=sum(np.exp(1j*(theta+a*s)*(k+1))*b for k,b in enumerate(bs))
    check(v.conj().T@w,np.diag(np.exp(1j*a*s*n)))
    for p in [1,2,3]:check(np.trace(np.linalg.matrix_power(v.conj().T@w,p))/r,np.mean(np.exp(1j*p*a*s*n)))
print(json.dumps(dict(checks=checks,max_error=worst),sort_keys=True))
