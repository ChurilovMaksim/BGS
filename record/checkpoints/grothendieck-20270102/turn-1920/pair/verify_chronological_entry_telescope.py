import numpy as np, json
rng=np.random.default_rng(1521)
count={'direct_entry':0,'aligned':0,'ordered_target':0,'compressed_recurrence':0,'compressed_telescope':0,'long_gap':0}
errmax=0.0
def check(a,b,key,tol=2e-9):
 global errmax
 err=np.linalg.norm(a-b)
 errmax=max(errmax,float(err))
 if err>tol:raise ValueError((key,err))
 count[key]+=1
def power(A,k):return np.linalg.matrix_power(A,k)
for n in (3,5,7):
 for rep in range(10):
  U,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
  V,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
  Q=V@np.diag(rng.uniform(.1,.8,n))@V.conj().T
  G=np.eye(n)-Q;ell=6
  B=[power(U@Q,a)@power(U,-a) for a in range(ell+1)]
  E=[G@B[a] for a in range(ell)]
  for a in range(ell):
   check(E[a],B[a]-power(U,-1)@B[a+1]@U,'direct_entry')
  check(sum((power(U,-a)@E[a]@power(U,a) for a in range(ell))),np.eye(n)-power(U,-ell)@B[ell]@power(U,ell),'aligned')
  for a in range(ell):
   for b in range(ell):
    m,n0=20,23;t1,t2=3,7;d=m+b-a+t2-t1;e=m+n0-d
    left=np.trace(E[b]@power(U,d)@E[a]@power(U,e))
    word=np.trace(G@power(U@Q,b)@power(U,d-b)@G@power(U@Q,a)@power(U,e-a))
    aligned=np.trace(power(U,-b-t2)@E[b]@power(U,b+t2)@power(U,m)@power(U,-a-t1)@E[a]@power(U,a+t1)@power(U,n0))
    check(np.array([left, left]),np.array([word,aligned]),'ordered_target')
  # exact finite band compression with coupled marked transfer.
  r=n+2;P=np.eye(r)[:,:n];T=np.zeros((r,r),complex);T[:n,:n]=U;T[n:,n:]=np.array([[.15,.01],[0,.2]])
  D=.15*(rng.normal(size=(r,r))+1j*rng.normal(size=(r,r)))/np.sqrt(r)
  Dc=[P.conj().T@power(D,a)@P for a in range(ell+1)]
  C=[P.conj().T@(T-D)@power(D,a)@P for a in range(ell)]
  Ec=[C[a]@power(U,-a-1) for a in range(ell)]
  for a in range(ell):
   check(C[a],U@Dc[a]-Dc[a+1],'compressed_recurrence')
  check(sum((power(U,-a)@Ec[a]@power(U,a) for a in range(ell))),np.eye(n)-power(U,1-ell)@Dc[ell]@power(U,-1),'compressed_telescope')
  for a,b in [(0,0),(2,3),(5,1)]:
   d,e=40,45
   val=np.trace((T-D)@power(D,b)@power(T,d-b-1)@(T-D)@power(D,a)@power(T,e-a-1))
   comp=np.trace(Ec[b]@power(U,d)@Ec[a]@power(U,e))
   check(np.array([val]),np.array([comp]),'long_gap')
print(json.dumps({'counts':count,'max_error':round(errmax,13)},sort_keys=True))
