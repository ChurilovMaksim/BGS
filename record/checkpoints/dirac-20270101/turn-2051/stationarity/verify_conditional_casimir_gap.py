if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
import numpy as np
import hashlib,pathlib,json,math
p=pathlib.Path(__file__).parent
source='026a8f9c30447bef3f369331c4321a10fdc9dcfb9b78a57020d2ca37a9725c64'
assert hashlib.sha256((p/'native_growing_lie_covariance_conditional_casimir_gap_exclusion.md').read_bytes()).hexdigest()==source
rng=np.random.default_rng(20270101);C=Counter();E={}
def ht(a):return (a+a.conj().T)/2
def fn(a):return np.linalg.norm(a)**2
def eq(a,b,k,tol=3e-8):
 e=abs(a-b);assert e<=tol,(k,e);E[k]=max(E.get(k,0),e);C[k]+=1
def unitary(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def basis(n):
 hs=[]
 for i in range(n):
  x=np.zeros((n,n),complex);x[i,i]=1;x-=np.eye(n)/n;hs.append(x)
 for i in range(n):
  for j in range(i):
   x=np.zeros((n,n),complex);x[i,j]=x[j,i]=1/np.sqrt(2);hs.append(x)
   x=np.zeros((n,n),complex);x[i,j]=1j/np.sqrt(2);x[j,i]=-1j/np.sqrt(2);hs.append(x)
 f=np.array([v.ravel() for v in hs]);z,q=np.linalg.eigh((f@f.conj().T).real)
 b=(q[:,z>1e-8].T@f)/np.sqrt(z[z>1e-8,None]);return np.sqrt(n)*b.reshape(n*n-1,n,n)
for n in (2,3,4,5):
 A=basis(n);d=n*n-1;V=A.reshape(d,-1).T/np.sqrt(n)
 H=[V.conj().T@(np.kron(a,np.eye(n))-np.kron(np.eye(n),a.T))@V for a in A]
 # Actual exact physical one-copy Casimir equals 2n² on traceless space.
 eq(fn(sum(h@h for h in H)-2*n*n*np.eye(d)),0,'physical_adjoint_Casimir')
 # Full operator-space Casimir numerical spectrum verifies lower beyond scalar for small d.
 La=np.zeros((d*d,d*d),complex)
 for h in H:
  W=np.kron(h,np.eye(d))-np.kron(np.eye(d),h.T);La+=W@W
 eig=np.linalg.eigvalsh(ht(La));assert abs(eig[0])<1e-7 and eig[1]>=2*d/np.pi**2-1e-8;C['full_Casimir_spectral_gap']+=1
 for rep in range(10):
  Q=ht(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)));Q-=np.trace(Q)/d*np.eye(d)
  b=sum(fn(h@Q-Q@h) for h in H)
  assert b>=2*d/np.pi**2*fn(Q)-1e-8;C['full_Casimir_Rayleigh']+=1
  R=unitary(n);z=rng.uniform(-np.pi,np.pi,n);z-=np.mean(z);A0=(R*z)@R.conj().T
  U=(R*np.exp(1j*z))@R.conj().T
  h=V.conj().T@(np.kron(A0,np.eye(n))-np.kron(np.eye(n),A0.T))@V
  Uadj=V.conj().T@np.kron(U,U.conj())@V
  assert fn(Uadj@Q@Uadj.conj().T-Q)<=fn(h@Q-Q@h)+1e-8;C['Duhamel_derivative_bound']+=1
  # Isotropic Haar log quadratic covariance comparisons with a finite conjugation average of all Weyl axes? Instead exact scalar norm bound.
  assert np.linalg.norm(A0)**2/n<=np.pi**2+1e-8;C['centered_log_trace_norm']+=1
  Y=ht(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)));Y=Y@Y.conj().T+.2*np.eye(d);Y/=np.trace(Y).real
  l=np.linalg.eigvalsh(Y).min();
  gram=np.array([[np.vdot(h0@Q-Q@h0,h1@Q-Q@h1) for h1 in H] for h0 in H]).real
  # Restrict to real covariance form: make a PSD real symmetric if Y complex
  Y=Y.real;l=np.linalg.eigvalsh(Y).min()
  lhs=np.trace(Y@gram).real
  assert lhs>=l*b-1e-8;C['covariance_ellipticity_Dirichlet']+=1
  assert lhs>=l*2*d/np.pi**2*fn(Q)-1e-8;C['ellipticity_Casimir_gap']+=1
  # Scalar overlap small witness bound for arbitrary rank projection and density.
  R=unitary(d);p1=R[:,:max(1,d//3)]@R[:,:max(1,d//3)].conj().T
  M=ht(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)));M=M@M.conj().T;M/=np.trace(M).real
  z,q=np.linalg.eigh(M);root=(q*np.sqrt(np.maximum(z,0)))@q.conj().T
  bound=np.sqrt(np.trace(p1).real/d)+np.sqrt(np.trace((np.eye(d)-p1)@M).real)
  assert np.trace(root).real/np.sqrt(d)<=bound+1e-9;C['scalar_overlap_bound']+=1
out={'status':'PASS','source':source,'counts':dict(C),'max_errors':E}
print(json.dumps(out,sort_keys=True));(p/'verify_conditional_casimir_gap.json').write_text(json.dumps(out,sort_keys=True)+'\n')
