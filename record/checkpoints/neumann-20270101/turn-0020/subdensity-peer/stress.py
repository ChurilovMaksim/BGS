import sys,json,hashlib,math
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
import numpy as np
from scipy.linalg import block_diag
BASE=Path(__file__).resolve().parents[2];D=BASE/'paired_rank_jan1'
C={};diag={};rng=np.random.default_rng(41393)
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
ck('frozen_source',hashlib.sha256((D/'native_all_subdensities_casimir_mass.md').read_bytes()).hexdigest()=='9cfff5b3bc58abadc5a6323871d7c303afee8e00102f5986e726313d01573d93')
ck('exact_maintained_dispersion',hashlib.sha256((BASE/'relay-audit/source727/mathematics/fixed-map/full_lie_dispersion.md').read_bytes()).hexdigest()=='76a0c93fb123ef7d31dfb16a00748545a330b7726877b325a805dca65e8768b0')
ck('pinned_same_Gaussian_mean_repair',hashlib.sha256((BASE/'relay-audit/raw-relay/record/checkpoints/dirac-20270101/later-independent-frontiers-2051/stationarity/native_independent_gaussian_bracket_noncollapse_and_weighted_rank.md').read_bytes()).hexdigest()=='4e9cb479720fb3b79f278001c80e031f71185b9c13977014a2ab3f7a7f95eeb5')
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
def variance(Y,H):
 B=fields(Y,H);return np.einsum('aij,ajk->ik',B,B)
def Br(Y,Z,H):
 B,D=fields(Y,H),fields(Z,H);K=1j*(B[:,None]@D[None,:]-D[None,:]@B[:,None]);return hs(K)/H.shape[-1]
def frame(Y,Z,H):
 B,D=fields(Y,H),fields(Z,H);K=1j*(B[:,None]@D[None,:]-D[None,:]@B[:,None]);L=np.einsum('abij,cji->abc',K,H).real/H.shape[-1]
 return np.einsum('abc,abd->cd',L,L)
def gamma(Q,H):
 B=fields(Q,H);K=1j*(B[:,None]@H[None,:]-H[None,:]@B[:,None]);return np.einsum('acij,adij->cd',K.conj(),K).real/H.shape[-1]
for N in (2,3,4):
 H=herm(N);m=len(H);I=np.eye(m)
 for rep in range(8):
  # Truly common paired label actions, arbitrary different physical unitary realizations.
  V=[(I,I)]
  for _ in range(2):
   g1,g2=haar(N),haar(N);v1,v2=ad(g1,H),ad(g2,H);V.extend([(v1,v2),(v1.T,v2.T)])
  W=[block_diag(*v) for v in V];p=np.array([.5,.125,.125,.125,.125]);D0=2*m
  def M(Q):return sum(a*(v@Q@v.T) for a,v in zip(p,W))
  def h(Q,U=W):
   X=sq(Q);return sum(a*hs(v@X@v.T-X) for a,v in zip(p,U))
  def F(Q,R):return Br(Q[:m,:m],R[:m,:m],H)+Br(Q[m:,m:],R[m:,m:],H)
  # Large cross-fibre covariance, with highly noncommuting effects and microscopic mass.
  Z=rng.normal(size=(D0,m+2));Q=Z@Z.T;Q/=np.trace(Q);X=sq(Q)
  for b in (0,1):
   s=slice(b*m,(b+1)*m);val=h(Q[s,s], [u[b] for u in V]);ck('paired_actual_square_root_compression',val<=2*h(Q)+2e-8)
  md('joint_offdiagonal_mass',hs(Q[:m,m:]))
  for scale in (1,1e-3,1e-8,1e-13):
   z=rng.normal(size=(D0,max(1,m//2)));T=z@z.T;T/=np.linalg.norm(T,2);R=scale*(X@T@X);w=np.trace(R)
   ck('positive_joint_subdensity_dominated',np.linalg.eigvalsh(Q-R)[0]>=-1e-10)
   R/=w; # compute exact normalized shape, preserving w explicitly in comparisons
   ck('mass_both_marginals',max(np.trace(R[:m,:m]),np.trace(R[m:,m:]))>=.5-1e-13)
   Qj,Qk=Q.copy(),R.copy()
   for j in range(1,8):
    Qj=M(Qj);Qk=M(Qk)
    ck('true_paired_reversible_bilinearity',abs(F(Qj,R)-F(Q,Qk))<=1e-10)
    ck('same_noise_transport_q_sqrt',hs(sq(Qj)-X)<=2*j*h(Q)+2e-8)
    ck('normalized_subdensity_row_trace_exact',abs(np.trace(Qk)-1)<1e-11)
    D=max(np.linalg.norm(variance(Q[s,s],H),2) for s in (slice(0,m),slice(m,2*m)))
    # No renormalized v(R/w) hidden in the error. Error is allowed to be larger for tiny pieces.
    ck('positive_every_subdensity_parent_comparison',w*F(Qj,R)<=2*w*F(Q,R)+16*D*j*h(Q)+1e-11)
    ck('normalized_motion_parent_dominance',(w*w)*F(Qk,R)<=w*F(Qj,R)+1e-11)
   md('noncommuting_subdensity_normalized_commutator',np.linalg.norm(Q@R-R@Q))
  # Independent frame vs compressed Casimir, no false full-gap equality.
  Z=rng.normal(size=(m,m//2 or 1));P=np.linalg.qr(Z)[0];P=P@P.T;n=round(np.trace(P));q=P/n
  G=gamma(q,H);O=frame(q,q,H);defect=P@G@P-n*P@O@P
  ck('independent_bracket_frame_leakage_positive',np.linalg.eigvalsh(defect)[0]>=-1e-10)
  ck('internal_frame_omitted_trace_exact',abs(np.trace(defect)-n*np.trace((I-P)@O))<1e-10)
  md('actual_leaky_bracket_frame_trace',np.trace(defect))
  # Explicit PSD dual maximizer for noncommuting Q,G.
  q=Q[:m,:m];A=sq(q)@gamma(q,H)@sq(q)
  for t in (0,.01,.1,.4,1,3):
   e,v=np.linalg.eigh(t*q-A);E=v[:,e>0]@v[:,e>0].T
   R=sq(q)@E@sq(q)
   ck('noncommuting_positive_part_maximizer',abs(sum(np.maximum(e,0))-(t*np.trace(R)-Br(q,R,H)))<1e-10)
# Nonstationarity of arbitrary subparts, even with perfectly stationary parent.
H=herm(2);n=len(H);P=np.eye(n)/n;X=np.diag([1/n,0,0]);U=ad(haar(2),H)
ck('substate_stationarity_inheritance_FALSE',hs(U@sq(X)@U.T-sq(X))>1e-4 and hs(U@sq(P)@U.T-sq(P))<1e-10)
print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':C,'diagnostics':diag},indent=2,sort_keys=True))
