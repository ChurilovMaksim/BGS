import numpy as np
rng=np.random.default_rng(413)
max_mu=0;max_frame=0;cases=0
for N in [3,5,7,9]:
  # Raw periodic Weyl basis; unit phase cocycles and conjugation weights computed exactly
  # from finite matrices. Ordinary sign convention changes only these unit phase factors.
  om=np.exp(2j*np.pi/N); W=[]
  for a in range(N):
    for b in range(N):
      A=np.zeros((N,N),complex)
      for j in range(N):A[(j+a)%N,j]=om**(b*j)
      W.append(A)
  W=np.array(W)
  V=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
  P=(V*rng.uniform(.25,.95,N))@V.conj().T;a=np.trace(P).real/N
  ph=np.array([np.trace(A.conj().T@P)/N for A in W])
  U=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
  for _ in range(10):
    k=int(rng.integers(N*N));m=int(rng.integers(-20,21));Um=np.linalg.matrix_power(U,m)
    A=W[k]@Um; l0=((-(k//N))%N)*N+((-(k%N))%N)
    coeff=np.array([ph[l]/a*np.trace(W[l]@A)/N for l in range(N*N)])
    means=[];leaks=[]
    for c in range(N*N):
      chi=np.array([np.trace(B.conj().T@W[c]@B@W[c].conj().T)/N for B in W])
      mu=np.trace(W[c]@P@W[c].conj().T@A)/(a*N)
      dl=coeff[l0]*chi[l0];means.append(mu);leaks.append(dl)
      assert abs(mu-np.dot(coeff,chi))<1e-12
    actual=np.mean(np.abs(np.array(means)-np.array(leaks))**2)
    algebra=np.sum(np.delete(np.abs(coeff)**2,l0))
    max_mu=max(max_mu,abs(actual-algebra))
    v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v)
    n=int(rng.integers(-20,21));Un=np.linalg.matrix_power(U,n)
    qm=np.array([np.vdot(v,B@Um@v) for B in W]);qn=np.array([np.vdot(v,B@Un@v) for B in W])
    check=np.dot(qm,qn.conj())/N;ex=np.vdot(v,np.linalg.matrix_power(U,m-n)@v)
    max_frame=max(max_frame,abs(check-ex));cases+=1
assert max_mu<1e-12 and max_frame<1e-12
print(dict(cases=cases,max_center_variance_identity_error=max_mu,max_frame_gram_error=max_frame))
