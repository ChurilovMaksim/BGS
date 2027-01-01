import sys,json,hashlib,math,itertools
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
import numpy as np
from scipy.linalg import block_diag,expm
BASE=Path(__file__).resolve().parents[2];D=BASE/'paired_rank_jan1';HERE=Path(__file__).resolve().parent
C={};diag={};rng=np.random.default_rng(4135042)
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
for nm,h in (('native_long_diffusion_soft_table_exclusion.md','5042ca51b5bc0e5aa2a71260735fa4e7438019ff86795e37e3da39304ca10bc9'),('native_all_weighted_soft_algebra_tangents.md','fe1b265539a87bdc36c1bb66a5cd335ffa7d6f8e40d77d592e1f1cd50b03d9d4'),('weighted_marginal_scope_addendum.md','f16044a70e6ac26d876fb13a9890ceba81160af580c1f317b5238e4553206977')):
 ck('exact_scope_binding',hashlib.sha256((D/nm).read_bytes()).hexdigest()==h)
ck('exact_raw_paired_antecedent',hashlib.sha256((HERE/'paired_antecedent_exact.md').read_bytes()).hexdigest()=='78661f3606eb60f089657ec06679a598fe76ce10945231fa61b206d7cdadc5ce')
def st(A):return A.swapaxes(-1,-2).conj()
def hs(A):return np.vdot(A,A).real
def sq(A):
 e,v=np.linalg.eigh((A+st(A))/2);return (v*np.sqrt(np.maximum(e,0)))@st(v)
def ent(A):
 e=np.linalg.eigvalsh(A);e=e[e>1e-14];return -float(e@np.log(e))
def herm(d):
 B=[]
 for i in range(d):
  for j in range(i):
   E=np.zeros((d,d),complex);E[i,j]=1;B.extend([np.sqrt(d/2)*(E+E.T),1j*np.sqrt(d/2)*(E-E.T)])
 for i in range(1,d):B.append(np.diag(np.r_[np.ones(i),-i,np.zeros(d-i-1)]).astype(complex)*np.sqrt(d/(i*(i+1))))
 return np.array(B)
def haar(d):
 Q,R=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)));z=np.diag(R);return Q*(z/abs(z))[None,:]
weights=np.array([.5,.15,.15,.10,.10])
base_hist=[]
# Exact finite physical four-slot paired generators; no independent opposite labels.
for d in (2,3):
 B=herm(d);n=len(B);I=np.eye(d);E=np.eye(d*d);dim=2*n
 J0=np.array([np.kron(X,I)-np.kron(I,X.T) for X in B])
 J=np.concatenate([np.array([np.kron(X,E) for X in J0]),np.array([np.kron(E,X) for X in J0])])
 for rep in range(4):
  pairs=[(I,I)]
  for amp in (.025,.11):
   A=B[rng.integers(n)]*amp;C0=B[rng.integers(n)]*amp
   p,q=expm(1j*A),expm(1j*C0)
   pairs.extend([(p,q),(st(p),st(q))])
  U=[];u=[];coupled=[]
  for p,q in pairs:
   U0=np.kron(np.kron(p,p.conj()),np.kron(q,q.conj()));U.append(U0)
   def ad(a):return np.einsum('aij,bji->ab',B,a@B@st(a)).real/d
   R=block_diag(ad(p),ad(q));u.append(R)
   ck('actual_joint_ad_covariance_equivariance',max(hs(U0@J[i]@st(U0)-np.einsum('a,aij->ij',R[:,i],J)) for i in range(dim))<1e-14)
  A=sum(w*M for w,M in zip(weights,U));ck('positive_lazy_collective_contraction',min(np.linalg.eigvalsh(A))>-1e-10 and max(np.linalg.eigvalsh(A))<1+1e-10)
  psi=rng.normal(size=d**4)+1j*rng.normal(size=d**4);psi/=np.linalg.norm(psi)
  e2=sum(w*hs(M@psi-psi) for w,M in zip(weights,U))
  # True positive trace-one random field covariance, component second moments directly verified.
  Z=rng.normal(size=(dim,n));X=Z@Z.T;X/=np.trace(X);X=.5*X+.5*np.eye(dim)/dim
  def row(X,j):
   D0=X[j*n:(j+1)*n,j*n:(j+1)*n];return np.einsum('ab,aij,bjk->ik',D0,B,B)
  while max(np.linalg.norm(row(X,j),2) for j in (0,1))>2:X=.5*X+.5*np.eye(dim)/dim
  ck('true_component_second_moments_bounded',max(np.linalg.norm(row(X,j),2) for j in (0,1))<=2+1e-10)
  V=J@psi;T=np.einsum('ai,bi->ab',V.conj(),V).real;KJ=np.einsum('ab,aij,bjk->ik',X,J,J)
  ck('true_additive_Ward_form_positive',min(np.linalg.eigvalsh(T))>-1e-10 and min(np.linalg.eigvalsh(KJ))>-1e-10)
  cf=2*np.linalg.norm(KJ,2);w0=np.trace(T@X).real
  XX=X.copy();hist=[]
  for l in range(25):
   dis=2*np.vdot(psi,(np.eye(d**4)-np.linalg.matrix_power(A,l))@psi).real
   ck('true_lazy_vector_linear_displacement',dis<=l*e2+1e-9)
   ward=np.trace(T@XX).real
   ck('actual_joint_Ward_diffusion_bound',ward<=2*w0+cf*l*e2+1e-8)
   ck('no_joint_covariance_cap_growth',max(np.linalg.eigvalsh(XX))<=max(np.linalg.eigvalsh(X))+1e-9)
   ck('actual_component_moments_preserved',max(np.linalg.norm(row(XX,j),2) for j in (0,1))<=2+1e-8)
   Y=sum(w*M@XX@M.T for w,M in zip(weights,u));root=sq(XX);hv=sum(w*hs(M@root@M.T-root) for w,M in zip(weights,u))
   ck('true_coupled_entropy_Hellinger_budget',hv<=6*(ent(Y)-ent(XX))+1e-8);hist.append(hv)
   p=[np.trace(XX[:n,:n]),np.trace(XX[n:,n:])];j=int(p[1]>p[0]);Q=XX[j*n:(j+1)*n,j*n:(j+1)*n]/p[j];L=[M[j*n:(j+1)*n,j*n:(j+1)*n] for M in u]
   hj=sum(w*hs(M@sq(Q)@M.T-sq(Q)) for w,M in zip(weights,L))
   ck('true_marginal_Hellinger_compression',hj<=2*hv/p[j]+1e-8)
   for a in (0,.001,.1):
    Qt=block_diag(np.array([[a]]),(1-a)*Q);hh=sum(w*hs(block_diag(np.eye(1),M)@sq(Qt)@block_diag(np.eye(1),M).T-sq(Qt)) for w,M in zip(weights,L))
    ck('exact_traceless_scalar_addition_Hellinger_scaling',abs(hh-(1-a)*hj)<1e-8)
   XX=Y
  # Enumerate actual SAME paired words exactly for two steps, compare to power law and covariance.
  two=sum(weights[i]*weights[j]*u[j]@u[i]@X@u[i].T@u[j].T for i,j in itertools.product(range(5),repeat=2))
  direct=sum(weights[i]*weights[j]*hs(U[j]@U[i]@psi-psi) for i,j in itertools.product(range(5),repeat=2))
  one=sum(w*M@X@M.T for w,M in zip(weights,u))
  ck('literal_same_word_joint_covariance_not_independent',np.max(abs(two-sum(w*M@one@M.T for w,M in zip(weights,u))))<1e-9)
  ck('literal_word_displacement_collective_power',abs(direct-2*np.vdot(psi,(np.eye(d**4)-A@A)@psi).real)<1e-9)
  base_hist.append(hist)
av=np.mean(base_hist,axis=0);j=int(np.argmin(av));ck('one_common_average_time_not_per_base',av[j]<=6*np.log(2*8)/25+1e-9)
# Actual non-coordinate aligned K image under compression, rank and strong capture.
for n in (4,7,10):
 for rk in (1,2,3):
  for _ in range(12):
   W=haar(2*n)[:,:rk];P=W@st(W);a=rng.uniform(0,.01)
   H=haar(rk);S=H@np.diag(np.r_[1,np.ones(rk-1)*.2])@st(H);S/=np.trace(S).real
   Q=(1-a)*W@S@st(W)+a*np.eye(2*n)/(2*n);miss=np.trace((np.eye(2*n)-P)@Q).real
   p=[np.trace(Q[:n,:n]).real,np.trace(Q[n:,n:]).real];ix=int(p[1]>p[0]);w=W[ix*n:(ix+1)*n,:];y,e,z=np.linalg.svd(w,full_matrices=False);rr=sum(e>1e-10);Pk=y[:,:rr]@st(y[:,:rr]);m=Q[ix*n:(ix+1)*n,ix*n:(ix+1)*n]/p[ix]
   ck('strong_capture_largest_marginal_actual_projected_image',p[ix]>=.5-1e-12 and rr<=rk and np.trace((np.eye(n)-Pk)@m).real<=miss/p[ix]+1e-10)
   ck('actual_normalized_marginal_op_cap',max(np.linalg.eigvalsh(m))<=max(np.linalg.eigvalsh(Q))/p[ix]+1e-10)
# Fixed exponent ordering arithmetic, never tune after postselected table.
for e in range(9,65):
 for th in range(1,max(2,e//8+1)):
  if th<e/8:ck('strict_exponent_separation_subtract_Hellinger',2*th<e/2 and 3*th<e)
print(json.dumps({'status':'PASS','scope':'Independent finite actual coupled four-slot Ward/entropy covariance and strong marginal selection, conditional native hypothesis not asserted.','counts':C,'total':sum(C.values()),'diagnostics':diag},sort_keys=True,indent=2))
