import json,numpy as np
rng=np.random.default_rng(20270102);cnt={};err={}
def chk(k,e,tol=1e-9):
    cnt[k]=cnt.get(k,0)+1;err[k]=max(err.get(k,0),float(e));assert e<=tol,(k,e,tol)
for N in (3,5):
    j=np.arange(N);seed=np.exp(-np.pi*np.minimum(j,N-j)**2/N).astype(complex);seed/=np.linalg.norm(seed)
    psi=[]
    for a in range(N):
      for b in range(N):psi.append(np.exp(2j*np.pi*b*j/N)*seed[(j+a)%N])
    I=np.eye(N*N);S=np.zeros_like(I)
    for i in range(N):
      for j0 in range(N):S[j0*N+i,i*N+j0]=1
    e=I/N;s=S/N
    ys=[];weights=[];signs=[]
    for c in psi:
      for d in psi:
        v=np.kron(c,d)
        for sign in (-1,1):
          x=(v+sign*S@v)/2;p=np.vdot(x,x).real
          if p<1e-14:continue
          Y=N*np.outer(x,x.conj())/p
          ys.append(Y.ravel());weights.append(p/N**4);signs.append(sign)
          chk('exact_sample_parity',np.linalg.norm(Y@S-sign*Y,'fro'))
    w=np.array(weights);Z=np.stack(ys,axis=1);mean=Z@w
    chk('mean',np.linalg.norm(mean-e.ravel()))
    chk('probability',abs(w.sum()-1))
    chk('parity_probability',abs(w[np.array(signs)==1].sum()-(1+1/N)/2))
    P=(Z*w)@Z.conj().T
    chk('frame_upper',max(0,np.linalg.eigvalsh(P)[-1]-1))
    chk('fixed_identity',np.linalg.norm(P@e.ravel()-e.ravel()))
    chk('fixed_swap',np.linalg.norm(P@s.ravel()-s.ravel()))
    C=P-np.outer(e.ravel(),e.ravel().conj())
    d0=(s-e/N)/np.sqrt(1-N**-2)
    chk('covariance_direction',np.linalg.norm(C@d0.ravel()-d0.ravel()))
    for _ in range(10):
        theta=rng.uniform(-np.pi,np.pi,N);m,n=3,4
        A=np.kron(np.diag(np.exp(1j*m*theta)),np.diag(np.exp(1j*n*theta)))
        K=A@S
        scalar=np.vdot(e,A)*np.conj(np.vdot(e,K))
        moment=np.vdot(K.ravel(),P@A.ravel())
        cov=np.vdot(K.ravel(),C@A.ravel())
        chk('matched_orientation',abs(moment.imag))
        chk('exact_covariance_orientation',abs(cov.imag+scalar.imag))
        # Verify entire imaginary covariance comes from scalar two-dimensional span.
        V=np.stack([e.ravel(),d0.ravel()],axis=1);Proj=V@V.conj().T
        Cperp=(np.eye(N**4)-Proj)@C@(np.eye(N**4)-Proj)
        chk('complement_real',abs(np.vdot(K.ravel(),Cperp@A.ravel()).imag))
print(json.dumps({'counts':cnt,'max_error':err},sort_keys=True))
