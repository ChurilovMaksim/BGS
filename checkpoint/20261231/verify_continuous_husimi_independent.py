import numpy as np
recs=[]
for N in (3,5,9,17,41):
 J=np.arange(N)/N;M=12*N+1;qgrid=np.arange(128)/128;pgrid=np.arange(M)/M;cov=np.zeros((N,N),complex);errnorm=0.
 for q in qgrid:
  s=J[None,:]-q-np.arange(-4,5)[:,None];g=(2/N)**.25*np.sum(np.exp(-np.pi*N*s*s)[None,:,:]*np.exp(2j*np.pi*N*pgrid[:,None,None]*s[None,:,:]),axis=1)
  cov+=g.T@g.conj()/M/len(qgrid);errnorm=max(errnorm,float(np.max(np.abs(np.sum(np.abs(g)**2,axis=1)-1))))
 err=float(np.max(np.abs(N*cov-np.eye(N))));assert err<2e-12;recs.append((N,err,errnorm));
print(recs,'scope finite numerical continuous periodized Gaussian POVM quadrature (not a proof of native graph capture)')
