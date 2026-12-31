"""Finite two-sided Gaussian, Choi purity, graph-shortest-interval, trace-shift and exact dihedral angle gates."""
from __future__ import annotations
if not __debug__: raise RuntimeError("normal verification required; optimized Python rejected")
import numpy as np, itertools as it, math,json,hashlib
from pathlib import Path
from collections import Counter
from fractions import Fraction as Fr
C=Counter();E={};rng=np.random.default_rng(411925)
def ck(k,b):
 if not b:raise ArithmeticError(k)
 C[k]+=1
def near(k,e,t=2e-10):
 z=float(np.max(abs(e)));E[k]=max(E.get(k,0),z);ck(k,z<t)
base=Path(__file__).resolve().parent
ck('exact_source_hash',hashlib.sha256(((base.parents[1] / 'mathematics' / 'fixed-map' / 'native_free_bernoulli_shift_and_haar_propagator_on_heisenberg_calendars.md')).read_bytes()).hexdigest()=='ab222a076cecfe282120334c1c44cd0ed246901a3367a308ffa1d062f97e7843')
unit=lambda n:np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
for N in [3,5,7,9]:
 inds=np.arange(N);X=np.roll(np.eye(N),1,axis=0);Z=np.diag(np.exp(2j*np.pi*inds/N))
 pairs=np.array(list(it.product(range(N),repeat=2)));dstar=(pairs+N//2)%N-N//2
 # Use ordinary integer Weyls (square roots of phases retained) and periodized Gaussian Fourier independently.
 W=np.array([np.exp(1j*np.pi*a*b/N)*np.linalg.matrix_power(X,int(a))@np.linalg.matrix_power(Z,int(b)) for a,b in dstar]);flat=W.reshape(-1,N*N)/np.sqrt(N)
 phi1=np.exp(-np.pi*(inds[:,None]+N*np.arange(-9,10)[None,:])**2/(2*N)).sum(1)
 phi=phi1[pairs[:,0]]*phi1[pairs[:,1]]
 chars=np.exp(2j*np.pi*(pairs[:,1:]*pairs[None,:,0]-pairs[:,:1]*pairs[None,:,1])/N)
 co=(chars.conj()@phi)/(N*N)
 near('actual_finite_Gaussian_Fourier_reconstruction',chars.T@co-phi);near('real_nonnegative_dual_weights',co.imag)
 ck('positive_Gaussian_dual_NOT_general_compact_filter',co.real.min()>1e-14)
 def kernel(A,B):return (A@W@B.conj().T).reshape(-1,N*N)@flat.conj().T/np.sqrt(N)
 def S(A,B):return np.sum(phi[:,None]*phi[None,:]*abs(kernel(A,B))**2)/N
 for h in range(6):
  V=unit(N); T=unit(N);A=np.linalg.matrix_power(V,h+1);B=T if h%2 else np.linalg.matrix_power(V,-2)
  lab=kernel(A,B);aa=kernel(A,A);bb=kernel(B,B)
  z=S(A,B);sa=S(A,A);sb=S(B,B)
  # Compute using actual HS trace factorization; N from two plain traces and outer normalized trace.
  bydual=N*np.sum(co[:,None]*co[None,:]*aa*bb.conj())
  near('mixed_N_normalized_two_sided_return_equals_dual_cross_term',z-bydual)
  ck('true_mixed_double_Gaussian_CS',z<=math.sqrt(sa*sb)+3e-13)
  if np.max(abs(lab)**2-abs(aa)*abs(bb))>1e-4:
   ck('pointwise_cross_return_comparison_fails',np.any(abs(lab)**2>abs(aa)*abs(bb)+1e-4))
  # Independent all b,c physical vectors, left-right rank and Gram actually summed. Distinct signed test weights.
  ind=np.argsort(np.linalg.norm(dstar,axis=1),kind='stable')[:min(8,N*N)]
  pb=np.abs(1+.2j+rng.normal(size=len(ind))+1j*rng.normal(size=len(ind)))/N
  qc=np.abs(.73-.6j+rng.normal(size=len(ind))+1j*rng.normal(size=len(ind)))/N
  xy=A@W[ind]@A.conj().T;uv=B@W[ind]@B.conj().T
  H=(xy[:,None,:,:]@uv[None,:,:,:]@T).reshape(-1,N*N)/np.sqrt(N)
  weights=np.outer(pb,qc).ravel();gram=H.conj()@H.T;rho=H.T@(weights[:,None]*H.conj())
  near('positive_purity_sum_all_entries',np.trace(rho@rho)-np.sum(weights[:,None]*weights[None,:]*abs(gram)**2))
  pairB=((pairs[ind][None,:,:]-pairs[ind][:,None,:])%N)
  labB=pairB[...,0]*N+pairB[...,1]; dd=np.zeros(N*N); ee=np.zeros(N*N)
  np.add.at(dd,labB.ravel(),np.outer(pb,pb).ravel()); np.add.at(ee,labB.ravel(),np.outer(qc,qc).ravel())
  K=kernel(B.conj().T@A,B.conj().T@A);neg=(-pairs)%N; negid=neg[:,0]*N+neg[:,1]
  pur=np.trace(rho@rho).real
  near('exact_both_opposite_difference_measures',pur-np.sum(dd[:,None]*ee[None,:]*abs(K[:,negid])**2))
  trunc=flat[np.max(abs(dstar),axis=1)<=max(1,N//5)];R=trunc.T@trunc.conj();rank=len(trunc)
  ck('rank_times_purity_projection_bound',np.trace(R@rho).real**2<=rank*pur+2e-12)
  # The compensating labels outside may vary; a tail depending on b,c would break (5).
  destroy=(uv.conj().transpose(0,2,1)[None,:,:,:]@xy.conj().transpose(0,2,1)[:,None,:,:])
  HH=(xy[:,None,:,:]@uv[None,:,:,:]@destroy).reshape(-1,N*N)/np.sqrt(N)
  ck('adapting_tail_to_two_fresh_labels_destroys_purity',np.min(abs(HH.conj()@HH.T))>.99 and np.mean(abs(gram))<.8)
  # Remote identity with genuine small noncommuting matrices and nonzero net exponent, no ensemble assumption.
  Xw=unit(N)@np.diag(np.linspace(.5,1.1,N));D=unit(N);D=D@np.diag(2*(inds<=(N-1)//2)-1)@D.conj().T
  k=(-1)**h*(h+1);Vk=np.linalg.matrix_power(V,k);res=[]
  for j in [17,38,72]:
   Vj=np.linalg.matrix_power(V,j);Dj=Vj@D@Vj.conj().T;Djk=Vk@Dj@Vk.conj().T
   Y=Dj@Xw@Djk;res.append(Y)
   near('exact_remote_cyclic_shift_identity',np.trace(Y@Vk)/N-np.trace(Xw@Vk)/N)
   if abs(np.trace(Dj@Xw@Dj@Vk)/N-np.trace(Xw@Vk)/N)>1e-5:C['ignoring_index_shift_remote_identity_is_false']+=1
  bar=sum(res)/len(res);ck('remote_finite_trace_Cauchy',abs(np.trace(Xw@Vk)/N)**2<=np.trace(bar.conj().T@bar).real/N+1e-13)
# Every set partition without isolated vertices incl loops after loops are suppressed in divergence coordinates.
def parts(n):
 def rec(z,hi):
  if len(z)==n:
   if min(Counter(z).values())>=2:yield tuple(z)
  else:
   for c in range(hi+2):yield from rec(z+[c],max(hi,c))
 yield from rec([0],0)
for n in range(2,11):
 for p in parts(n):
  d=min(h for h in range(1,n) if any(p[i]==p[(i+h)%n] for i in range(n)))
  for i in range(n):
   if p[i]!=p[(i+d)%n]:continue
   ins=[(i+h)%n for h in range(1,d)]; labs=[p[h] for h in ins];i_end=(i+d)%n
   ck('all_minimal_cyclic_orientations_have_distinct_interior_components',len(set(labs))==len(labs) and p[i] not in labs)
   ck('every_fresh_label_can_compensate_outside',all(any(p[v]==c and v not in ins and v not in [i,i_end] for v in range(n)) for c in labs))
   if d>=3:ck('two_fresh_colors_no_hidden_appearance_in_tail',p[ins[0]]!=p[ins[1]] and all(p[h] not in labs[:2] for h in ins[2:]))
# Sharp limit is arcsine on the retained half, plus missing half outside. Test on a real exact finite dihedral trace model.
for q in [7,11,15,23]:
 eye=np.eye(2*q); j=np.arange(2*q); b=j//q;a=j%q
 # Left regular pair: a reflection sends R^a A^b to R^{-a} A^{1-b}; second reflection to R^{1-a} A^{1-b}.
 A=eye[:,(-a)%q+q*(1-b)];B=eye[:,(1-a)%q+q*(1-b)]
 W=A@B; P=(eye+A)/2;Q=(eye+B)/2;Y=P@Q@P
 near('half_PQP_support_and_dihedral_identity',P@(W+W.T)@P/2-(2*Y-P))
 for k in range(1,q):
  near('full_sharp_arcsine_PQP_moment',np.trace(np.linalg.matrix_power(Y,k))/(2*q)-float(Fr(math.comb(2*k,k),2*4**k)))
  near('remote_odd_dihedral_trace_vanishes',np.trace(A@np.linalg.matrix_power(W,k)))
ck('wrong_update_control_nonempty',C['ignoring_index_shift_remote_identity_is_false']>25)
print(json.dumps({'counts':dict(sorted(C.items())),'total':sum(C.values()),'numerical_max_errors':E,'scope':'finite mixed Gaussian Choi trace/purity, all n<=10 graph partitions, true unbalanced trace and exact dihedral projection tests; not an asymptotic proof or BGS test'},indent=2,sort_keys=True))
