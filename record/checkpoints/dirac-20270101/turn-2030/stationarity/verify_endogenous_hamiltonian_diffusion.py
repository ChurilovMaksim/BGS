if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import hashlib,pathlib,json,math
from collections import Counter
from fractions import Fraction
import numpy as np
p=pathlib.Path(__file__).parent
f=p/'native_endogenous_gaussian_hamiltonian_polynomial_depth_tangent_diffusion.md'
source='6f2e45f73231a2f4eebdba8ac2a0998829e0267b2e1c41fe321a2d6ca2d23293'
assert hashlib.sha256(f.read_bytes()).hexdigest()==source
rng=np.random.default_rng(180351); cnt=Counter(); err={}
def ht(a):return (a+a.conj().T)/2
def fn(a):return np.linalg.norm(a)**2
def ex(a,t):
 z,q=np.linalg.eigh(ht(a));return (q*np.exp(1j*t*z))@q.conj().T
def jj(a):
 n=len(a);out=np.zeros((n**4,n**4),complex)
 for i in range(4):
  b=[np.eye(n)]*4;b[i]=a if i<2 else -a.conj()
  out+=np.kron(np.kron(b[0],b[1]),np.kron(b[2],b[3]))
 return out
def rep(u):return np.kron(np.kron(u,u),np.kron(u.conj(),u.conj()))
def eq(a,b,k,tol=2e-8):
 e=abs(a-b);assert e<tol,(k,e);err[k]=max(err.get(k,0),e);cnt[k]+=1
for n in (2,3):
 for r in range(10):
  A=ht(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));A-=np.trace(A)/n*np.eye(n)
  B=ht(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));B-=np.trace(B)/n*np.eye(n)
  A/=np.linalg.norm(A,2);B/=np.linalg.norm(B,2)
  a=.15;u=ex(A,a);v=ex(B,.2);R=rep(u);S=rep(v)
  eA=ex(jj(A),a)
  eq(fn(R-eA),0,'exact_collective_exp')
  z=rng.normal(size=n**4)+1j*rng.normal(size=n**4);z/=np.linalg.norm(z)
  assert fn((R-np.eye(n**4))@z)<=a*a*fn(jj(A)@z)+1e-10;cnt['true_collective_Ward_exp']+=1
  # lazy symmetric law with weights 1/2 identity and 1/8 each unitary/inverse
  M=(np.eye(n**4)/2+(R+R.conj().T+S+S.conj().T)/8)
  assert min(np.linalg.eigvalsh(M))>=-1e-10
  E1=2*np.real(np.vdot(z,(np.eye(n**4)-M)@z))
  for j in (1,2,3,7,17,50):
   Ej=2*np.real(np.vdot(z,(np.eye(n**4)-np.linalg.matrix_power(M,j))@z))
   assert -1e-9<=Ej<=j*E1+1e-9;cnt['physical_lazy_defect_telescope']+=1
  # direct enumerate two independent letters, validate analytic M^2 identity
  G=[np.eye(n**4),R,R.conj().T,S,S.conj().T];w=[.5]+[.125]*4
  obs=sum(x*y*fn((g1@g2-np.eye(n**4))@z) for x,g1 in zip(w,G) for y,g2 in zip(w,G))
  eq(obs,2*np.real(np.vdot(z,(np.eye(n**4)-M@M)@z)),'two_letter_enumeration')
  # Ad physical generator on matrix space including scalar center; projection arbitrary
  H=np.kron(A,np.eye(n))-np.kron(np.eye(n),A.T)
  U=np.kron(u,u.conj());eq(fn(U-ex(H,a)),0,'adjoint_generator_exponential')
  for d in (1,n,min(5,n*n)):
   Z=rng.normal(size=(n*n,d))+1j*rng.normal(size=(n*n,d));Q,_=np.linalg.qr(Z);P=Q@Q.conj().T
   c=fn(H@P-P@H);rot=fn(U@P@U.conj().T-P)
   lam,L=np.linalg.eigh(H);P1=L.conj().T@P@L;delta=lam[:,None]-lam[None,:]
   eq(c,float(np.sum(delta**2*np.abs(P1)**2)),'spectral_generator_formula')
   eq(rot,float(np.sum(np.abs(np.exp(1j*a*delta)-1)**2*np.abs(P1)**2)),'spectral_chord_formula')
   assert rot>=.8*a*a*c-1e-9;cnt['small_angle_conversion']+=1
   eq(c,2*fn((np.eye(n*n)-P)@H@P),'grassmann_half_leakage')
   assert c/d<=16*np.linalg.norm(A,2)**2+1e-9;cnt['arbitrary_generator_tail_bound']+=1
  # exact flat seed covariance from Pauli/Weyl averaging: use complete traceless Hermitian orthonormal basis.
  hs=[]
  for i in range(n):
   x=np.zeros((n,n),complex);x[i,i]=1;x-=np.eye(n)/n;hs.append(x)
  for i in range(n):
   for k in range(i):
    x=np.zeros((n,n),complex);x[i,k]=x[k,i]=1/math.sqrt(2);hs.append(x)
    x=np.zeros((n,n),complex);x[i,k]=1j/math.sqrt(2);x[k,i]=-1j/math.sqrt(2);hs.append(x)
  hh=np.array([a.ravel() for a in hs]);ll,V=np.linalg.eigh((hh@hh.conj().T).real);C=np.sqrt(n)*((V[:,ll>1e-7].T@hh)/np.sqrt(ll[ll>1e-7,None])).reshape(n*n-1,n,n)
  d=n*n-1
  eq(fn(np.sum(C@C,axis=0)/d-np.eye(n)),0,'seed_flat_matrix_variance')
  eq(fn(np.sum((u@C@u.conj().T)@(u@C@u.conj().T),axis=0)/d-np.eye(n)),0,'conjugated_flat_matrix_variance')
  v1=rng.normal(size=n**4)+1j*rng.normal(size=n**4);v1/=np.linalg.norm(v1)
  assert sum(fn(jj(E)@v1) for E in C)/d<=16+1e-9;cnt['matrix_variance_Ward_bound']+=1
# Exact rational lazy spectral bound for all 0<=z<=1 and integer j.
for den in range(1,13):
 for num in range(den+1):
  z=Fraction(num,den)
  for j in range(1,41):
   assert 1-z**j<=j*(1-z)
   cnt['exact_lazy_power_inequality']+=1
# Adverse: without chord cap, nonzero adjoint-generator commutator can have zero exponential leakage.
H=np.diag([0,2*np.pi]);P=np.full((2,2),.5);U=ex(H,1)
assert fn(H@P-P@H)>1 and fn(U@P@U.conj().T-P)<1e-20;cnt['adverse_phase_wrap']+=1
out={'status':'PASS','source':source,'counts':dict(cnt),'max_errors':err}
print(json.dumps(out,sort_keys=True));(p/'verify_endogenous_hamiltonian_diffusion.json').write_text(json.dumps(out,sort_keys=True)+'\n')
