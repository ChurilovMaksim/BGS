import sys,json,hashlib,itertools,math
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
import numpy as np
from scipy.linalg import block_diag,expm
BASE=Path(__file__).resolve().parents[2];D=BASE/'paired_rank_jan1';rng=np.random.default_rng(41317);C={};diag={}
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
for p,h in [('native_all_cut_ppt_mixture_winding_gap.md','17dc67507d4433202e764fdb8b2e96ec1a76e4e38c930c4def36ff4381d1e717'),('opposite_projective_gap_prerequisite.md','fc91fa18424577802d06060f0781821c8cf6f7059e7a98d8bb98f02160746d62'),('opposite_product_group_prerequisite.md','30fe46e02cc6e789dca057941f6166e60c09a3ba8c8ff8c9803c061f2ccbbce9'),('paired_rank_physical_prerequisite.md','78661f3606eb60f089657ec06679a598fe76ce10945231fa61b206d7cdadc5ce')]:
 ck('frozen_source',hashlib.sha256((D/p).read_bytes()).hexdigest()==h)
def st(A):return A.swapaxes(-1,-2).conj()
def hs(A):return np.vdot(A,A).real
def sq(A):
 e,v=np.linalg.eigh((A+st(A))/2);return (v*np.sqrt(np.maximum(e,0)))@st(v)
def haar(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));z=np.diag(r);return q*(z/abs(z))[None,:]
def dense(n):
 x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));x=x@st(x);return x/np.trace(x)
def pt(A,d,f):return A.reshape(d,f,d,f).transpose(2,1,0,3).reshape(d*f,d*f)
def ptr(A,d,f):return np.trace(A.reshape(d,f,d,f),axis1=1,axis2=3)
def E(A,R):return (2-2*np.trace(A@R).real)
# Actual whole-word tests for mixed densities across cut dimensions that need not equal.
for d,f in ((2,8),(4,4),(3,7),(5,3)):
 for rep in range(24):
  if rep%2:
   ps=rng.dirichlet(np.ones(6));rho=sum(p*np.kron(dense(d),dense(f)) for p in ps)
  else:rho=dense(d*f)
  gam=pt(rho,d,f);l,w=np.linalg.eigh(gam);qneg=sum(np.maximum(-l,0));gp=(w*np.maximum(l,0))@st(w)/(1+qneg)
  ck('normalized_positive_partial_transpose_distance',abs(np.linalg.svd(gp-gam,compute_uv=False).sum()-2*qneg)<1e-10)
  U,V=haar(d),haar(f);P,Q=haar(d),haar(f);Z,T=haar(d),haar(f)
  for A,B in ((U,V),(P,Q),(U@P,V@Q),(Z,T),(st(U),st(V)),(st(P),st(Q)),(st(U)@st(P),st(V)@st(Q))):
   ck('whole_word_partial_transpose_defect_exact',abs(E(rho,np.kron(A,B))-E(gam,np.kron(A.T,B)))<1e-10)
   ck('positive_part_replacement_error_bound',E(gp,np.kron(A.T,B))<=E(rho,np.kron(A,B))+8*qneg+1e-10)
  a,b=st(U),st(P);v1,v2=st(V),st(Q)
  R1=np.kron(a.T,v1);R2=np.kron(b.T,v2);Rab=np.kron((a@b).T,v1@v2)
  K=U@P-P@U;loss=hs((R1@R2-Rab)@sq(gp))
  ck('inverse_word_prefix_conjugate_orientation',abs(loss-np.trace(ptr(gp,d,f)@(K.conj().conj().T@K.conj())).real)<1e-10)
  bound=3*(E(rho,np.kron(a,v1))+E(rho,np.kron(b,v2))+E(rho,np.kron(a@b,v1@v2)))+80*qneg
  exact=hs(K@sq(ptr(rho,d,f)));ck('PPT_prefix_commutator_bound_true_marginal',exact<=bound+1e-9)
  suff=hs(K@Z@sq(ptr(rho,d,f)));ck('suffix_bound_with_full_true_Rz_transport',suff<=2*bound+8*E(rho,np.kron(Z,T))+1e-8)
  md('nonPPT_negativity',qneg)
# Explicit Fourier ordered box with nontrivial invariant P and arbitrary mixed coefficient state.
# Discrete quadrature on (L+1)^m roots resolves all exponent differences, including boundaries.
for d in (4,6):
 for L in (2,3,4):
  m=3;r=d//2;P=np.diag(np.r_[np.ones(r),np.zeros(d-r)]);U=[block_diag(haar(r),haar(d-r)) for _ in range(m)];rho=dense(d);Y=sq(rho)
  ns=list(itertools.product(range(L),repeat=m));words=[]
  for n in ns:
   A=np.eye(d,dtype=complex)
   for i in range(m):A=A@np.linalg.matrix_power(U[i],n[i])
   words.append(A)
  θ=list(itertools.product(range(L+1),repeat=m));F=[]
  for t in θ:F.append(sum(np.exp(2j*np.pi*np.dot(n,t)/(L+1))*W for n,W in zip(ns,words))/(L**(m/2)))
  ck('ordered_box_mass_with_projection_not_dim_volume',abs(np.mean([hs(P@W@Y) for W in F])-np.trace(rho@P).real)<1e-10)
  for i in range(m):
   actual=np.mean([hs((U[i]-np.exp(-2j*np.pi*t[i]/(L+1))*np.eye(d))@P@W@Y) for t,W in zip(θ,F)])
   interior=0
   for n in ns:
    if n[i]==L-1:continue
    pre=np.eye(d,dtype=complex);post=np.eye(d,dtype=complex)
    for j in range(i):pre=pre@np.linalg.matrix_power(U[j],n[j])
    for j in range(i,m):post=post@np.linalg.matrix_power(U[j],n[j])
    interior+=hs(P@(U[i]@pre-pre@U[i])@post@Y)/L**m
   ck('true_ordered_Fourier_exact_two_face_energy',abs(actual-interior-2*np.trace(rho@P).real/L)<1e-9)
# Actual finite projective sample concentration on exact Weyl one-design comparator.
# Matrix-norm control gives uniform ray control, not a spin-dependent net.
for N in (3,5,7):
 w=np.exp(2j*np.pi/N);X=np.roll(np.eye(N),1,axis=0);Z=np.diag(w**np.arange(N))
 us=[np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b) for a,b in itertools.product(range(N),repeat=2)]
 Hs=[(np.kron(u,u.conj())+st(np.kron(u,u.conj())))/2 for u in us];M0=np.mean(Hs,axis=0)
 for n in (100,500,1500):
  ids=rng.integers(0,len(us),size=n);M=np.mean([Hs[j] for j in ids],axis=0);err=np.linalg.norm(M-M0,2)
  for rep in range(50):
   v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v);z=np.kron(v,v.conj())
   overlap=np.mean([abs(v.conj()@us[j]@v)**2 for j in ids])
   ck('empirical_projective_uniform_ray_from_matrix_norm',abs(overlap-1/N)<=err+1e-12)
# Genuine perturbed finite loops, arbitrary scalar phases, near-identity branch
# Bott signs robust, exact integer induction rather than accumulation of k operator errors.
for N in (19,41,83):
 w=np.exp(2j*np.pi/N);X=np.roll(np.eye(N),1,axis=0);Z=np.diag(w**np.arange(N))
 def comm(A,B):return A@B@st(A)@st(B)
 def bott(A,B):
  ph=np.angle(np.linalg.eigvals(comm(A,B)));return round(ph.sum()/(2*np.pi))
 for k in range(1,int(np.sqrt(N/4))+1):
  U=[];V=[]
  for sign in (-1,1):
   a=np.linalg.matrix_power(X,sign*k);b=np.linalg.matrix_power(Z,sign*k)
   # Fixed tiny *noncommuting* unitary perturbations plus arbitrary projective scalar.
   h=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));h=(h+st(h))/(2*np.sqrt(N))
   a=a@expm(1j*1e-4*h)*np.exp(1j*rng.uniform(-np.pi,np.pi));b=b@expm(-1j*1e-4*h)*np.exp(1j*rng.uniform(-np.pi,np.pi))
   U.append(bott(a,b));V.append(bott(a.conj(),b.conj()))
   ck('Bott_perturbed_loop_both_negative_labels_same_mag',abs(U[-1])==k*k)
   ck('actual_ordinary_conjugation_flips_Bott',U[-1]==-V[-1])
  ck('opposite_signed_pair_Bott_same_integer',U[0]==U[1])
print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':C,'diagnostics':diag},indent=2,sort_keys=True))
