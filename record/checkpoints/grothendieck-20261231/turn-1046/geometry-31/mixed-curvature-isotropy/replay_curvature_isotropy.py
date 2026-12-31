import numpy as np,math,itertools,json
rng=np.random.default_rng(20261231);checks={};errs={};values=[]
def chk(k,e,tol=1e-10):
 e=float(abs(e));checks[k]=checks.get(k,0)+1;errs[k]=max(errs.get(k,0),e)
 if e>tol:raise AssertionError((k,e,tol))
def basis(n):
 arr=[]
 for i in range(n):
  for j in range(i+1,n):
   x=np.zeros((n,n),complex);x[i,j]=x[j,i]=1/np.sqrt(2);arr.append(x)
   x=np.zeros((n,n),complex);x[i,j]=1j/np.sqrt(2);x[j,i]=-1j/np.sqrt(2);arr.append(x)
 for k in range(1,n):
  x=np.zeros((n,n),complex);x[:k,:k]=np.eye(k)/np.sqrt(k*(k+1));x[k,k]=-k/np.sqrt(k*(k+1));arr.append(x)
 return arr
def op_leg(A,i,n):
 out=np.ones((1,1),complex)
 for j in range(4):out=np.kron(out,A if i==j else np.eye(n))
 return out
def rho(x,legs,n):
 order=list(legs)+[i for i in range(4) if i not in legs];y=x.reshape([n]*4).transpose(order).reshape(n**len(legs),-1);return y@y.conj().T
for n in (2,3,4):
 D=n*n-1;F=basis(n);A=[np.sqrt(n)*a for a in F];omega=np.eye(n).reshape(-1)/np.sqrt(n);P0=np.eye(n*n)-np.outer(omega,omega);P=np.kron(P0,P0)
 C=sum(np.outer(a.reshape(-1),a.reshape(-1).conj()) for a in A)/D;chk('isotropic_HS_covariance',np.linalg.norm(C-n/D*P0))
 S=sum(np.kron(a,a.T) for a in A)/D;chk('Bell_reshuffle',np.linalg.norm(S-(n*n/D)*np.outer(omega,omega)+np.eye(n*n)/D))
 L=[op_leg(a,0,n)-op_leg(a.T,1,n)+op_leg(a,2,n)-op_leg(a.T,3,n) for a in A]
 # crossed product of Bell pairs is an exact invariant; remove direct Bell components
 X=np.zeros([n]*4,complex)
 for i,j in itertools.product(range(n),repeat=2):X[i,j,j,i]=1/n
 X=P@X.reshape(-1);X/=np.linalg.norm(X);chk('crossed_invariant',max(np.linalg.norm(l@X) for l in L));chk('all_traceless_flags',np.linalg.norm(P@X-X))
 t=np.linalg.norm(rho(X,(0,3),n));values.append({'N':n,'crossed_purity_HS':float(t),'same_sign_purity_HS':float(np.linalg.norm(rho(X,(0,2),n)))})
 for _ in range(8):
  X=P@(rng.normal(size=n**4)+1j*rng.normal(size=n**4));X/=np.linalg.norm(X)
  exact=np.mean([np.linalg.norm(l@X)**2 for l in L]);mu=max(np.linalg.norm(rho(X,(i,),n)-np.eye(n)/n,ord='nuc') for i in range(4));aop=max(np.linalg.norm(a,2)**2 for a in A)
  cross=sum(np.linalg.norm(rho(X,pair,n)) for pair in ((0,2),(1,3),(0,3),(1,2)))
  M=n/np.sqrt(D);lower=4-8*mu*aop-2*M*cross
  assert exact+1e-10>=lower;checks['curvature_purity_lower_bound']=checks.get('curvature_purity_lower_bound',0)+1
print(json.dumps({'checks':checks,'maximum_errors':errs,'crossed_fixture':values,'scope':'finite isotropic fixture and conditional bound, NOT actual curvature covariance evidence; crossed invariant requires independent inner-gap exclusion'},indent=2,sort_keys=True))
