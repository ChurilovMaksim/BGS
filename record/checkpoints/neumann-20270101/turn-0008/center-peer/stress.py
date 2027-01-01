import sys,json,hashlib,math,itertools
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
import numpy as np
from scipy.linalg import block_diag
BASE=Path(__file__).resolve().parents[2];D=BASE/'paired_rank_jan1'
C={};diag={};rng=np.random.default_rng(41352)
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
ck('frozen_source',hashlib.sha256((D/'native_table_free_center_and_planar_wick.md').read_bytes()).hexdigest()=='52d090307bbc6aa58fb9f0fce8c76654e6b66f3fb337bcfeefb974380afc7e92')
dc=BASE/'relay-audit/raw-relay/record/checkpoints/dirac-20270101/later-independent-frontiers-2051/stationarity/native_independent_gaussian_bracket_noncollapse_and_weighted_rank.md'
ck('exact_correlated_mean_antecedent',hashlib.sha256(dc.read_bytes()).hexdigest()=='4e9cb479720fb3b79f278001c80e031f71185b9c13977014a2ab3f7a7f95eeb5')
def st(A):return A.swapaxes(-1,-2).conj()
def hs(A):return np.vdot(A,A).real
def sq(A):
 e,v=np.linalg.eigh((A+st(A))/2);return (v*np.sqrt(np.maximum(e,0)))@st(v)
def nuc(A):return np.sum(np.linalg.svd(A,compute_uv=False))
def haar(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));z=np.diag(r);return q*(z/abs(z))[None,:]
def herm(n):
 A=[np.eye(n,dtype=complex)]
 for i in range(n):
  for j in range(i):
   E=np.zeros((n,n),complex);E[i,j]=1;A += [np.sqrt(n/2)*(E+E.T),1j*np.sqrt(n/2)*(E-E.T)]
 for i in range(1,n):A.append(np.diag(np.r_[np.ones(i),-i,np.zeros(n-i-1)]).astype(complex)*np.sqrt(n/(i*(i+1))))
 return np.array(A)
def perturb(B,t):
 N=B.shape[-1];Y=B[1:].copy()
 for j in range(len(Y)):
  Z=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));Y[j]+=t*(Z+st(Z))/(2*np.sqrt(N));Y[j]-=np.trace(Y[j]).real/N*np.eye(N)
 e,v=np.linalg.eigh(np.einsum('aij,bji->ab',Y,Y).real/N)
 return np.concatenate([np.eye(N)[None],np.einsum('ij,jab->iab',(v*e**-.5)@v.T,Y)])
def fields(Y,H):
 return np.einsum('ai,aij->iij',sq(Y),H) if False else np.einsum('ab,aij->bij',sq(Y),H)
def variance(Y,H):
 B=fields(Y,H);return np.einsum('aij,ajk->ik',B,B)
def Br(Y,Z,H):
 B,D=fields(Y,H),fields(Z,H);K=1j*(B[:,None]@D[None,:]-D[None,:]@B[:,None]);return hs(K)/H.shape[-1]
# True repeated Gaussian Wick mean, including rank-one pathological nonzero mean and arbitrary PSD.
for N in (2,3,5):
 H=herm(N)[1:];r=len(H)
 for kind in ('rank1','rank3','full'):
  for rep in range(6):
   T=rng.normal(size=(r,1 if kind=='rank1' else min(3,r) if kind=='rank3' else r));Y=T@T.T;Y/=np.trace(Y)
   B=fields(Y,H);g=haar(N);Bg=g@B@st(g);Q=1j*(B[:,None]@Bg[None,:]-Bg[None,:]@B[:,None]);M=np.trace(Q,axis1=0,axis2=1)
   independent=hs(Q)/N;centered=(hs(Q)+np.vdot(Q,Q.swapaxes(0,1)).real)/N
   ck('centered_repeated_Wick_variance_correct',centered>=-1e-10 and centered<=2*independent+1e-10)
   mm=hs(M)/N;cyc=sum(np.trace(M@Q[i,i]).real/N for i in range(r))
   ck('coherent_mean_trace_cyclicity_exact',abs(mm-cyc)<1e-10)
   mcomm=M@B-B@M;mean_energy=hs(mcomm)/N
   ck('coherent_mean_trace_Cauchy_not_vanish_assumption',mm<=np.sqrt(mean_energy)+1e-10)
   eps=Br(Y,Y,H);op=np.linalg.norm(variance(Y,H),2)
   # Jacobi operator identity on actual arbitrary linear Gaussian instances.
   for _ in range(3):
    z=rng.normal(size=r);w=rng.normal(size=r);A=np.einsum('a,aij->ij',z,B);D=np.einsum('a,aij->ij',w,B);Ag=g@A@st(g)
    C1=1j*(A@Ag-Ag@A);E=D@C1-C1@D
    ck('true_Jacobi_repeated_gaussian_mean_estimate',np.sqrt(hs(E))<=2*np.linalg.norm(A,2)*(np.sqrt(hs(D@A-A@D))+np.sqrt(hs(D@Ag-Ag@D)))+1e-10)
   md('coherent_mean_fraction',mm/(mm+centered+1e-30))
   # Universal bounded variance Gaussian op moment constant loose finite check is not used as native dispersion.
   ck('mean_commutator_energy_control',mean_energy<=100*max(1,op)*np.log(2*N)*(eps+independent)+1e-8)
# Actual subspace overlap and crossed covariance, both dimension orientations and nonflat planes.
for N,d in ((4,2),(6,2),(6,3),(8,2)):
 H=herm(N);dim=N*N
 HV=H.reshape(dim,dim).T/np.sqrt(N)
 for t in (0,.002,.025,.17):
  B=perturb(np.array([np.kron(X,np.eye(N//d)) for X in herm(d)]),t);n=len(B)
  v=B.reshape(n,dim).T/np.sqrt(N);P=v@st(v)
  K=np.einsum('aij,ajk->ik',B,B)/n;k=np.linalg.norm(K,2);tt=hs(K-np.eye(N))/N;s=dim/n
  E=sum(np.kron(X,X.conj()) for X in B)/n
  prod=B[:,None]@B[None,:];T=prod.reshape(n*n,dim).T/(n*np.sqrt(N));Tl=T.reshape(dim,n,n).transpose(0,2,1).reshape(dim,n*n)
  M=T@st(T);cross=Tl@st(T);eps=max(0,np.trace((np.eye(dim)-P)@M).real);beta=2*eps+k*tt
  R,L=np.linalg.eigh((st(HV)@E@HV).real);W=(HV@L[:,R>=.5])@st(HV@L[:,R>=.5]);m=sum(R>=.5);tau=np.trace(P@W).real
  # Exact relative near-angle via left/right leakage, actual row-column multiplication.
  Ls=[np.kron(X,np.eye(N)) for X in B];Rs=[np.kron(np.eye(N),X.T) for X in B]
  lerr=sum(hs(P@A-A@P) for A in Ls)/n;rerr=sum(hs(P@A-A@P) for A in Rs)/n
  ck('left_right_commutator_exact_mean_loss',abs(lerr-2*n*eps)<1e-8 and abs(rerr-2*n*eps)<1e-8)
  ck('direct_relative_E_commutator',hs(P@E-E@P)<=8*k*n*eps+1e-8)
  ck('true_crossed_TFlip_identity',np.max(abs(n*cross-sum(A@P@D for A,D in zip(Ls,Rs))/n))<2e-8)
  ck('true_crossed_nuclear_inside_error',nuc(P@(E-n*cross)@P)<=n*eps+1e-8)
  ck('true_crossed_offplane_nuclear_error',nuc(cross-P@cross@P)<=2*np.sqrt(max(0,eps)*(1+tt))+2e-8)
  ck('true_signed_symmetric_covariance_positive',min(np.linalg.eigvalsh(2*(M-cross)))>-1e-8 and min(np.linalg.eigvalsh(2*(M+cross)))>-1e-8)
  ck('true_table_free_cross_bound',nuc(cross)<=tau/n+2*np.sqrt(s*beta/n)+eps+2*np.sqrt(max(0,eps)*(1+tt))+2e-8)
  if tau>1e-8 and m:
   P0,Q0=(P,W) if n<=m else (W,P);aa,bb=sorted((n,m))
   Y1=(st(HV)@P0@Q0@P0@HV).real/tau;Y2=(st(HV)@Q0@P0@Q0@HV).real/tau
   DD=hs(sq(Y1)-sq(Y2))
   ck('two_overlap_covariance_roots_true_coupling',DD<=2*hs(P@W-W@P)/tau+2e-8)
   PP=(st(HV)@P0@HV).real/aa;QQ=(st(HV)@Q0@HV).real/bb
   F1=Br(Y1,Y2,H);F2=Br(PP,QQ,H)
   ck('bilinear_positive_overlap_independent_bound',F1<=aa*bb/tau**2*F2+2e-8)
   v1=np.linalg.norm(variance(Y1,H),2)
   ck('second_slot_coupling_uses_smaller_variance_bound',Br(Y1,Y1,H)<=2*F1+8*v1*DD+2e-8)
   g=haar(N);u=np.kron(g,g.conj())
   U0=(st(HV)@u@HV).real
   h1=hs(U0@sq(Y1)@U0.T-sq(Y1));h2=hs(U0@sq(Y2)@U0.T-sq(Y2));zz=hs(u@P@st(u)-P)+hs(u@W@st(u)-W)
   ck('actual_overlap_motion_coupling_both_dimension_signs',h1+h2<=8*zz/tau+2e-8)
   ck('scalar_trace_loss_bounded_by_one_over_tau',Y1[0,0]<=1/tau+1e-8)
  # Direct independent product covariance for chosen shortest-chord interiors of lengths l=1,2,3.
  left=lambda X:sum(A@X@st(A) for A in Ls)/n
  Ml=P/n
  for l in range(1,4):
   miss=np.trace((np.eye(dim)-P)@Ml).real
   ck('actual_independent_interior_product_cap',max(np.linalg.eigvalsh(Ml))<=k**(l-1)/n+1e-9)
   eb=np.trace(Ml@E@E).real
   ck('short_chord_interior_energy_bound',eb<=2*k**(l-1)*(2*tau+8*s*beta)/n+2*k*k*miss+2e-8)
   Ml=left(Ml)
# Exact factor Wick moments from index loop permutation independent of author recursion.
def pairings(items):
 if not items:yield [];return
 a=items[0]
 for j,b in enumerate(items[1:]):
  for p in pairings(items[1:j+1]+items[j+2:]):yield [(a,b)]+p
def cycles(perm):
 seen=set();c=0
 for i in range(len(perm)):
  if i not in seen:
   c+=1;j=i
   while j not in seen:seen.add(j);j=perm[j]
 return c
for p in (1,2,3):
 for pairing in pairings(list(range(2*p))):
  par=[0]*(2*p)
  for a,b in pairing:par[a]=b;par[b]=a
  loops=cycles([(par[i]+1)%(2*p) for i in range(2*p)])
  for d in (2,3):
   B=herm(d);n=len(B);val=0j
   for k in itertools.product(range(n),repeat=p):
    word=[None]*(2*p)
    for h,(a,b) in zip(k,pairing):word[a]=word[b]=B[h]
    X=np.eye(d,dtype=complex)
    for W in word:X=X@W
    val+=np.trace(X)/d/n**p
   ck('exact_full_factor_Wick_loop_formula',abs(val-d**(loops-p-1))<2e-8)
# Random cyclic matchings; shortest arc interior always has distinct leaves after removing adjacent chords.
for p in (4,5,7,9,13):
 for _ in range(100):
  l=rng.permutation(np.repeat(np.arange(p),2)).tolist()
  while len(l)>=2:
   hit=next((i for i in range(len(l)) if l[i]==l[(i+1)%len(l)]),None)
   if hit is None:break
   if hit==len(l)-1:l=l[1:-1]
   else:l=l[:hit]+l[hit+2:]
  if not l:continue
  rr=min(((j-i)%len(l)-1,i,j) for i in range(len(l)) for j in range(len(l)) if j!=i and l[i]==l[j])
  a,i,j=rr;inside=[l[(i+h)%len(l)] for h in range(1,a+1)]
  ck('random_shortest_cyclic_crossing_distinct_leaves',a>0 and len(set(inside))==len(inside))
print(json.dumps({'status':'PASS','scope':'Independent exact coherent-Gaussian mean, true overlap coupling and crossed Wick products; native dispersion remains cited input.','counts':C,'total':sum(C.values()),'diagnostics':diag},sort_keys=True,indent=2))
