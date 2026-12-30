"""Finite actual Gaussian Weyl measurements: projection channels, Hermite components, CDF and sparse priors."""
if not __debug__: raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
from pathlib import Path
from collections import Counter
import hashlib,json,itertools
import numpy as np
from scipy.linalg import eigvalsh
here=Path(__file__).resolve().parent
name='true_planck_measurement_scalarization_on_arbitrary_codes_and_rare_unheated_labels.md'
p=here/name
if not p.exists() and here.name=='verification' and here.parent.name=='computations':p=here.parent.parent/'mathematics'/'fixed-map'/name
if hashlib.sha256(p.read_bytes()).hexdigest()!='e3e54734ca41a4affa16282f2200eeacb4ec0828f38f6cc79efbdc69805c85d5':raise ValueError('exact source SHA mismatch')
C=Counter();E={};T=2*np.pi;rng=np.random.default_rng(411218)
def ck(k,t):
 if not t: raise AssertionError(k)
 C[k]+=1
def err(k,x,tol=3e-12):
 v=float(np.max(abs(x)));E[k]=max(E.get(k,0),v);ck(k,v<tol)
def haar(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
for N in [3,5,7,9,13,17,25]:
 j=np.arange(N);labels=np.array(list(itertools.product(j,j)));d=len(labels);ii=pow(2,-1,N)
 g=sum(np.exp(-np.pi*(j+t*N)**2/N) for t in range(-4,5));g/=np.linalg.norm(g);G=[];W=[]
 for a,b in labels:
  w=np.diag(np.exp(1j*T*b*(j+a*ii)/N))@np.roll(np.eye(N),-a,axis=1)
  W.append(w);G.append(w@g)
 W=np.array(W);G=np.array(G);Wa=W.conj().transpose(0,2,1);s=abs(G.conj()@g)**2;k=s/N;q=s*s;q[0]=0
 # The chosen X sign is adjusted consistently if the conjugate representation has opposite symplectic orientation.
 err('periodized_ground_sum_exact_tight',G.T@G.conj()/N-np.eye(N))
 err('unit_mass_frame_aperture',k.sum()-1)
 char=np.exp(1j*T*(labels[:,0,None]*labels[None,:,1]-labels[:,1,None]*labels[None,:,0])/N)
 err('exact_frame_symbol_its_own_symplectic_Fourier',char@k-s)
 basis=haar(N)
 def chan(Wt,P):return np.einsum('a,aij,jk,akl->il',Wt,W,P,Wa,optimize=True)
 def fv(A):return np.einsum('aij,ij->a',W.conj(),A,optimize=True)/N
 def dframe(P):return np.einsum('ai,ij,aj->a',G.conj(),P,G,optimize=True).real
 Qs=np.array([chan(q/N,np.outer(v,v.conj())) for v in [g,basis[:,0]]])
 k2=np.fft.ifft2(np.fft.fft2(k.reshape(N,N))**2).real.ravel()
 # Exact genuine H^2 centered Fourier variance via the two crossed Wick pairings.
 a2=np.zeros(d)
 for i,(u,v) in enumerate(labels):
  y=(labels-[u,v])%N
  a2+=q[i]*q[y[:,0]*N+y[:,1]]*(1+np.cos(T*(u*labels[:,1]-v*labels[:,0])/N))/N**2
 ck('centered_nonlinear_has_real_random_DC',a2[0]>2e-6)
 err('H2_random_DC_exact',a2[0]-2*np.sum(q*q)/N**2)
 ck('positive_cross_Wick_dominated_coefficientwise',min(a2)>-2e-14 and max(a2-2*k2)<3e-14)
 if N<=7:
  # Exact full real Hermite chaos, without using labeled Wick pairing in frequency.
  Bl=[]
  for i,(a,b) in enumerate(labels):
   neg=((N-a)%N)*N+(N-b)%N
   if i>=neg:continue
   Bl.extend([np.sqrt(q[i]/(2*N))*(W[i]+Wa[i]),1j*np.sqrt(q[i]/(2*N))*(W[i]-Wa[i])])
  coeff=[]
  for n,b in enumerate(Bl):
   coeff.append(np.sqrt(2)*fv(b@b))
   for c in Bl[n+1:]:coeff.append(fv(b@c+c@b))
  coeff=np.array(coeff);cov=coeff.T@coeff.conj()
  err('all_Hermite_H2_coeff_diagonal_variances_and_cross',cov-np.diag(a2))
  for m in [-1,1,3,7]:
   X=np.array([rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)) for i in [0]])[0];B=X/np.linalg.norm(X)
   D=np.array(Bl); X0=np.einsum('aij,jk,akl->il',D,B,D)
   err('real_Hermitian_linear_covariance_actual',X0-chan(q/N,B))
 rlist=sorted(set([1,2,N//2,N-1,N]))
 for trial in range(3):
  basis0=haar(N) if trial else np.linalg.qr(np.column_stack([g,basis[:,1:]]))[0]
  for r in rlist:
   V=basis0[:,:r];P=V@V.conj().T
   px=dframe(P);fK=(G.T*px)@G.conj()/N;K=chan(k,P);Tc=chan(q/N,P)
   beta=np.dot(px,px)/(N*r);delta=max(px);v=np.trace(P@Tc).real/r
   err('direct_Husimi_measure_prepare_is_Weyl_convolution',fK-K)
   err('rank_normalized_mean_of_coherent_participation',np.trace(P@K)/r-beta)
   ck('positive_frame_Loewner_cap',max(eigvalsh(K))<=delta+2e-12)
   ck('geometry_average_le_worst',0<beta<=delta+2e-14)
   h=np.sum(abs(V.conj().T@W@V)**2,axis=(1,2))/r
   err('actual_linear_cross_channel_variance_including_DC',np.dot(s*s,h)/N-v-1/N)
   ck('unconditional_Holder_lower_detects_all_rank',beta**3<=(v+1/N)*(np.dot(np.sqrt(s),h)/N)**2+5e-14)
   cp=K
   for h0 in range(2,5):
    cp=chan(k,cp)
    ck('true_convolution_powers_HS_order_not_operator_order',np.trace(P@cp).real/r<=beta+5e-14 and max(eigvalsh(cp))<=delta+5e-14)
   L2=chan(a2,P)
   ck('nonlinear_H2_worst_input_Loewner_distinguish_rank_from_d',max(eigvalsh(L2))<=2*delta+2e-12)
   ck('nonlinear_H2_average_exact_norm_and_beta',np.trace(P@L2).real/r<=2*beta+2e-12)
   check_ann=chan(k,K)
   ck('actual_H2_all_P_kernel_domination',min(eigvalsh(2*check_ann-L2))>=-2e-12)
   if r<N and np.linalg.norm(K-check_ann)>1e-5:
    ck('forbidden_superoperator_order_is_not_pointwise_Loewner',min(eigvalsh(K-check_ann))<0<max(eigvalsh(K-check_ann)))
   ck('tested_ray_of_maximal_Husimi_measures_true_HPH',max(eigvalsh(Tc))+1e-13>=max(dframe(Tc)))
 # Exact physical finite field, biased/rare priors and after-observation interval choices
 rngb=haar(N);z=np.fft.ifft2(np.sqrt(np.maximum(np.fft.fft2((s-1/N).reshape(N,N)).real,0))*np.fft.fft2(rng.normal(size=(N,N)))).real
 H=(G.T*z.ravel())@G.conj()/N
 lam,S=np.linalg.eigh(H);trans=abs(rngb.conj().T@S)**2
 for prior in [np.eye(N)[0],np.r_[.9,.1*np.ones(N-1)/(N-1)],rng.dirichlet(np.ones(N)*.03),np.ones(N)/N]:
  for a in range(N):
   for b in sorted(set([a,min(N-1,a+2),N-1])):
    w=np.sum(trans[:,a:b+1],axis=1);mu=(b-a+1)/N;den=prior@w
    post=prior*w/den;tv=np.linalg.norm(post-prior,1)/2
    ck('arbitrary_preselected_rare_prior_true_normalization',tv<=(prior@abs(w-mu))/den+2e-13)
    # directly choose optimal environment set AFTER the physical field
    ev=post>prior;err('adaptive_label_event_attains_true_TV',np.sum(post[ev]-prior[ev])-tv,3e-14)
 for r in rlist:
  V=rngb[:,:r];M=np.zeros((r,r),complex);C0=V.conj().T@S
  for i in range(N):
   Z1=np.outer(C0[:,i],C0[:,i].conj());M1=M+Z1
   ck('compressed_threshold_monotonicity_no_false_commutation',min(eigvalsh(M1-M))>-5e-14)
   M=M1
  err('full_CDF_measure_normalization_on_growing_code',M-np.eye(r))
print(json.dumps(dict(total=sum(C.values()),counts=C,max_errors=E,scope='actual centered finite field; exact real Hermite controls and tested operator/normalized-HS implications, not a proof of infinite-time cold BGS'),indent=2,sort_keys=True))
