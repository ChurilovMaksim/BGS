if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import pathlib,hashlib,json,numpy as np
from collections import Counter
p=pathlib.Path(__file__).parent
source='e94e42b90c105683fc1fc034c048a84588aae169ec3084473ec966c2ab6a4c24'
assert hashlib.sha256((p/'../generic_signed/out/native_common_exterior_static_contact_factor_and_exact_rank_lift.md').read_bytes()).hexdigest()==source
rng=np.random.default_rng(20270119);C=Counter();E={}
def ht(a):return (a+a.conj().T)/2
def fn(a):return np.linalg.norm(a)**2
def rt(a):
 z,q=np.linalg.eigh(ht(a));assert z.min()>1e-10
 return(q*np.sqrt(z))@q.conj().T
def eq(a,b,k,tol=3e-8):
 e=abs(a-b);assert e<=tol,(k,e);E[k]=max(E.get(k,0),e);C[k]+=1
def unitary(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def rank(a):return np.linalg.matrix_rank(a,tol=1e-7)
# Actual tensor geometry random one-body simple phases; all-equal stationary projection constructed separately.
for n in (3,4,5):
 for rep in range(10):
  U0=unitary(n);lam=np.exp(1j*rng.uniform(-2,2,n));U=(U0*lam)@U0.conj().T
  # physical vec order row-major, pair eigenvectors tensor psi_i,bar psi_i
  S=np.kron(U0,U0.conj());iP=np.arange(n)*n+np.arange(n);iQ=np.array([i for i in range(n*n) if i not in set(iP)])
  Rbasis=S[:,iQ];X=Rbasis[iQ,:].conj().T;Z=Rbasis[iP,:].conj().T;H=X.conj().T@X;D=Z.conj().T@np.linalg.inv(X.conj().T);F=np.vstack((np.eye(len(iQ)),D))
  assert rank(D)==n-1;C['pair_rank_N_minus_one']+=1
  eq(fn(D.conj().T@D-(np.linalg.inv(H)-np.eye(len(iQ)))),0,'contact_Gram')
  eq(fn(F.conj().T@F-np.linalg.inv(H)),0,'full_F_Gram')
  W={m:np.kron(np.linalg.matrix_power(U,m),np.linalg.matrix_power(U.conj(),m)) for m in (-2,-1,0,1,2,3)}
  A={m:np.eye(len(iQ))-w[np.ix_(iQ,iQ)] for m,w in W.items()}
  for m,w in W.items():
   ordered=w[np.ix_(np.r_[iQ,iP],np.r_[iQ,iP])];eq(fn(np.eye(n*n)-ordered-F@A[m]@F.conj().T),0,'static_contact_factor')
  for m,l in ((1,1),(1,-1),(2,1),(-1,-1),(0,2)):
   eq(fn(A[m+l]-A[m]-A[l]+A[m]@np.linalg.inv(H)@A[l]),0,'exterior_additive_algebra')
   seam=W[m][np.ix_(iQ,iP)]@W[l][np.ix_(iP,iQ)]
   eq(fn(seam-A[m]@(np.linalg.inv(H)-np.eye(len(iQ)))@A[l]),0,'two_contact_seam')
  for m,l,k in ((1,2,1),(-2,0,3),(3,-1,2)):
   seam=W[m][np.ix_(iQ,iP)]@W[l][np.ix_(iP,iP)]@W[k][np.ix_(iP,iQ)]
   eq(fn(seam-A[m]@D.conj().T@(np.eye(n)-D@A[l]@D.conj().T)@D@A[k]),0,'three_contact_seam')
# Low-rank raw compatible perturbations, including arbitrary aperture unitary misalignment.
for q,pdim in ((4,2),(6,3),(8,4)):
 for rep in range(12):
  D=(rng.normal(size=(pdim,q))+1j*rng.normal(size=(pdim,q)))/4
  D1=D.copy();D1[:,0]+=.2*rng.normal(size=pdim);D1=unitary(pdim)@D1
  def H_of(d):return np.linalg.inv(np.eye(q)+d.conj().T@d)
  H,H1=H_of(D),H_of(D1);h=rank(H-H1)
  assert h==rank(D.conj().T@D-D1.conj().T@D1);C['Gram_rank_identity']+=1
  z,V=np.linalg.eigh(ht(D.conj().T@D-D1.conj().T@D1));K=V[:,abs(z)<1e-8]
  # Isometry between the two Gram-matched images; direct polar solution of D_K D1_K*.
  M=(D@K)@(D1@K).conj().T;u,s,vh=np.linalg.svd(M,full_matrices=True);J=u@vh
  eq(fn((D-J@D1)@K),0,'aperture_only_alignment')
  assert rank(D-J@D1)<=h;C['defect_map_rank']+=1
  F=np.vstack((np.eye(q),D));F1=np.vstack((np.eye(q),J@D1));R=rt(H);R1=rt(H1)
  phase=rng.uniform(-2,2,q);phase1=phase.copy();phase1[0]+=.213
  I=np.eye(q+pdim)
  for m in (-2,-1,0,1,2,3):
   U=np.diag(np.exp(1j*m*phase));U1=np.diag(np.exp(1j*m*phase1))
   A=R@(np.eye(q)-U)@R;A1=R1@(np.eye(q)-U1)@R1;W=I-F@A@F.conj().T;W1=I-F1@A1@F1.conj().T
   eq(fn(W.conj().T@W-I),0,'compatible_dilation_unitarity');eq(fn(W1.conj().T@W1-I),0,'compatible_dilation_unitarity')
   assert rank(W-W1)<=rank(A-A1)+2*h;C['simultaneous_primitive_rank_lift']+=1
out={'status':'PASS','source':source,'counts':dict(C),'max_errors':E}
print(json.dumps(out,sort_keys=True));(p/'audit_static_contact_rank_lift.json').write_text(json.dumps(out,sort_keys=True)+'\n')
