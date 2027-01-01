import itertools,json,numpy as np
rng=np.random.default_rng(216)
mx=0.; cases=0; invalid=0
for N in (3,4,5):
 for reps in (2,3):
  # Three union-of-ONB frame designs, including basis-aligned U adverse.
  frame=np.concatenate([np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0] for _ in range(reps)],axis=1)
  for U in (np.eye(N), np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]):
   a=np.mean(abs(np.sum(frame.conj()*(U@frame),axis=0))**2)
   for k in range(1,N):
    z=t=d=s2=0.; pal=np.zeros((N,N),complex); p0=np.outer(frame[:,0],frame[:,0].conj()); marginal=0.
    for X in itertools.combinations(range(frame.shape[1]),k):
     G=frame[:,X]; w=max(0.,np.linalg.det(G.conj().T@G).real)
     if w<1e-14: invalid+=1; continue
     V=np.linalg.qr(G,mode='reduced')[0]; P=V@V.conj().T; Q=np.eye(N)-P; S=G@G.conj().T
     W=np.linalg.eigh(Q)[1][:,-(N-k):]
     B=np.linalg.det(V.conj().T@U@V); C=np.linalg.det(W.conj().T@U@W)
     D=np.trace(Q@U@P@U.conj().T).real
     assert abs(B-np.linalg.det(U)*C.conjugate())<1e-10
     assert abs(B)**2<=np.exp(-D)+1e-12
     z+=w; d+=w*D; t+=w*np.trace(Q@U@S@U.conj().T).real; s2+=w*np.trace(S@S).real
     if 0 in X: pal+=w*P; marginal+=w
    pal/=marginal
    e=max(abs(z-(reps**k)*__import__('math').comb(N,k)),abs(t/z-k*(N-k)/(N-1)*(1-a)),np.max(abs(pal-p0-(k-1)/(N-1)*(np.eye(N)-p0))))
    assert e<1e-8
    assert s2/z<=k+k*(k-1)/(N-1)+1e-10
    lower=k*(N-k)**2*(1-a)**2/((N-1)*(N+k-2))
    assert d/z>=lower-1e-10
    mx=max(mx,float(e)); cases+=1
out=dict(cases=cases,rank_deficient_skipped=invalid,max_exact_error=mx,pass_all=True)
print(json.dumps(out,indent=2));open(__file__.replace('.py','.json'),'w').write(json.dumps(out,indent=2)+'\n')
