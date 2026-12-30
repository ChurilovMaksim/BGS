if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np
rng=np.random.default_rng(20261230)
max_c=0.; cases=0; crossings=0
for n in [8,17,41,97]:
  for trial in range(20):
    th=np.sort(rng.uniform(-np.pi,np.pi,n))
    if trial%3==0: th[:n//4]=0 # repeated angle
    if trial%3==1: th[0]=np.pi-1e-8 # near antipodal
    alpha=0 if trial%3==1 else rng.uniform(-np.pi,np.pi)
    t=0.1/n
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); G=(z+z.conj().T)/(2*np.sqrt(n)); H=np.sqrt(t)*G
    C=np.diag(np.exp(1j*(th-alpha))); Id=np.eye(n)
    Q=np.linalg.solve(Id-1j*H/2,Id+1j*H/2)
    real_roots=np.sort(np.angle(np.linalg.eigvals(Q@C)))
    D=np.diag(2*np.tan((th-alpha)/2)); lam=np.linalg.eigvalsh(D+H)
    corridor=max(.6/n,0.2)
    hv,V=np.linalg.eigh(H); slack=0
    for phi in np.linspace(-corridor,corridor,101):
      # exact pencil form
      W=np.exp(1j*phi)*Q.conj().T
      AA=2j*np.linalg.solve(Id+W,Id-W)
      expected=(V*(2*np.tan(phi/2-np.arctan(hv/2))))@V.conj().T
      if np.linalg.norm(AA-expected,2)>1e-8: raise RuntimeError('cayley identity')
      err=np.max(np.abs(2*np.tan(phi/2-np.arctan(hv/2))-(phi-hv)))
      slack=max(slack,err)
    # sampled max should bound (scalar error increasing magnitude in phi endpoint); safety margin for large D conditioning
    slack+=1e-7
    for r in real_roots[abs(real_roots)<corridor-slack]:
      if np.min(np.abs(lam-r))>slack: raise RuntimeError(('root-to-static',n,r,slack))
      crossings+=1
    for r in lam[abs(lam)<corridor-slack]:
      if np.min(np.abs(real_roots-r))>slack: raise RuntimeError(('static-to-root',n,r,slack))
    max_c=max(max_c,slack/(corridor+np.linalg.norm(H,2))**3); cases+=1
print({'cases':cases,'local_crossings':crossings,'max_scaled_taylor_error':max_c})
