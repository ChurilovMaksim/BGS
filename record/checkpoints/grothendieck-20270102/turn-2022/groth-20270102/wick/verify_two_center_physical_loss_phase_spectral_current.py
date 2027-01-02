import numpy as np
import json
from itertools import product
rng=np.random.default_rng(20270102)
worst=0.; count=0
for N in (3,5,7):
  t=np.arange(N); v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v)
  vs=[np.exp(2j*np.pi*b*t/N)*np.roll(v,a) for a,b in product(range(N), repeat=2)]
  Q,_=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))
  U=(Q*np.exp(1j*rng.uniform(-np.pi,np.pi,N)))@Q.conj().T
  for M in (2,3,5,8,2*N):
    powers=[np.linalg.matrix_power(U,m) for m in range(M+1)]
    ps=[np.trace(P) for P in powers]; A=sum(ps[m]*ps[M-m] for m in range(1,M))
    def D(x):
      h=[np.vdot(x,P@x) for P in powers]
      return 2*M*np.imag((sum(h[m]*h[M-m] for m in range(1,M))+h[0]*h[M])*np.conj(ps[M]))
    ds=[D(x) for x in vs]
    actual=sum(D(x+z*y)-dx-dy for (x,dx),(y,dy),z in product(zip(vs,ds),zip(vs,ds),(1,1j,-1,-1j)))/(4*N**4)
    expected=4*M/N**2*np.imag(A*np.conj(ps[M]))
    err=abs(actual-expected); worst=max(worst,err);count+=1
    if err>1e-8: raise RuntimeError((N,M,err))
    # Independently differentiate actual finite matrix product by coefficient convolution.
    x=vs[0]+1j*vs[-1]; P=np.outer(x,x.conj())
    coeff=[np.eye(N,dtype=complex),np.zeros((N,N),complex),np.zeros((N,N),complex)]
    B=[U,P@U,0.5*P@P@U]
    for _ in range(M): coeff=[sum(coeff[i]@B[j-i] for i in range(j+1)) for j in range(3)]
    got=4*np.imag(np.trace(coeff[2])*np.conj(ps[M]));err=abs(got-D(x));worst=max(worst,err);count+=1
    if err>1e-8: raise RuntimeError((N,M,err))
print(json.dumps({'checks':count,'worst_absolute_error':worst,'result':'PASS'},sort_keys=True))
