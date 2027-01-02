import json,numpy as np
rng=np.random.default_rng(20270102); checks=0; errs={'tensor':0.,'current':0.,'marked_current':0.}
for N in [3,5]:
 S=np.zeros((N*N,N*N),complex)
 for i in range(N):
  for j in range(N): S[j*N+i,i*N+j]=1
 W=[]
 for a in range(N):
  for b in range(N):
   w=np.zeros((N,N),complex)
   for j in range(N):w[j,(j+b)%N]=np.exp(2j*np.pi*a*(j+b/2)/N)
   W.append(w)
 U=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
 for r in [1,2,N]:
  V=rng.normal(size=(N,r))+1j*rng.normal(size=(N,r)); V/=np.linalg.norm(V,2); P=V@V.conj().T
  VS=[w@V for w in W]; PS=[v@v.conj().T for v in VS]; p=np.trace(P).real; p2=np.trace(P@P).real
  T=np.zeros((N*N,N*N),complex)
  for a in range(len(VS)):
   for b in range(len(VS)):
    for ph in [1,1j,-1,-1j]:
     Y=VS[a]+ph*VS[b]; Q=Y@Y.conj().T; T+=np.kron(Q,Q)-np.kron(PS[a],PS[a])-np.kron(PS[b],PS[b])
  T/=4*len(VS)**2
  truth=2/N**2*(p*p*np.eye(N*N)+p2*S); errs['tensor']=max(errs['tensor'],np.max(np.abs(T-truth))); checks+=1
  for M in [2,3,5,7]:
   us=[np.linalg.matrix_power(U,j) for j in range(M+1)]; ps=[np.trace(x) for x in us]; A=sum(ps[j]*ps[M-j] for j in range(1,M)); val=sum(np.trace(T@np.kron(us[j],us[M-j])@S) for j in range(M)); actual=2*M*np.imag(val*np.conj(ps[M])); ref=4*M*p2/N**2*np.imag(A*np.conj(ps[M])); errs['current']=max(errs['current'],abs(actual-ref));checks+=1
   t=ps[M]+.1+.2j; ref2=4*M/N**2*np.imag((p2*A+(M*p*p+N*p2)*ps[M])*np.conj(t)); actual2=2*M*np.imag(val*np.conj(t)); errs['marked_current']=max(errs['marked_current'],abs(ref2-actual2));checks+=1
assert max(errs.values())<1e-10
print(json.dumps({'scope':'finite exact tensor contrast high-rank positive aperture and polynomial current identities','checks':checks,'max_errors':errs},indent=2))
