import json,numpy as np
rng=np.random.default_rng(20270102);cnt={};err={}
def chk(k,e,tol=1e-8):
    cnt[k]=cnt.get(k,0)+1;err[k]=max(err.get(k,0),float(e));assert e<=tol,(k,e,tol)
for N in (5,9,17,41):
  theta=np.sort(rng.uniform(-np.pi,np.pi,N));z=np.exp(1j*theta)
  p=lambda m:np.sum(z**m)
  dtheta=theta[:,None]-theta[None,:]
  np.fill_diagonal(dtheta,np.pi)
  force=np.sum(1/np.tan(dtheta/2),axis=1)
  for M in (N//2+2,N,2*N+1):
    m=np.arange(1,M);seq=np.array([p(int(j))*p(M-int(j)) for j in m])
    alpha=2*np.pi*np.arange(M)/M
    A=np.exp(-1j*alpha[:,None]*m)@seq
    rhs=(M-N)*p(M)-1j*np.sum(z**M*force)
    chk('unweighted_force',abs(A[0]-rhs))
    chk('DFT_conservation',abs(A.mean()))
    chk('DFT_symmetry',np.max(abs(A-A[(-np.arange(M))%M])))
    for r in range(M):
      t=np.exp(-1j*alpha[r])*z[:,None]/z[None,:]
      v=np.zeros_like(t);mask=abs(1-t)>1e-9
      num=np.broadcast_to(z[None,:]**M-z[:,None]**M,t.shape)
      v[mask]=num[mask]/(1-t[mask])
      v[~mask]=(M*np.broadcast_to(z[None,:]**M,t.shape))[~mask]
      chk('all_shift_geometric',abs(A[r]+N*p(M)-v.sum()))
    for delta in (.15,.4,1.3):
      phase=.37;k=np.arange(-int(np.ceil(12/delta)),int(np.ceil(12/delta))+1)
      psi=np.exp(1j*(alpha[:,None]-phase)*k)@np.exp(-delta**2*k*k)
      coeff=np.array([np.sum(np.exp(-delta**2*k[k%M==j%M]**2-1j*phase*k[k%M==j%M])) for j in m])
      chk('finite_heat_DFT',abs(np.dot(psi,A)/M-np.dot(coeff,seq)))
      bound=4*np.exp(-.5*delta**2*np.minimum(m,M-m)**2)
      if delta*M>=3:chk('heat_alias_bound',max(0,np.max(abs(coeff)-bound)))
print(json.dumps({'counts':cnt,'max_error':err},sort_keys=True))
