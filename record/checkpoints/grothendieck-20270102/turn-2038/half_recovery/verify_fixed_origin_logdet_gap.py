import numpy as np,math,itertools,json
rng=np.random.default_rng(20270102);err={'logdet_contrast':0.,'endpoint':0.,'gap_exact':0.,'angular_coboundary':0.};checks=0
for N in [3,5,9]:
 U=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
 theta=np.angle(np.linalg.eigvals(U)); lam=np.exp(1j*theta)
 S=np.zeros((N*N,N*N),complex)
 for i,j in itertools.product(range(N),repeat=2):S[j*N+i,i*N+j]=1
 for _ in range(12):
  origin=rng.uniform(-math.pi,math.pi);z=np.exp(-.6/N-1j*origin);v=np.exp(-1.1/N-1j*origin);w=np.exp(-.8/N-1j*origin)
  B=lambda a:a*U@np.linalg.inv(np.eye(N)-a*U)
  Z,V,W=B(z),B(v),B(w);pz,pv,pw=np.trace(Z),np.trace(V),np.trace(W)
  X=rng.normal(size=(N,2))+1j*rng.normal(size=(N,2));X/=np.linalg.norm(X,2);P=X@X.conj().T;r1=np.trace(P).real;r2=np.trace(P@P).real
  T=2/N**2*(r1*r1*np.eye(N*N)+r2*S)
  actual=2*np.imag((np.trace(T@np.kron(np.eye(N),Z)@S)+np.trace(T@np.kron(Z,Z)@S))*np.conj(pw))
  expected=4/N**2*np.imag((r2*pz*pz+r1*r1*np.trace(Z@Z)+(r1*r1+N*r2)*pz)*np.conj(pw))
  err['logdet_contrast']=max(err['logdet_contrast'],abs(actual-expected));checks+=1
  pp=lambda j:np.trace(np.linalg.matrix_power(U,j))
  for k in [1,2,5,12]:
   E=sum(z**j*pp(j) for j in range(1,k+1));F=sum(z**j*pp(j) for j in range(1-k,0));
   a=np.trace(np.linalg.matrix_power(U,k)@Z);b=np.trace(np.linalg.matrix_power(U,-k)@Z)
   err['endpoint']=max(err['endpoint'],abs(a-z**(-k)*(pz-E)),abs(b-z**k*(pz+N+F)));checks+=2
  ks=range(-12,13); aa=np.array([math.exp(-.3*k*k) for k in ks]);aa/=aa.sum()
  filtered=sum(a*np.trace(np.linalg.matrix_power(U,k)@Z)*np.trace(np.linalg.matrix_power(U,-k)@V) for k,a in zip(ks,aa))
  zz=z*lam/(1-z*lam);vv=v*lam/(1-v*lam); chi=sum(a*np.exp(1j*k*(theta[:,None]-theta[None,:])) for k,a in zip(ks,aa))
  expected2=np.sum(chi*zz[:,None]*vv[None,:]);err['gap_exact']=max(err['gap_exact'],abs(filtered-expected2));checks+=1
  e=1e-6; der=(abs(np.trace(B(z*np.exp(-1j*e))))**2-abs(np.trace(B(z*np.exp(1j*e))))**2)/(2*e)
  err['angular_coboundary']=max(err['angular_coboundary'],abs(der-2*np.imag(np.trace(Z@Z)*np.conj(pz)))/(1+abs(der)));checks+=1
assert err['logdet_contrast']<1e-9 and err['endpoint']<1e-9 and err['gap_exact']<1e-8 and err['angular_coboundary']<1e-5
print(json.dumps({'scope':'finite exact fixed-origin logdet contrast/shifted resolvent endpoints/gap Fourier and angular derivative; no actual native long-clock estimate','checks':checks,'max_errors':err},indent=2))
