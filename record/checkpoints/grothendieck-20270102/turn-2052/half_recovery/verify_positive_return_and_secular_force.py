import numpy as np,math,json
rng=np.random.default_rng(20270102);err={'overlap_identity':0.,'entry_telescope':0.,'secular_diag':0.,'secular_return':0.,'isospectral_second':0.,'weighted_overlap_bound_violation':0.};checks=0
for N in [3,5,9,21]:
 for _ in range(8):
  theta=np.sort(rng.uniform(-np.pi,np.pi,N));U=np.diag(np.exp(1j*theta));
  X=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));P=X@X.conj().T;P/=np.linalg.norm(P,2);a=np.trace(P).real/N;E=P-a*np.eye(N)
  for m in [1,3,N]:
   Um=np.linalg.matrix_power(U,m); lhs=np.trace(P@Um@P@Um.conj().T);rhs=a*a*N+np.trace(E@Um@E@Um.conj().T)
   err['overlap_identity']=max(err['overlap_identity'],abs(lhs-rhs));checks+=1
  # exact finite FUP telescope control with arbitrary positive contraction A.
  Q=np.eye(N)-.25*P;A=U@Q;G=np.eye(N)-Q@Q;ell=17
  S=sum((np.linalg.matrix_power(A,t).conj().T@G@np.linalg.matrix_power(A,t) for t in range(ell)),np.zeros_like(P));H=np.linalg.matrix_power(A,ell);rhs=np.eye(N)-H.conj().T@H
  err['entry_telescope']=max(err['entry_telescope'],np.linalg.norm(S-rhs));checks+=1
  # secular exact signs for rank-one and arbitrary broad P
  v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v)
  for R in [P,np.outer(v,v.conj())]:
   for T in [2,5,N,2*N]:
    H=sum((np.linalg.matrix_power(U,t)@R@np.linalg.matrix_power(U,-t) for t in range(T)),np.zeros_like(R));D=np.linalg.matrix_power(U,T)@R@np.linalg.matrix_power(U,-T)-R
    K=(H@D-D@H)/(2j); dd=theta[:,None]-theta[None,:]; mask=~np.eye(N,dtype=bool);kernel=np.zeros_like(dd);kernel[mask]=(1-np.cos(T*dd[mask]))/np.tan(dd[mask]/2)
    rhs=-np.sum(abs(R)**2*kernel,axis=1);err['secular_diag']=max(err['secular_diag'],np.max(abs(np.diag(K)-rhs)));checks+=1
    for M in [2,N]:
     Um=np.linalg.matrix_power(U,M);lhs=2j*np.trace(K@Um);rhs=np.trace(D@D@Um)+sum(np.trace(D@np.linalg.matrix_power(U,m)@D@np.linalg.matrix_power(U,M-m)) for m in range(1,M));err['isospectral_second']=max(err['isospectral_second'],abs(lhs-rhs));checks+=1
     if np.max(abs(R-np.outer(v,v.conj())))<1e-10:
      h=lambda m:v.conj()@np.linalg.matrix_power(U,m)@v
      z=2*sum(h(t)*h(M-t)-h(-t)*h(M+t) for t in range(1,T))+h(T)*h(M-T)-h(-T)*h(M+T)
      err['secular_return']=max(err['secular_return'],abs(np.trace(K@Um)-z/(2j)));checks+=1
  # Verify finite near/far weighted overlap bound with known T0 multiplier.
  T0=max(2,int(math.log(N)+1)); E_T=sum((np.linalg.matrix_power(U,-t)@E@np.linalg.matrix_power(U,t) for t in range(T0)),np.zeros_like(E))/T0
  ms=np.arange(1,2*N+1);w=16*np.maximum(0,1-4*abs(ms/N-1.5))**2; SN=sum((ww*np.exp(1j*m*dd) for m,ww in zip(ms,w)),np.zeros_like(dd,dtype=complex));dist=np.abs((dd+np.pi)%(2*np.pi)-np.pi);near=dist<=1/T0
  exact=abs(np.sum(abs(E)**2*SN)); bd=max(abs(SN[near]))*4*np.linalg.norm(E_T,'fro')**2 + (max(abs(SN[~near])) if np.any(~near) else 0)*np.linalg.norm(E,'fro')**2
  err['weighted_overlap_bound_violation']=max(err['weighted_overlap_bound_violation'],max(0.,exact-bd));checks+=1
assert max(err.values())<1e-8,err
print(json.dumps({'scope':'finite actual matrix overlap/telescope and exact secular sign/return/BCH derivative controls only; no native asymptotic estimate beyond analytic theorem','checks':checks,'max_errors':err},indent=2))
