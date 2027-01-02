import numpy as np,json
rng=np.random.default_rng(20270102+1837)
counts={'periodic_convolution':0,'exact_identity_calibration':0,'annular_positive':0,'compressed_defect':0}
err={'gaussian':0.,'identity':0.,'defect':0.}
for N in (21,41,81,161):
 x=np.arange(-(N//2),N//2+1)
 def K(s):
  z=sum(np.exp(-np.pi*(x+b*N)**2/(s*N)) for b in range(-4,5))
  return np.outer(z,z)
 K1=K(1)
 # Can model a positive exponentially small overlap change, independent of exact coherent proof.
 Kpert=K1.copy()
 Kpert+=1e-14*np.exp(-np.pi*(np.add.outer(x*x,x*x))/N)
 vals=[]
 for s in (.5,2.0):
  a=K(s)
  # circular convolution with centered indexing; all arrays positive.
  lam=np.fft.fftshift(np.fft.ifft2(np.fft.fft2(np.fft.ifftshift(a))*np.fft.fft2(np.fft.ifftshift(Kpert))).real)/N
  rhs=s/(s+1)*K(s+1)
  er=np.max(abs(lam-rhs))
  if er>2e-6:raise RuntimeError(('gaussian convolution',N,s,er))
  err['gaussian']=max(err['gaussian'],float(er));counts['periodic_convolution']+=N*N
  vals.append(lam/lam[N//2,N//2])
 D=vals[1]-vals[0]
 if abs(D[N//2,N//2])>1e-15:raise RuntimeError('identity not exact')
 counts['exact_identity_calibration']+=1
 r=np.sqrt(np.add.outer(x*x,x*x)/N);mask=(r>=.4)&(r<=1.5)
 if np.min(D[mask])<.05:raise RuntimeError(('annular',N,np.min(D[mask])))
 counts['annular_positive']+=int(mask.sum())
# Finite operator compression drift, exact invariant e0 and at least one other vector.
for n in (3,5,10,19):
 for j in range(10):
  # Q diagonal in synthetic invariant basis; first 2 entries exact 1
  theta=rng.random(n);theta[:2]=0.;Q=np.diag(np.exp(2j*np.pi*theta))
  Pi=np.diag([1,1]+[0]*(n-2))
  M=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));B=M@M.conj().T
  B[0,:]=0;B[:,0]=0
  W=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));E=(W+W.conj().T)/n**2
  C=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));C=C@C.conj().T
  A_trans=C-B+E;D=Q.conj().T@C@Q-A_trans
  e=np.linalg.norm(Pi@D@Pi-Pi@(B-E)@Pi)
  if e>1e-10:raise RuntimeError('defect algebra')
  err['defect']=max(err['defect'],float(e));counts['compressed_defect']+=1
print(json.dumps({'counts':counts,'max_error':err},sort_keys=True))
