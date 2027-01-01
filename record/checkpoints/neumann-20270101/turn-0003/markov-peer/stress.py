import sys,json,hashlib,math,itertools
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
import numpy as np
from scipy.linalg import expm
BASE=Path(__file__).resolve().parents[2];D=BASE/'paired_rank_jan1'
C={};diag={};rng=np.random.default_rng(41358)
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
ck('frozen_source',hashlib.sha256((D/'table_free_duality_and_markov_projection.md').read_bytes()).hexdigest()=='58bed6437ea73aeb3cd500eb7cd066fee13276f4a502b69855e9cd235a5533e3')
def hs(A):return np.vdot(A,A).real
def star(A):return A.swapaxes(-1,-2).conj()
def R(A):
 e,v=np.linalg.eigh((A+star(A))/2);return (v*np.sqrt(np.maximum(e,0)))@star(v)
def herm(n):
 A=[np.eye(n,dtype=complex)]
 for i in range(n):
  for j in range(i):
   E=np.zeros((n,n),complex);E[i,j]=1;A += [np.sqrt(n/2)*(E+E.T),1j*np.sqrt(n/2)*(E-E.T)]
 for i in range(1,n):A.append(np.diag(np.r_[np.ones(i),-i,np.zeros(n-i-1)]).astype(complex)*np.sqrt(n/(i*(i+1))))
 return np.array(A)
def pert(X,noise):
 N=X.shape[-1];Y=X[1:].copy()
 for j in range(len(Y)):
  Z=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));Y[j]+=noise*(Z+star(Z))/(2*np.sqrt(N));Y[j]-=np.trace(Y[j]).real/N*np.eye(N)
 ev,v=np.linalg.eigh(np.einsum('aij,bji->ab',Y,Y).real/N)
 return np.concatenate((np.eye(N)[None],np.einsum('ij,jab->iab',(v*ev**-.5)@v.T,Y)))
def evaluate(B,full=True):
 N=B.shape[-1];n=len(B);dim=N*N;I=np.eye(dim);e=B.reshape(n,dim).T/np.sqrt(N);P=e@star(e)
 K=np.einsum('aij,ajk->ik',B,B)/n;H=K-np.eye(N);k=np.linalg.norm(K,2);t=hs(H)/N;s=dim/n
 prod=B[:,None]@B[None,:];T=prod.reshape(n*n,dim).T/(n*np.sqrt(N));M=T@star(T);G=star(T)@T
 eps=np.trace((I-P)@M).real;beta=2*eps+k*t
 E=sum(np.kron(X,X.conj()) for X in B)/n
 LK=np.kron(K,np.eye(N));RK=np.kron(np.eye(N),K.T);L=(LK+RK)/2-E
 ck('exact_matrix_product_covariance_trace',abs(np.trace(M).real-(1+t))<2e-10)
 ck('ordered_product_covariance_positive_left',min(np.linalg.eigvalsh(LK/n-M))>-2e-9)
 ck('ordered_product_covariance_positive_right',min(np.linalg.eigvalsh(RK/n-M))>-2e-9)
 ck('exact_nonflat_cancellation_and_Frobenius',n*hs(M-P/n)<=beta+2e-8)
 EH=sum(X@H@X for X in B)/n;EK=sum(X@K@X for X in B)/n
 ck('exact_row_product_variance',np.max(abs((prod.reshape(n*n,N,N)@star(prod.reshape(n*n,N,N))).mean(axis=0)-EK))<1e-9)
 ck('first_order_nonflat_terms_cancel_exactly',abs(np.trace(K@EK).real/N-2*np.trace(P@M).real+1-(2*eps+np.trace(H@EH).real/N))<2e-9)
 ck('exact_reshuffle_cubic_superoperator_trace',abs(np.trace(E).real-s)<2e-9 and abs(np.trace(E@E).real-s)<2e-9 and abs(np.trace(E@E@E).real-s*(1+t-eps))<2e-8)
 ck('exact_idempotence_defect_and_L_energy',hs(E@E-E)/s<=beta+2e-8 and abs(np.trace(E@E@L).real/s-eps)<2e-8)
 ck('physical_Dirichlet_positive_nonflat',min(np.linalg.eigvalsh(L))>-2e-9 and np.linalg.norm(L,2)<=2*k+1e-8)
 # Direct full normalized Hermitian basis for row of actual E^2 positive superoperator and dual.
 HH=herm(N);vec=HH.reshape(dim,dim).T/np.sqrt(N)
 EX=np.einsum('aij,...jk,akl->...il',B,HH,B)/n # E(D), sum over full basis
 ck('row_positive_superoperator_E2_sK',np.max(abs(np.sum(EX@star(EX),axis=0)-s*K))<2e-8)
 ev,U=np.linalg.eigh((star(vec)@E@vec).real);keep=ev>=.5;PW=(vec@U[:,keep])@star(vec@U[:,keep]);m=sum(keep)
 ck('Hermite_rank_rounding_nonflat',abs(m/s-1)<=12*beta+2e-8 and hs(PW-E)/s<=4*beta+2e-8)
 if m:
  W=(vec@U[:,keep]).T.reshape(m,N,N)*np.sqrt(N);KW=np.einsum('aij,ajk->ik',W,W)/m
  ck('dual_commutant_row_bound',min(np.linalg.eigvalsh(4*s/m*K-KW))>-3e-8)
  cm=B[:,None]@W[None,:]-W[None,:]@B[:,None]
  ck('independent_opposite_commutator_bound',hs(cm)/(N*n*m)<=8*s*eps/m+2e-8)
  ww=W[:,None]@W[None,:];wv=ww.reshape(m*m,dim).T/np.sqrt(N);cl=hs((I-PW)@wv)/(m*m)
  if beta<.05:ck('dual_algebra_closure_sq_error',cl<=500*k*k*(eps+t)+1e-8)
 # True local q and spectral p; direct intrinsic rank and marginal estimates.
 q=n*G;la,V=np.linalg.eigh(q);hi=la>=.5;p=V[:,hi]@star(V[:,hi]);rp=sum(hi)
 ck('q_rank_intrinsic_threshold',abs(rp-n)<=4*n*beta+2e-8)
 low=sum(np.maximum(la[~hi],0));weight=sum(((1-la[hi])**2)/la[hi])+low
 ck('weighted_p_q_inverse_defect',weight<=20*n*beta+2e-8)
 def reductions(Y):
  T=Y.reshape(n,n,n,n);return np.trace(T,axis1=0,axis2=2),np.trace(T,axis1=1,axis2=3)
 q1,q2=reductions(q);p1,p2=reductions(p)
 for D0,p0 in ((q1,p1),(q2,p2)):
  ck('true_q_marginal_op_and_flat_error',np.linalg.norm(D0,2)<=k+2e-8 and hs(D0-np.eye(n))/n<=k*t+2e-8)
  ck('weighted_marginal_rounding_intrinsic',np.linalg.norm(p0,2)<=2*k+2e-8 and hs(p0-D0)<=k*weight+2e-8 and abs(np.trace(p0).real-rp)<2e-8)
 if full:
  prod3=prod[:,:,None]@B[None,None,:];T3=prod3.reshape(n**3,dim).T/(n**1.5*np.sqrt(N));M3=T3@star(T3)
  ck('third_covariance_recursion_intrinsic',n*hs(M3-P/n)<=(1+k)**2*beta+2e-8)
  # SVD thin T3 yields genuine rank certificate without huge eigendecomposition.
  _,sing,V3=np.linalg.svd(T3,full_matrices=False);rr=sing**2*n>=.5;Rb=V3[rr,:].conj().T
  ck('third_Gram_rank_threshold',abs(sum(rr)-n)<=4*n*(1+k)**2*beta+2e-8)
  A0=np.kron(p,np.eye(n));B0=np.kron(np.eye(n),p)
  leak=hs(Rb-A0@Rb)+hs(Rb-B0@Rb)
  ck('simultaneous_true_adjacent_leak',leak<=8*k*low+2e-8)
  AB=A0@B0;over=np.trace(AB).real
  ck('exact_intrinsic_overlap_partial_trace',abs(over-np.trace(p1@p2).real)<2e-8)
  A=A0@B0@A0
  cm=hs(AB-B0@A0);ck('exact_two_projection_commutator_identity',abs(cm-2*(over-np.trace(A@A).real))<1e-7)
  ck('intrinsic_adjacent_commutator_bound',cm<=500*n*(1+k)**2*beta+2e-8)
  if beta>1e-10:md('adjacent_intrinsic_commutator_ratio',cm/(n*(1+k)**2*beta))
 md('max_E_eigenvalue_nonflat',max(np.linalg.eigvalsh(E)))
 return eps,beta
# Perturbed exact M2 tensor subspace; nonflat K and positive E>1 tested.
for N in (4,6,8):
 orig=np.array([np.kron(X,np.eye(N//2)) for X in herm(2)])
 for nz in (0,1e-4,.001,.005,.03,.13,.5):
  evaluate(pert(orig,nz))
# Arbitrary unknown diagonal near-plane and genuine high moments.
for N in (4,6):
 diagB=np.array([X for X in herm(N) if np.max(abs(X-np.diag(np.diag(X))))<1e-12])
 for nz in (0,.001,.01,.05,.3):
  evaluate(pert(diagB,nz))
# Independent scalar Hermite threshold all real x, including E>1 and negative.
for x in np.linspace(-12,14,5001):
 p=float(x>=.5);ck('Hermite_rank_polynomial_all_real',abs(p-(3*x*x-2*x**3))<=8*x*x*(1-x)**2+1e-9)
 ck('Hermite_square_threshold_all_real',(p-x)**2<=4*x*x*(1-x)**2+1e-9)
# Flat K but nonalgebra Pauli planes; true Brownian covariance semigroup by direct exponentiation.
sig=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
for N,BB in ((2,np.array([sig[0],sig[1],sig[3]])),(4,np.array([np.kron(sig[a],sig[b]) for a,b in ((0,0),(1,0),(0,3),(3,1))]))):
 n=len(BB);dim=N*N;I=np.eye(dim);P=(BB.reshape(n,dim).T/np.sqrt(N))@star(BB.reshape(n,dim).T/np.sqrt(N));ic=np.eye(N).reshape(dim)/np.sqrt(N);M0=np.outer(ic,ic.conj())
 Ls=[np.kron(X,np.eye(N)) for X in BB];CP=lambda X:sum(L@X@star(L) for L in Ls)/n
 M1=CP(M0);M2=CP(M1);eps=np.trace((I-P)@M2).real
 ck('flat_K_true_Brownian_trace_identity',np.max(abs(M1-P/n))<1e-10)
 prev=M0.copy()
 for j in range(1,21):
  prev=CP(prev);ck('flat_product_covariance_cap',max(np.linalg.eigvalsh(prev))<=1/n+1e-10)
  ck('iterated_product_escape_square_growth',np.trace((I-P)@prev).real<=(j-1)**2*eps+1e-9)
 sup=sum(np.kron(L,L.conj()) for L in Ls)/n-np.eye(dim*dim)
 for t in (.1,.8,2,5):
  Y=(expm(t*sup)@M0.reshape(-1)).reshape(dim,dim)
  cur=M0.copy();Y2=np.zeros_like(Y)
  for j in range(60):
   Y2+=math.exp(-t)*t**j/math.factorial(j)*cur;cur=CP(cur)
  ck('Brownian_actual_Poisson_semigroup_identity',np.max(abs(Y-Y2))<2e-10)
  ck('flat_Brownian_covariance_Hellinger_bound',hs(R(Y)-P/np.sqrt(n))<=2*(math.exp(-t)+(t*t+t)*eps)+1e-8)
print(json.dumps({'status':'PASS','scope':'Independent exact nonflat covariance identities, local Gram intrinsic projection, genuine flat Brownian semigroup; no table rounding.','counts':C,'total':sum(C.values()),'diagnostics':diag},sort_keys=True,indent=2))
