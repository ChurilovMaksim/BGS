import numpy as np
import json
rng=np.random.default_rng(20270102)
cases=0;err=0.
for n in (2,3,7,11):
 for rep in range(3):
  theta=rng.uniform(-np.pi,np.pi,n)
  if rep==0:theta[1]=theta[0]
  U=np.diag(np.exp(1j*theta));I=np.eye(n,dtype=complex)
  v=rng.normal(size=n)+1j*rng.normal(size=n);v/=np.linalg.norm(v)
  if rep==1:
   v=np.zeros(n,dtype=complex);v[0]=1
  P=np.outer(v,v.conj())
  for m in (1,2,3,5,8,12):
   acc=0.
   Up=[np.linalg.matrix_power(U,j) for j in range(m+1)]
   for phase in np.linspace(0,2*np.pi,2*m+3,endpoint=False):
    u=np.exp(1j*phase);V=(I+(u-1)*P)@U
    # Exact divided difference (V^m-U^m)/(u-1), including u=1 limit.
    A=sum(np.linalg.matrix_power(V,j)@P@Up[m-j] for j in range(m))
    acc+=np.linalg.norm(A,'fro')**2/(2*m+3)
   lhs=4*np.pi*acc;rhs=4*np.pi*m
   e=abs(lhs-rhs);err=max(err,e);assert e<1e-10
   cases+=1
print(json.dumps(dict(exact_trig_cot_energy_cases=cases,max_abs_error=err),sort_keys=True))
