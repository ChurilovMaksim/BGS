import numpy as np,itertools,json
rng=np.random.default_rng(20270101)
out=[]
for n in (3,5,7,9,41):
  # Pair orbit projection sparse via deterministic classes; apply S to every class.
  cls=np.array([min((i+j)%n,(-i-j)%n) for i in range(n) for j in range(n)])
  groups=[np.flatnonzero(cls==k) for k in range((n+1)//2)]
  for g in groups:
    assert len(g) in (n,2*n)
    gg=np.array([(int(idx)%n)*n+(int(idx)//n) for idx in g]); assert set(g)==set(gg)
    assert all(np.sum(g//n==i)==len(g)//n for i in range(n))
  max_diag=0.; max_all=0.; diag_err=0.
  ks=np.arange(n)
  for _ in range(12):
    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); X-=np.trace(X)/n*np.eye(n); X/=np.linalg.norm(X)
    Y=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); Y-=np.trace(Y)/n*np.eye(n); Y/=np.linalg.norm(Y)
    xd=np.diag(X); yd=np.diag(Y); xh=np.fft.fft(xd)/np.sqrt(n); yh=np.fft.fft(yd)/np.sqrt(n)
    vdiag=0.5*sum(abs(xh[k])**2*(abs(yh[k])**2+abs(yh[(-k)%n])**2) for k in range(1,n))
    vdirect=0.; voff=0.; xo=np.abs(X)**2; np.fill_diagonal(xo,0.)
    for eps in [-1,1]:
      for s in range(n):
        idx=(eps*ks+s)%n
        vdirect+=abs(np.vdot(yd[idx],xd))**2/(2*n)
        voff+=np.sum(xo*np.abs(Y[np.ix_(idx,idx)])**2)/(2*n)
    diag_err=max(diag_err,abs(vdiag-vdirect)); assert abs(vdiag-vdirect)<1e-12
    assert vdiag<=0.5*np.linalg.norm(xd)**2*np.linalg.norm(yd)**2+1e-12
    assert voff<=np.sum(xo)*np.sum(np.abs(Y-np.diag(yd))**2)/n+1e-12
    assert vdiag+voff<=0.5+1e-12
    max_diag=max(max_diag,float(vdiag)); max_all=max(max_all,float(vdiag+voff))
  # sharp lower bound: Fourier mode k=1 yields e^{i phase} if eps=+1 and zero otherwise.
  eta=np.exp(2j*np.pi*ks/n)/np.sqrt(n)
  spike=np.mean([abs(np.vdot(eta[(eps*ks+s)%n],eta))**2 for eps in [-1,1] for s in range(n)])
  assert abs(spike-0.5)<1e-12
  out.append(dict(N=n,signed_rank=len(groups)-1,max_diagonal_variance=max_diag,max_full_variance=max_all,variance_identity_error=diag_err,attained_variance=spike))
print(json.dumps(dict(status='PASS',cases=out),sort_keys=True,indent=2))
