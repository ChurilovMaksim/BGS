"""Independent actual mixed compatible-fiber traces + exact full integer closure, not a single fiber."""
from itertools import product
from collections import Counter
import math,json
import numpy as np
from scipy.linalg import expm
T=np.array([[3,2],[4,3]],dtype=np.int64);eye=np.eye(2,dtype=np.int64);rng=np.random.default_rng(41331);cc=Counter();ee={};ng=Counter()
def ck(k,t):
 if not t:raise AssertionError(k)
 cc[k]+=1
def err(k,x,tol=4e-11):
 r=float(np.max(abs(x)));ee[k]=max(ee.get(k,0),r);ck(k,r<tol)
def w(x,y):return int(x[0])*int(y[1])-int(x[1])*int(y[0])
def polwords(P):
 out=[]
 for pseq in product(*[list(Pj) for Pj in P]):
  out.append((tuple(np.array(u) for u in pseq),np.prod([Pj[u] for Pj,u in zip(P,pseq)])))
 return out
def ends(seq):
 d=np.zeros(2,dtype=np.int64)
 for p in seq:d=T@d+p
 return d
def integergram(N,P,R):
 A=eye-np.linalg.matrix_power(T,len(P));det=round(np.linalg.det(A));adj=np.array([[A[1,1],-A[0,1]],[-A[1,0],A[0,0]]],dtype=np.int64)
 ans=0j;closed=0
 for seq,u in polwords(P):
  e=ends(seq)
  for sq,v in polwords(R):
   yz=adj@(e-ends(sq))
   if any(yz%det):continue
   x=yz//det;x0=x.copy();phase=0
   for p,q in zip(seq,sq):
    z=T@x;phase+=w(p,z)+w(p+z,-q);x=z+p-q
   ck('integer_full_mixed_chronology_exact_closed_site',np.array_equal(x,x0));closed+=1
   ans+=u*np.conj(v)*np.exp(-1j*np.pi*(phase%(2*N))/N)
 return ans,closed
def fiber_params(m,N):
 tm=np.linalg.matrix_power(T,m);K=tm-eye;det=abs(round(np.linalg.det(K)))
 aa=np.array([(i,j) for i in range(det) for j in range(det) if np.all((np.array([i,j])@K)%det==0)]);ck('all_return_characters_no_single_fiber',len(aa)==det)
 x=np.arange(N);I=np.eye(N);ds=np.array(list(product(x,x)));anchor=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N))
 def W(d):
  u,v=map(int,d);return np.roll(np.diag(np.exp(2j*np.pi*(v*x)/N)),u,axis=0)*np.exp(1j*np.pi*(u*v%(2*N))/N)
 Ws=np.array([W(d) for d in ds]);TWs=np.array([W(tm@d) for d in ds]);hst=TWs@anchor@Ws.conj().transpose(0,2,1);s0=(ds@(tm-eye).T);ccs=np.exp(2j*np.pi*aa@s0.T/(det*N));M=np.einsum('af,fij->aij',ccs,hst,optimize=True)/N**2
 M/=np.linalg.norm(M,axis=(1,2))[:,None,None]/np.sqrt(N)
 err('constructed_true_compatible_metaplectic_is_unitary',M.conj().transpose(0,2,1)@M-I,3e-10)
 for d in [(1,0),(0,1),(2,-3)]:
  td=tm@d;W0=np.exp(2j*np.pi*(aa@d)/(det*N))[:,None,None]*W(d);W1=np.exp(2j*np.pi*(aa@td)/(det*N))[:,None,None]*W(td)
  err('two_canonical_generators_and_extra_Weyl_rebased_all_character_fibers',M@W0-W1@M,3e-10)
 return W,aa,det,M
for N in [3,5,7]:
 for m in [1,2,3]:
  W,aa,D,M=fiber_params(m,N);ts=[np.linalg.matrix_power(T,m-1-j) for j in range(m)]
  def roots(P):
   MAT=np.broadcast_to(np.eye(N),(D,N,N)).copy().astype(complex)
   for cand,U in zip(P,ts):
    A=0
    for d,cf in cand.items():
     td=U@d;A=A+cf*np.exp(2j*np.pi*aa@td/(D*N))[:,None,None]*W(td)
    MAT=A@MAT
   return np.trace(MAT@M,axis1=1,axis2=2)
  # This is NOT a shared random Fourier draw: each shore has independent chronological words/coefs.
  for trial in range(7):
   alphabet=[(0,0),(1,0),(-1,1),(0,-1),(7,0),(-2,3)]
   P=[];R=[]
   for j in range(m):
    ens=[tuple(rng.choice(len(alphabet),3,replace=False)) for _ in range(2)]
    P.append({alphabet[h]:rng.normal()+1j*rng.normal() for h in ens[0]});R.append({alphabet[h]:rng.normal()+1j*rng.normal() for h in ens[1]})
   Z,Y=roots(P),roots(R);fib=np.vdot(Y,Z)/D;full,cl=integergram(N,P,R)
   err('full_physical_return_fiber_bilinear_gram_vs_independent_integer_diagonal',fib-full,2e-9)
   err('Gram_linear_on_LEFT_separate_shore_phase',np.vdot(Y,1j*Z)/D-1j*full,2e-9)
   if abs(Z[0]*Y[0].conj()-full)>.01:ng['single_zero_fiber_does_not_equal_true_winding_state_Gram']+=1
   if abs(abs(Z)@abs(Y)/D-abs(full))>.01:ng['discarding_affine_chirp_phase_is_false']+=1
   if cl==0:err('closed_integer_compatibility_is_not_guessed',fib,2e-9)
# True integer raw alphabet, weighted finite section with the common commutator formed by sin BEFORE summation
r=lambda v:abs(v[0])+abs(v[1])/np.sqrt(2)
wt=lambda v:np.exp((abs(v[0]-v[1]/np.sqrt(2))-abs(v[0]+v[1]/np.sqrt(2)))/16)
R={0:4,-1:2,1:2,-6:-1,6:-1,-7:-2,7:-2,-8:-1,8:-1};raw={}
for x,y in product(range(-10,11),range(-1,2)):
 k=R.get(x,0);a,b=(2000*(abs(x)==7)+100*k-400*(x==0),5*(R.get(x+1,0)-R.get(x-1,0))) if y==0 else (-3*k,-4*y*k)
 if a or b:raw[(x,y)]=complex(a,b)/4000
# Physical odd midpoint gauge, independent full raw finite matrix and its differentiated native kick.
plane={p:(-1 if p[0]*p[1]%2 else 1)*v for p,v in raw.items()}
for ngauge in [17,41,43,83]:
 xg=np.arange(ngauge);ig=pow(2,-1,ngauge)
 def wg(p,modular):
  u,v=map(int,p)
  scal=np.exp(2j*np.pi*((ig*u*v)%ngauge)/ngauge) if modular else np.exp(1j*np.pi*((u*v)%(2*ngauge))/ngauge)
  return np.roll(np.diag(np.exp(2j*np.pi*(v*xg%ngauge)/ngauge)),u,axis=0)*scal
 hraw=sum(cf*wg(p,True) for p,cf in raw.items());hp=sum(cf*wg(p,False) for p,cf in plane.items())
 err('whole_true_native_raw_hamiltonian_equals_gauged_midpoint_hamiltonian',hraw-hp,3e-13)
 err('whole_true_gauged_mark_is_Hermitian',hp-hp.conj().T,3e-13)
 hbad=sum(cf*wg(p,False) for p,cf in raw.items());ng['mixing_raw_labels_and_plane_cocycle_changes_native_operator']+=int(np.linalg.norm(hbad-hraw)>.001)
 for q in [(1,0),(0,1),(3,-2),(7,4),(-4,-5),(9,2)]:
  q0=wg(q,False);z=1j*ngauge*(hraw@q0-q0@hraw)
  z1=sum(2*ngauge*cf*np.sin(np.pi*w(p,q)/ngauge)*wg(np.add(p,q),False) for p,cf in plane.items())
  err('nonzero_native_commutator_from_explicit_raw_matrix_vs_plane_differentiation',z-z1,2e-11)
  ng['raw_plane_gauge_mismatch_visible_in_nonzero_chronology']+=int(np.linalg.norm(z-1j*ngauge*(hbad@q0-q0@hbad))>.001)
 for ell in [0,1,2,3]:
  ts=np.linalg.matrix_power(T,ell)
  ck('bare_flight_exactly_preserves_odd_gauge_in_both_basis_conventions',all((int(p[0])*int(p[1])-int((ts@p)[0])*int((ts@p)[1]))%2==0 for p in raw))
raw=plane
c0=sum(abs(v)**2 for v in raw.values());c1=sum(v*np.conj(raw.get(tuple(T@p),0)) for p,v in raw.items()).real
err('native_bare_two_nearest_covariance_rate',np.array([c0,c1])-np.array([6603300,-56])/4000**2)
# take box sufficiently large to include all raw one-step genuine returns; no assertion it is the infinite operator
rad=10.4;ds=[(0,0)]+[d for d in product(range(-11,12),range(-16,17)) if d!=(0,0) and r(d)<=rad];idx={v:i for i,v in enumerate(ds)};n=len(ds);eyeR=np.eye(n);weights=np.array([wt(x) for x in ds]);Ts=0*eyeR;rr=np.array([r(x) for x in ds])
for i,x in enumerate(ds):
 y=tuple(T@x)
 if y in idx:Ts[idx[y],i]=wt(y)/wt(x)
def mat(N):
 L=np.zeros((n,n),complex);R=0*L;C=0*L
 for j,x in enumerate(ds):
  for p,cf in raw.items():
   y=(p[0]+x[0],p[1]+x[1])
   if y not in idx:continue
   i=idx[y];ph=np.pi*w(p,x)/N;ratio=weights[i]/weights[j];L[i,j]+=cf*np.exp(-1j*ph)*ratio;R[i,j]+=cf*np.exp(1j*ph)*ratio
   C[i,j]+=2*N*cf*np.sin(ph)*ratio
 return L,R,C
for N in [41,41**4,41**17,41**26]:
 L,R,C=mat(N);ck('genuine_stable_commutator_not_N_times_absolute_letters',max(np.sum(abs(C),axis=0)-400*rr)<1e-10)
 for tau in [-1e-16,1e-80,1e-16]:
  # analytic exponential-minus-identity remainder at tiny tau without subtraction cancellation
  Y=tau*C+tau**2/2*(C@C)+tau**3/6*(C@C@C);diff=Y@Ts
  for i in range(n):
   ck('native_weighted_column_physical_bound_resolves_tau_1e_minus_80',np.sum(abs(diff[:,i]))<=4800*abs(tau)*rr[i]*np.exp(-rr[i]/25)*(1+1e-12)+1e-106)
  ck('true_stable_vacuum_column_and_row',np.linalg.norm(diff[0])==0 and np.linalg.norm(diff[:,0])==0)
 if N!=41:continue
 tau=1e-16;Q=expm(tau*C)@Ts;a=L[:,0];D=Q.copy();D[0,0]=0
 for m in [10,13,16]:
  pp=[np.eye(n)]
  for i in range(1,2*m+12):pp.append(Q@pp[-1])
  A=1j*L@Q;B=-1j*R@Q;AB=L@R@Q;K=np.trace(pp[m])
  def tr2(p,a,q,b):return np.sum((p@a).T*(q@b))
  val=np.zeros((m,m),complex)
  for j in range(m):
   for j2 in range(m):
    gap=(j2-j)%m
    xy=np.trace(AB@pp[m-1]) if gap==0 else tr2(A,pp[m-1-gap],B,pp[gap-1])
    val[j,j2]=xy/K-np.trace(A@pp[m-1])*np.trace(B@pp[m-1])/K**2
  g=c0*np.eye(m)+c1*(np.roll(np.eye(m),1,axis=0)+np.roll(np.eye(m),-1,axis=0));err('analytic_true_finite_mixed_logHessian_all_chronological_pairs',val-g,4e-11)
  ck('true_complex_Fisher_matrix_is_psd_with_colored_symbol',min(np.linalg.eigvalsh(val.real))>.41 and max(np.linalg.eigvalsh(val.real))<.416)
  wv=np.exp(2j*np.pi*np.arange(m)[:,None]*np.arange(m)/m)/np.sqrt(m)
  err('circulant_frequency_replay_clock_norm',wv.conj().T@val@wv-np.diag(c0+2*c1*np.cos(2*np.pi*np.arange(m)/m)),4e-11)
for m in [15,34,41,95,306]:
 ti=np.arange(m)/m
 for hz in [0,1,3]:
  h=np.cos(2*np.pi*hz*ti);g=c0*h+c1*(np.roll(h,1)+np.roll(h,-1))
  err('continuous_smooth_profile_exact_real_Riemann_normalization',h@g/m-(c0+2*c1*np.cos(2*np.pi*hz/m))*(1 if hz==0 else .5))
 if m%2==0:
  h=(-1.)**np.arange(m);ng['alternating_profile_cannot_use_constant_frequency_variance']+=int(abs((c0*h+c1*(np.roll(h,1)+np.roll(h,-1)))@h/m-(c0+2*c1))>1.e-5)
# Fourier / isometry net point: singular and rank-deficient Gram matrices included
for n0 in [2,3,6]:
 for rank in [1,2]:
  X=rng.normal(size=(rank,n0))+1j*rng.normal(size=(rank,n0));X/=np.linalg.norm(X,axis=0);Gram=X.conj().T@X
  eig,V=np.linalg.eigh(Gram);sq=(V*np.sqrt(np.maximum(eig,0)))@V.conj().T
  err('parameter_net_Gram_matched_including_rank_deficient',sq.conj().T@sq-Gram,3e-11)
for key in ng:ck('adverse_'+key,ng[key]>1)
print(json.dumps({'total':sum(cc.values()),'counts':cc,'max_errors':ee,'counterexamples':ng,'scope':'Independent fixed plane families/explicit compatible monodromies, true two-sided characters, weighted finite Hessians; not an infinite-operator proof or unweighted spectral law.'},sort_keys=True,indent=2))
