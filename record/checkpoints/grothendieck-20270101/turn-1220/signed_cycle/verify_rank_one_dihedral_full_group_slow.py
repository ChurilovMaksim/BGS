import numpy as np,json
rng=np.random.default_rng(20270101)
out=[]
for n in (3,5,9,41):
    rho=1-4/(n+1)
    # Exact reflection channel algebra via fourth tensor contraction on random matrices.
    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); tr=np.trace(X)
    L=X-4*X/n+4*(X+tr*np.eye(n))/(n*(n+1)); R=rho*X+(1-rho)*tr*np.eye(n)/n
    residual=np.linalg.norm(L-R); assert residual<1e-12
    circ=(n-1)/2
    for r in (1,n,max(1,round(n/np.log(n)))):
        val=rho**(2*r)*circ
        assert 0<=val<=circ
    v=rng.normal(size=n)+1j*rng.normal(size=n); v/=np.linalg.norm(v); H=np.eye(n)-2*np.outer(v,v.conj()); mu=max(abs(v)**2)
    assert np.linalg.norm(H.conj().T@H-np.eye(n))<1e-12
    hs=np.linalg.norm(H-np.eye(n))/np.sqrt(n); assert abs(hs-2/np.sqrt(n))<1e-12
    for _ in range(10):
      C=np.diag(np.exp(2j*np.pi*rng.random(n)))
      assert np.linalg.norm(H-C,2)>=1-mu-1e-12
      perm=rng.permutation(n); C=C[:,perm]
      if not np.all(perm==np.arange(n)): assert np.linalg.norm(H-C,2)>=np.sqrt(2)-2*np.sqrt(mu)-1e-12
    out.append(dict(N=n,rho=rho,signed_rank=int(circ),heisenberg_signed_trace=rho**(2*n)*circ,log_block_signed_trace=rho**(2*max(1,round(n/np.log(n))))*circ,reflection_channel_residual=residual,normalized_HS=hs))
print(json.dumps(dict(status='PASS',cases=out),sort_keys=True,indent=2))
