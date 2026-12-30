"""Finite six-real-contraction audit, true Gaussian profiles, finite original nonlinear kick, and measured angular halo."""
if not __debug__: raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
from pathlib import Path
from collections import Counter
import hashlib,json,itertools
import numpy as np
from scipy.special import roots_hermitenorm
from scipy.linalg import expm
import mpmath as mp
here=Path(__file__).resolve().parent
name='native_every_preselected_unheated_floquet_state_one_shot_elastic_atom_and_haar_halo.md';p=here/name
if not p.exists() and here.name=='verification' and here.parent.name=='computations':p=here.parent.parent/'mathematics'/'fixed-map'/name
if hashlib.sha256(p.read_bytes()).hexdigest()!='b907887849cf4c0b31e4500bb9a4a4688f41f8d4ffa559ef552d0bd9cf12f975':raise ValueError('exact source SHA mismatch')
C=Counter();E={};T=2*np.pi;rng=np.random.default_rng(411232);diag={}
def ck(k,t):
 if not t: raise AssertionError(k)
 C[k]+=1
def err(k,x,tol=4e-12):
 v=float(np.max(abs(x)));E[k]=max(E.get(k,0),v);ck(k,v<tol)
def true(N):
 j=np.arange(N);g=sum(np.exp(-np.pi*(j+z*N)**2/N) for z in range(-4,5));g/=np.linalg.norm(g)
 s=np.array([abs(np.fft.fft(g*np.roll(g,int(a))))**2 for a in j]);q=s*s;q[0,0]=0
 return j,g,s,q
def dense(N):
 j,g,s,q=true(N);la=np.array(list(itertools.product(j,j)));ii=pow(2,-1,N)
 W=np.array([np.roll(np.diag(np.exp(1j*T*b*(j+a*ii)/N)),int(a),axis=0) for a,b in la]);G=W@g
 B=[]
 for i,(a,b) in enumerate(la):
  if i<((-a)%N)*N+(-b)%N:
   w=W[i];B.extend([np.sqrt(q[a,b]/(2*N))*(w+w.conj().T),1j*np.sqrt(q[a,b]/(2*N))*(w-w.conj().T)])
 return W,np.array(B),G,q,la
def om(x,y):return x[1]*y[0]-x[0]*y[1]
# H² has explicit limiting TWO-Gaussian profile. True finite quadratic covariance has NONZERO DC.
for N in [11,17,29,41,67]:
 j,g,s,q=true(N);la=np.array(list(itertools.product(j,j)));z=(la+N//2)%N-N//2;y2=np.sum(z*z,axis=1)/N
 a=[]
 for (u,v) in la:
  oth=(np.array([u,v])-la)%N
  val=np.dot(q.ravel()*q[oth[:,0],oth[:,1]],1+np.cos(T*(la[:,1]*u-la[:,0]*v)/N))/N**2;a.append(val)
 a=np.array(a);lim=(np.exp(-np.pi*y2)+np.exp(-1.25*np.pi*y2))/(4*N);l1=sum(abs(lim-a))
 diag['full_H2_profile_l1_N'+str(N)]=float(l1)
 ck('quadratic_true_profile_error_never_ignored_at_finite_DC',abs(a[0]-lim[0])>1/N**3)
 ck('integrated_quadratic_profile_and_removed_scalar_mode',l1<3.2/N and abs(a.sum()-.45)<3.2/N)
 if N in [17,41,67]:
  # Fit fixed body of translated true channel by ordinary LS (signed coefficients allowed).
  step=max(1,int(round(np.sqrt(N)/3)));sh=range(-3,4)
  basis=np.stack([(np.roll(s,(aa*step,bb*step),axis=(0,1))/N).ravel() for aa,bb in itertools.product(sh,sh)],axis=1)
  co=np.linalg.lstsq(basis,lim,rcond=3e-10)[0]
  ck('true_translated_frame_approximates_narrower_quadratic_profile',sum(abs(basis@co-lim))<.035)
  ck('translated_frame_must_not_assert_positive_coefficients',min(co)<-.0001)
# Wick sixth moment / H³ TWO independently formed ways: exact 4^8 Hermite cubature versus
# l=1 contraction plus l=3 ordered closed-word commutations with no half-characteristic.
N=3;W,B,G,q,la=dense(N);omega=np.exp(1j*T/N);q=q.ravel();D=N*N
k=np.array([np.dot(q/N,[omega**int(om(v,e)%N) for v in la]) for e in la]).real;sig=q.sum()/N
a3=(q/N)*(2*sig+k)**2;perms=list(itertools.permutations(range(3)));ep=np.eye(N)
for ids in itertools.product(range(D),repeat=3):
 x=la[list(ids)];ex=x.sum(axis=0)%N;e=int(ex[0]*N+ex[1]);ww=q[ids[0]]*q[ids[1]]*q[ids[2]]/N**3;cnt=0j
 raw=W[ids[0]]@W[ids[1]]@W[ids[2]]
 for perm in perms:
  inv=sum(om(x[perm[a]],x[perm[b]]) for a in range(3) for b in range(a+1,3) if perm[a]>perm[b])
  ph=omega**int((-inv)%N)
  alt=W[ids[perm[0]]]@W[ids[perm[1]]]@W[ids[perm[2]]]
  err('individual_closed_Weyl_word_pairing_has_no_half_or_parity_phase',np.trace(raw@alt.conj().T)/N-ph)
  cnt+=ph
 a3[e]+=ww*cnt.real
Y,ww=roots_hermitenorm(4);ww=ww/np.sqrt(2*np.pi);coeff=np.zeros((D,D),complex);sample=0.
for seq in itertools.product(range(4),repeat=4):
 i0=np.array(seq);ics=np.array(list(itertools.product(range(4),repeat=4)));pm=np.tile(i0,(len(ics),1));ids=np.concatenate([pm,ics],axis=1);weight=ww[ids].prod(axis=1)
 H=np.einsum('na,aij->nij',Y[ids],B,optimize=True);H3=H@H@H
 a=np.einsum('aij,nij->na',W.conj(),H3,optimize=True)/N;coeff+=a.T@(weight[:,None]*a.conj());sample+=sum(weight)
err('complete_real_65536_node_Wick_mass',sample-1)
err('entire_true_H3_Weyl_covariance_vs_independent_real_cubature',coeff-np.diag(a3))
ck('false_refreshed_third_power_loses_whole_linear_chaos',sum(q/N*(2*sig+k)**2)>.12)
def cap(G,v):return np.max(abs(G.conj()@v)**2)
def herm(P):return (P+P.conj().T)/2
for N in [5,7,9,13,17]:
 W,B,G,q,la=dense(N);j=np.arange(N);g=G[0]
 A=np.sqrt(N)**-1*np.exp(-1j*T*((pow(8,-1,N)*(3*j[:,None]**2-2*j[:,None]*j[None,:]+3*j[None,:]**2))%N)/N)
 err('exact_unperturbed_metaplectic_comparator_is_unitary',A.conj().T@A-np.eye(N))
 for rep in range(7):
  psi=np.exp(1j*rng.uniform(0,T,N))/np.sqrt(N) if rep%2 else rng.normal(size=N)+1j*rng.normal(size=N);psi/=np.linalg.norm(psi)
  xi=rng.normal(size=len(B));H=np.einsum('a,aij->ij',xi,B);H=herm(H)
  V=np.linalg.matrix_power(A,1+rep%3);x=la[rng.choice(len(la))];shift=(x[0]*N+x[1]);F=np.einsum('ai,ij,aj->a',G.conj(),V,G)
  K=(G.T*F)@G.conj()/N
  other=np.asarray([(W[e].conj().T@V@W[e]) for e in range(len(la))])
  s=abs(G.conj()@G[0])**2
  kk=np.roll(s.reshape(N,N),tuple(x),axis=(0,1)).ravel()/N;trans=np.einsum('a,aij->ij',kk,other)
  err('translated_true_channel_finite_general_offdiagonal_phase',trans-W[shift].conj().T@K@W[shift])
  ck('all_center_fixed_date_coherent_budget_bounds_each_input',abs(np.vdot(psi,trans@psi))<=np.sum(abs(F))/N*cap(G,psi)+1e-12)
  # Exact pathwise gradient and linear channel variance, including genuinely nonselfadjoint B.
  h2=H@H;h3=H@h2
  g0=np.array([np.vdot((D@h2+H@D@H+h2@D)@psi,V@(h3@psi))+np.vdot(h3@psi,V@((D@h2+H@D@H+h2@D)@psi)) for D in B])
  dj=rng.normal(size=len(B));D=np.einsum('a,aij->ij',dj,B);ep0=4e-7/(1+np.linalg.norm(D,2))
  def fmat(X):wp=X@X@X@psi;return np.vdot(wp,V@wp)
  de=(fmat(H+ep0*D)-fmat(H-ep0*D))/(2*ep0)
  err('true_sampled_gaussian_vector_Poincare_directional_derivative',abs(np.dot(g0,dj)-de)/(1+abs(de)),4e-7)
  for s0 in range(4):
   v=np.linalg.matrix_power(H,s0)@psi;u=h2@V@(H@psi)
   vals=np.einsum('i,aij,j->a',u.conj(),B,v)
   ck('pathwise_probability_gradient_coherent_cap',np.vdot(vals,vals).real<=np.vdot(u,u).real*cap(G,v)+1e-12)
   A4=np.sum(abs(G.conj()@v)**4)/N
   ck('coherent_interpolation_full_vector_not_approximate_trace',cap(G,v)<=3*(A4*np.vdot(v,v).real)**(1/3)+2*np.vdot(v,v).real/N+4e-13)
  # Exact coherent + residual + cross terms of a true one-shot physical Gaussian unitary,
  # on all cyclic contiguous observation intervals in a generic colored Floquet comparator.
  Vb=np.diag(np.exp(.13j*np.cos(2*np.pi*j/N)))@A
  _,basis=np.linalg.eig(Vb);phase=np.angle(np.linalg.eigvals(Vb));order=np.argsort(phase);basis=basis[:,order]
  err('nondegenerate_test_floquet_basis_is_orthonormal',basis.conj().T@basis-np.eye(N),8e-10)
  psi=basis[:,(2*rep)%N];fH=expm(.81j*H);u0=.73
  pp=basis.conj().T@psi;r=basis.conj().T@((fH-u0*np.eye(N))@psi);total=abs(basis.conj().T@(fH@psi))**2
  for start in range(N):
   for length in range(1,N+1):
    ix=(start+np.arange(length))%N
    err('one_shot_realized_measure_elastic_residual_and_cross_on_every_arc',total[ix].sum()-(u0*u0*abs(pp[ix])**2+abs(r[ix])**2+2*u0*(pp[ix].conj()*r[ix]).real).sum(),2e-10)
# Resolve the literal tiny nonlinearity as such (not the rounded bare map) in one finite matrix identity.
mp.mp.dps=112;N=5;tt=mp.mpf(10)**-80;j=range(N);ii=pow(8,-1,N);im=mp.j
rawR={0:4,-1:2,1:2,-6:-1,6:-1,-7:-2,7:-2,-8:-1,8:-1}
M=mp.matrix(N,N);A=mp.matrix(N,N)
for i in j:
 for h in j:M[i,h]=mp.exp(-2*mp.pi*im*(ii*(3*i*i-2*i*h+3*h*h)%N)/N)/mp.sqrt(N)
for a,b in itertools.product(range(-10,11),range(-1,2)):
 k=rawR.get(a,0)
 re,ix=(2000*(abs(a)==7)+100*k-400*(a==0),5*(rawR.get(a+1,0)-rawR.get(a-1,0))) if b==0 else (-3*k,-4*b*k)
 cr=(mp.mpf(re)+im*ix)/4000
 for i in j:A[i,(i+b)%N]+=cr*mp.exp(2*mp.pi*im*a*(mp.mpf(i)+mp.mpf(b)/2)/N)
U=mp.expm(im*N*tt*A)*M;dd=(U-M)/(im*N*tt)
ck('true_literal_positive_coupling_resolved_beyond_double_precision',mp.norm(dd-A*M)<mp.mpf('1e-30') and mp.norm(dd)>.2)
ck('true_literal_kick_and_original_unitary',mp.norm(A-A.H)<mp.mpf('1e-100') and mp.norm(U.H*U-mp.eye(N))<mp.mpf('1e-100'))
# deterministic rate-independent counterexample: U=I has no halo despite correct one-site Gaussian field
Ubad=np.eye(len(psi));bad_theta,Qbad=np.linalg.eigh(Ubad);test=np.abs(np.angle(np.exp(1j*(np.angle(bad_theta)-1.5))))<.5
bad_mass=np.linalg.norm(Qbad[:,test].conj().T@(H@psi))**2;haar_mass=q.sum()/len(psi)/(2*np.pi)
ck('finite_weak_free_marginal_does_not_make_identity_propagator_scramble',bad_mass==0 and haar_mass>.04)
print(json.dumps(dict(total=sum(C.values()),counts=C,max_errors=E,diagnostics=diag,scope='one-shot Hermitian frozen mark; true finite quantum direction/q Fourier contractions. No finite-to-BGS extrapolation.'),sort_keys=True,indent=2))
