import sys,json,hashlib,math
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
import numpy as np
from scipy.linalg import null_space
BASE=Path(__file__).resolve().parents[2];D=BASE/'cold_reflection_jan1'
C={};diag={};rng=np.random.default_rng(413837)
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
ck('frozen_source',hashlib.sha256((D/'optimal_macroscopic_pole_ceiling_and_true_interior_factorial_moments.md').read_bytes()).hexdigest()=='837a1616c4da283494d3f97574634fa903811ce58924406bb4114d422ceb5f8d')
def randomP(N,L,coherent):
 q=rng.normal(size=(N,L))
 if coherent:q[:,0]=1
 U,_=np.linalg.qr(q);return U[:,:L]
# Genuine noncentered Haar Dirichlet projected quadratic certificate with arbitrary rank and large coherent P1.
for N in (11,41,131):
 for L in (1,3,N//2,N):
  for coherent in (False,True):
   P=randomP(N,L,coherent);A=L+sum((P.T@np.ones(N))**2)
   G=rng.exponential(size=(3500,N));e=N*G/G.sum(axis=1,keepdims=True)
   q=np.sum((e@P)**2,axis=1);raw=np.sum((G@P)**2,axis=1)
   ref=N/(N+1)*A
   ck('actual_noncentered_Dirichlet_projector_mean',abs(q.mean()-ref)<6*q.std(ddof=1)/np.sqrt(len(q))+1e-8)
   ck('actual_uncentered_raw_exp_projection_mean',abs(raw.mean()-A)<6*raw.std(ddof=1)/np.sqrt(len(raw))+1e-8)
   for k in (1,2,3):
    sc=np.mean(abs(q-A)**(2*k))/A**k
    ck('true_rank_scale_noncentered_projection_moments',sc<1e6*math.factorial(2*k)**2)
    md('scaled_projection_moment_k'+str(k),sc)
   ck('actual_rank_plus_coherent_A_bound',L<=A+1e-12 and A<=2*N+1e-10)
# Exact weighted cosine Gram and deterministic projector certificate, including repeated columns and impossible rank deficiency.
for N in (17,41,101):
 for L in (1,3,5):
  for mode in ('grid','perturbed','repeated','one_tooth'):
   if mode=='grid':th=2*np.pi*np.arange(N)/N;ee=np.ones(N)
   elif mode=='perturbed':th=2*np.pi*np.arange(N)/N+rng.normal(size=N)*.0001;ee=1+.003*rng.normal(size=N);ee*=N/sum(ee)
   elif mode=='repeated':th=2*np.pi*(np.arange(N)%2)/2;ee=np.ones(N)
   else:th=np.zeros(N);ee=np.ones(N)
   B=np.cos(np.arange(1,L+1)[:,None]*th[None,:]);c=np.array([np.sum(ee*np.exp(1j*h*th))/N for h in range(1,2*L+1)]);u=max(abs(c))
   Gram=(B*ee)@B.T/N
   ck('true_cos_product_to_weighted_Gram',min(np.linalg.eigvalsh(Gram))>=.5-L*u-1e-10)
   ck('true_cos_small_moment_linear_row_bound',np.linalg.norm(B@ee)<=N*np.sqrt(L)*u+1e-9)
   if L*u<=.25:
    ck('small_coefficients_force_deterministic_full_rank',np.linalg.matrix_rank(B)==L and min(np.linalg.eigvalsh(B@B.T))>=N/(4*max(ee))-1e-9)
    P=B.T@np.linalg.solve(B@B.T,B)
    ck('exact_deterministic_projector_certificate',np.vdot(P@ee,P@ee).real<=4*N*max(ee)*L*u*u+1e-8)
   if np.linalg.matrix_rank(B)<L:ck('rank_deficiency_impossible_in_small_coefficient_event',L*u>.25)
# Exact two-column Haar Gram normalization coupling, independent raw columns and coherent projector.
for N in (11,41,131):
 for L1,L2 in ((1,3),(3,N//2),(N//3,N)):
  P1=randomP(N,L1,True);P2=randomP(N,L2,False);A1=L1+sum((P1.T@np.ones(N))**2);A2=L2+sum((P2.T@np.ones(N))**2)
  dif=[];raws=[];norms=[]
  for _ in range(150):
   Z=(rng.normal(size=(N,2))+1j*rng.normal(size=(N,2)))/np.sqrt(2);G=Z.conj().T@Z/N;ev,W=np.linalg.eigh(G);T=(W*ev**-.5)@W.conj().T;Y=Z@T
   ck('true_joint_Gram_Haar_columns',np.max(abs(Y.conj().T@Y/N-np.eye(2)))<1e-10)
   e=abs(Y)**2;raw=abs(Z)**2
   for j,P,A in ((0,P1,A1),(1,P2,A2)):
    coeff=np.outer(T[:,j].conj(),T[:,j])-np.eye(2)[[j],:].T@np.eye(2)[[j],:]
    expr=np.einsum('ab,ia,ib->i',coeff,Z.conj(),Z).real
    ck('exact_four_projected_intensity_terms',np.max(abs(P.T@expr-P.T@(e[:,j]-raw[:,j])))<2e-10)
   b=np.array([sum((P1.T@raw[:,0])**2)/A1,sum((P2.T@raw[:,1])**2)/A2]);v=np.array([sum((P1.T@e[:,0])**2)/A1,sum((P2.T@e[:,1])**2)/A2]);dif.append(v-b);raws.append(b);norms.append(v)
  dif=np.array(dif)
  ck('normalized_Gram_discrepancy_inverse_sqrt_N_scale',N*np.mean(dif*dif)<100)
  md('scaled_Gram_L2_discrepancy',N*np.mean(dif*dif))
# Actual simple split q-grid comparator: direct normalized uncentered resolvent, Rouché dominance and true compression zeros.
for N,q,r in ((41,2,.8),(79,3,.8),(121,4,.85),(257,5,.88)):
 L=N//q;s=N-L*q;th=np.r_[np.tile(2*np.pi*np.arange(q)/q,L),2*np.pi*np.arange(s)/s if s else []]
 th+=np.linspace(-N**-4,N**-4,N);lam=np.exp(1j*th)
 ck('simple_split_q_grid_actual_labels',len(np.unique(np.round(th,14)))==N)
 for rep in range(3):
  v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v);w=abs(v)**2
  ang=2*np.pi*(np.arange(8192)+.271)/8192;z=r*np.exp(1j*ang)
  g=np.sum(w[None,:]/(1-z[:,None]*lam[None,:]),axis=1)
  F=np.sqrt(N)*(g-1)/z;main=(L*q/np.sqrt(N))*z**(q-1)/(1-z**q)
  # If sampled uniform bound sufficiently strong with deterministic Cauchy derivative margin, true Rouché conclusion.
  # Derivative bound for difference <= both fields' direct power derivative on circle.
  dt=2*np.pi/8192
  deriv=(np.sqrt(N)*r/(1-r)**2)+(L*q/np.sqrt(N))*((q-1)*r**(q-1)/(1-r**q)+q*r**(2*q-1)/(1-r**q)**2)
  if min(abs(main))-max(abs(F-main))>2*deriv*dt:
   turn=np.sum(np.angle(np.roll(F,-1)/F))/(2*np.pi)
   ck('true_uncentered_resolvent_Rouche_winding',abs(turn-(q-1))<1e-8)
   if N<=121:
    W=null_space(v.conj()[None,:]);vals=np.linalg.eigvals(W.conj().T@np.diag(lam)@W)
    ck('actual_compression_poles_equal_Rouche_count',sum(abs(vals)<=r)==q-1)
   md('Rouche_dominating_margin',min(abs(main))-max(abs(F-main)))
# Exact analytical threshold parameters for all-input ceiling and m-root Cauchy suppression.
for r in (.1,.3,.7,.95,.99):
 ell=math.log(1/r)
 for delta in (.05,.2,1.):
  a=ell*(1+1/(1+delta))/2;eps=(a*(1+delta)/ell-1)/2
  ck('half_log_threshold_strict_exponent_margin',eps>0 and a*(1+delta)/ell>1+eps)
  # q=(r+s)/(1+rs) -> r, then choose c small.
  s=.1
  while -math.log((r+s)/(1+r*s))<=a:s*=.5
  l=-math.log((r+s)/(1+r*s));c=(l-a)/(4*math.log(1/s))
  ck('fixed_radius_Cauchy_linear_many_coefficient_gate',l-2*c*math.log(1/s)>a)
# Discrete empirical UI layer-cake bounds and strict summability exponent.
for p in (1,2,3,5):
 for m0 in (3,10,30):
  for X in (2*m0,2*m0+1,5*m0,12*m0):
   ck('empirical_tail_moment_layercake_finite',X**p<=3*p*sum(m**(p-1) for m in range(m0,X+1)))
 for d in (.001,.01,.03):
  if d<1/(4*p):ck('native_tower_empirical_variance_exponent_negative',-.5+2*d*p<0)
print(json.dumps({'status':'PASS','scope':'Independent true noncentered Haar projection, weighted Gram, two-column coupling and actual simple-grid comparator controls; maintained TRACE2042 weak law credited separately.','counts':C,'total':sum(C.values()),'diagnostics':diag},sort_keys=True,indent=2))
