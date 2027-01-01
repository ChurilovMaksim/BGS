import sys,json,hashlib,itertools,math
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
import numpy as np
from scipy.linalg import block_diag
BASE=Path(__file__).resolve().parents[2];D=BASE/'paired_rank_jan1'
C={};diag={};rng=np.random.default_rng(41394)
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
ck('frozen_source',hashlib.sha256((D/'native_sharp_jordan_subdensity_entropy.md').read_bytes()).hexdigest()=='e5bf13b8c48b18c4ffa438251068b9135c0eb46506b2b9f6c7a280d9b438ed86')
ck('exact_antecedent',hashlib.sha256((D/'native_all_subdensities_casimir_mass.md').read_bytes()).hexdigest()=='9cfff5b3bc58abadc5a6323871d7c303afee8e00102f5986e726313d01573d93')
def st(A):return A.swapaxes(-1,-2).conj()
def hs(A):return np.vdot(A,A).real
def sq(A):
 e,v=np.linalg.eigh((A+st(A))/2);return (v*np.sqrt(np.maximum(e,0)))@st(v)
def haar(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));z=np.diag(r);return q*(z/abs(z))[None,:]
def herm(n):
 A=[]
 for i in range(n):
  for j in range(i):
   E=np.zeros((n,n),complex);E[i,j]=1;A += [np.sqrt(n/2)*(E+E.T),1j*np.sqrt(n/2)*(E-E.T)]
 for i in range(1,n):A.append(np.diag(np.r_[np.ones(i),-i,np.zeros(n-i-1)]).astype(complex)*np.sqrt(n/(i*(i+1))))
 return np.array(A)
def ad(U,H):
 return np.einsum('aij,bji->ab',H,U@H@st(U)).real/U.shape[0]
def fields(Y,H):return np.einsum('ab,aij->bij',sq(Y),H)
def S(X):
 e=np.linalg.eigvalsh((X+st(X))/2);return float(-sum(t*math.log2(t) for t in e if t>1e-14))
def hbin(x):
 return -sum(t*math.log2(t) for t in (x,1-x) if t>1e-14)
# QRAC: actual conditional density matrices and entropy chain for noncommuting random symmetries.
for N in (2,3,4,5):
 for r in (4,6,8):
  for rep in range(4):
   us=[]
   for _ in range(r):
    U=haar(N);z=np.ones(N);z[:int(rng.integers(1,N))]=-1;us.append((U*z)@st(U))
   xs=np.array(list(itertools.product((0,1),repeat=r)));ys=(xs.sum(1)[:,None]-xs)%2
   B=[]
   for x in xs:
    mat=np.eye(N,dtype=complex)
    for u,b in zip(us,x):
     if b:mat=mat@u
    B.append(mat.reshape(-1)/np.sqrt(N))
   B=np.array(B)
   states=np.einsum('xa,xb->xab',B,B.conj());rho=states.mean(0)
   chi=S(rho);sum_info=0.;errors=[];pair_def=0
   A=[np.kron(u,u.conj()) for u in us]
   for i in range(r):
    rho0=states[ys[:,i]==0].mean(0);rho1=states[ys[:,i]==1].mean(0)
    info=chi-(S(rho0)+S(rho1))/2;sum_info+=info
    p=(1-np.trace(A[i]@(rho0-rho1)).real/2)/2;errors.append(p)
    ck('true_single_bit_Holevo_bound',info>=1-hbin(p)-1e-9)
    # Exact parity signed ordered projection channel with unnormalized word vectors.
    t=us[i].reshape(-1)/np.sqrt(N);z=t.copy()
    for j in reversed(range(r)):z=(z+(1 if i==j else -1)*(A[j]@z))/2
    ck('correct_ordered_projection_signed_readout',abs(np.vdot(t,z).real-(1-2*p))<1e-11)
    dsum=sum(hs(us[i]@u+u@us[i])/N for j,u in enumerate(us) if j!=i)
    ck('per_bit_actual_error_linear_sum_squared_defects',p<=dsum/4+1e-9);pair_def+=dsum/2
   ck('quantum_information_actual_independent_bits',sum_info<=chi+1e-9)
   ck('entropy_actual_memory_dimension_bound',chi<=2*math.log2(N)+1e-9)
   ck('average_binary_entropy',r*(1-hbin(np.mean(errors)))<=sum_info+1e-9)
   ck('average_reading_error_no_simultaneous_measurement',np.mean(errors)<=pair_def/(2*r)+1e-9)
   md('noncommuting_adjoint_product',hs(A[0]@A[1]-A[1]@A[0]))
# Independent finite paired joint covariance of Hermitian fields; general non-spectral subdensity.
for N in (2,3,4):
 H=herm(N);m=len(H);z=2*m
 def Jframe(X,Y):
  bs=np.einsum('uv,dvij->udij',sq(X),HB);ds=np.einsum('uv,dvij->udij',sq(Y),HB)
  j=bs[:,None]@ds[None,:]+ds[None,:]@bs[:,None]
  jt=j-np.trace(j,axis1=-2,axis2=-1)[...,None,None]/N*np.eye(N)
  coef=np.einsum('abdij,dcji->abc',jt,HB).real/N
  return j,jt,np.einsum('abc,abd->cd',coef,coef)
 HB=np.zeros((2,z,N,N),complex);HB[0,:m]=H;HB[1,m:]=H
 for rep in range(14):
  A=rng.normal(size=(z,z));Q=A@A.T;Q/=np.trace(Q);X=sq(Q)
  for scale in (1,1e-4,1e-9):
   t=rng.normal(size=(z,m));T=t@t.T;T/=np.linalg.norm(T,2);R=scale*X@T@X
   j,jt,O=Jframe(Q,R)
   full=hs(j)/N;trless=np.trace(O)
   w=np.trace(R);Dmax=0
   for f in (0,1):
    sl=slice(m*f,m*(f+1));B=fields(Q[sl,sl],H);K=np.einsum('aij,ajk->ik',B,B)
    Dmax=max(Dmax,np.linalg.norm(K,2))
   expected=4*sum(np.trace(Q[s,s]@R[s,s]) for s in (slice(0,m),slice(m,2*m)))
   ck('paired_scalar_weight_exact_not_full_joint_trace',abs(full-trless-expected)<1e-10)
   ck('paired_scalar_weight_bound',expected<=4*np.linalg.norm(Q,2)*w+1e-10)
   ck('true_traceless_covariance_cap',np.linalg.norm(O,2)<=4*Dmax*np.linalg.norm(Q,2)+1e-10)
   md('paired_scalar_false_full_joint_trace_relative',abs(expected-4*np.trace(Q@R))/max(1e-30,expected))
  g1,g2=haar(N),haar(N);U=block_diag(ad(g1,H),ad(g2,H))
  Qg=U@Q@U.T;_,_,O=Jframe(Q,Q);_,_,Og=Jframe(Qg,Qg)
  ck('joint_natural_Jordan_equivariance',hs(Og-U@O@U.T)<1e-15)
  ck('Jordan_coupled_sqrt_motion_bound',hs(sq(Og)-sq(O))<=64*Dmax*hs(sq(Qg)-X)+1e-9)
# Odd parity map loses exactly one bit, not independent; failure witness.
for r in (3,5,7,9):
 x=np.array(list(itertools.product((0,1),repeat=r)));y=(x.sum(1)[:,None]-x)%2
 ck('odd_parity_map_loses_one_bit',len(np.unique(y,axis=0))==2**(r-1))
print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':C,'diagnostics':diag},indent=2,sort_keys=True))
