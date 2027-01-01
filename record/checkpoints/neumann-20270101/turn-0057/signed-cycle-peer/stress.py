import sys,json,hashlib,itertools,math
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
from collections import Counter,deque
from fractions import Fraction as F
import numpy as np
import mpmath as mp
from scipy.linalg import schur,expm,block_diag,polar
ROOT=Path(__file__).resolve().parents[2];D=ROOT/'paired_rank_jan1';HERE=Path(__file__).parent
rng=np.random.default_rng(515167);C=Counter();diag={}
def ck(n,b):C[n]+=1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
def st(A):return A.swapaxes(-1,-2).conj()
def hs(A):return np.vdot(A,A).real
def haar(n):
 Q,R=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));z=np.diag(R);return Q*(z/abs(z))[None,:]
def pq(A):
 Q,R=np.linalg.qr(A);z=np.diag(R);phase=z/abs(z);return Q*phase[None,:],phase[:,None].conj()*R
for p,h in [(D/'native_signed_half_cyclic_schur_word_frame.md','516e7e4657d1c62bdc568be9e1abbf2141e2953245617d4af9b399c28885b5f5'),(HERE/'prerequisites/anti-return.md','04f42149d3ec8cda649b9f629240b00deef1940384dfdcacf29d9d5bf38f9b0a'),(HERE/'prerequisites/deformed.md','ff4dcfdc7c8655ab6e7a71b1dc0fd1002903470a00ade957a8b2c767537bc73a'),(D/'paired_trace_bridge_prerequisite.md','be9393102c86c70d47304ef3b551f6f93bc29ca05ee5fdb773b0b8d6524fb0ea')]:
 ck('source_binding',hashlib.sha256(p.read_bytes()).hexdigest()==h)
# Actual unitary mixtures with positive zero atom, independently noncommuting P,Q,
# in paired traceless adjoint tensor for physical n=2 and ordinary arbitrary-unitary examples.
def ad(U):
 n=len(U);E=np.eye(n*n,dtype=complex);I=np.eye(n).reshape(-1)/np.sqrt(n)
 # Fixed orthonormal complement to identity (row-major vectorization).
 lead=np.column_stack([I,E[:,1:]]);V=np.linalg.qr(lead)[0][:,1:];return st(V)@np.kron(U,U.conj())@V

def swap(n):return np.eye(n*n)[np.arange(n*n).reshape(n,n).T.reshape(-1)]
def product(A):
 P=np.eye(len(A[0]),dtype=complex)
 for a in A:P=a@P
 return P

def check_frame(A,B,G,P,Q,w,Sigma,F0,T):
 r=F0.shape[1];m=len(A);Fj=[F0];R=[];err=[]
 prev=np.ones(r)
 for i in range(m):
  f,t=pq(A[i]@Fj[-1]);Fj.append(f);R.append(t)
  ck('positive_unpivoted_reduced_QR',np.max(abs(np.diag(t).imag))<1e-11 and min(np.diag(t).real)>0 and np.linalg.norm(t,2)<=1+1e-9)
  e=sum(p*np.sum(abs(b@Fj[-2]-f)**2,axis=0) for p,b in zip(w,B[i]));err.append(e)
  ck('true_mean_vector_defect_each_column',np.max(abs(e-2*(1-np.diag(t).real)))<2e-10)
  prev*=np.diag(t).real
 V=st(F0)@Sigma@Fj[-1];ph=np.diag(T)/abs(np.diag(T));want=np.diag(ph)
 ck('closed_flag_unitary_diagonal_not_assumed_normal',np.max(abs(V-want))<2e-8)
 ck('exact_endpoint_per_column_phases',np.max(abs(Sigma@Fj[-1]-F0@want))<2e-8)
 ck('exact_product_positive_diagonal',np.max(abs(prev*ph-np.diag(T)))<2e-8)
 ck('exact_partial_signed_eigensum',abs(np.trace(T)-np.sum(ph*np.prod(1-np.array(err)/2,axis=0)))<2e-8)
 ck('log_error_budget_all_columns',np.all(np.sum(err,axis=0)<=-2*np.log(abs(np.diag(T)))+2e-8))
 # Negative control: zero-atom transports alone do not generally close selected phase flag.
 D=[q@p for q,p in zip(Q,P)];wrong=Sigma@product(D)@F0-F0@want
 md('max_unshifted_endpoint_wrong_norm_frobenius',np.sqrt(hs(wrong)))
 # Nonwrapping common windows, include all atom mean and actual pulled-back G.
 E=np.mean(err,axis=1);p0=w[0]
 for L in {1,2,min(5,m),m}:
  if L>m:continue
  for j in range(m-L+1):
   Sj=sum(E[j:j+L]);H=np.eye(len(A[0]),dtype=complex)
   for a in range(L):
    z=j+a
    ck('true_zero_atom_pays_transport',hs(D[z]@Fj[z]-Fj[z+1])/r<=E[z]/p0+1e-10)
    cost=sum(p*hs((g-np.eye(len(g)))@P[z]@Fj[z])/r for p,g in zip(w,G[z]))
    ck('mean_loop_defect_bound',cost<=4*E[z]/p0+1e-9)
    ck('coherent_unshifted_window_telescope',hs(H@Fj[j]-Fj[z])/r<=L*Sj/p0+1e-9)
    J=P[z]@H
    pull=sum(p*hs((st(J)@g@J-np.eye(len(g)))@Fj[j])/r for p,g in zip(w,G[z]))
    ck('common_frame_all_clocks_pulled_back_loop_bound',pull<=16*L*Sj/p0+1e-9)
    md('max_window_ratio_bound',pull/(L*Sj/p0+1e-30))
    H=D[z]@H
  a=np.array([sum(E[j:j+L]) for j in range(m-L+1)])
  ck('rolling_window_total_at_most_L_times_total',sum(a)<=L*sum(E)+1e-9)

for n in (2,3,7):
 for rep in range(10):
  physical=n==2;d=(n*n-1)**2 if physical else n
  sig=swap(n*n-1) if physical else haar(d)
  def unit():return np.kron(ad(haar(n)),ad(haar(n))) if physical else haar(n)
  def local(scale):
   def q(n):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return expm(1j*scale*(a+st(a))/(4*np.sqrt(n)))
   return np.kron(ad(q(n)),ad(q(n))) if physical else q(n)
  m=(3,5,8)[rep%3];w=np.array([.1,.2,.3,.4]) if rep%2 else np.array([.5,.1,.15,.25]);G=[];P=[];Q=[];B=[];A=[]
  for j in range(m):
   P.append(unit());Q.append(unit());G.append([np.eye(d)]+[local(.15+.3*(rep%3)) for k in range(3)])
   B.append([Q[-1]@g@P[-1] for g in G[-1]]);A.append(sum(p*b for p,b in zip(w,B[-1])))
  K=sig@product(A);T,V,r=schur(K,output='complex',sort=lambda x:x.real>0)
  if r==0:T,V,r=schur(K,output='complex',sort=lambda x:x.real<0)
  check_frame(A,B,G,P,Q,w,sig,V[:,:r],T[:r,:r]);ck('all_eigenvalues_reproduce_signed_trace',abs(np.trace(K)-np.trace(T))<1e-9)
# Explicit repeated algebraic multiplicity, highly nonnormal Jordan and null eigenvalues.
# Contraction realized as a two-unitary mean, so zero atom is exact unshifted unitary.
for d in (4,6,9):
 for rep in range(5):
  U=haar(d);Sig=haar(d);T=np.diag(np.array([.56+.08j]*(d-2)+[.11j,0],complex))
  for j in range(d-2):T[j,j+1]=.14
  K=U@T@st(U);M=st(Sig)@K
  W,s,Vh=np.linalg.svd(M);D0=W@np.diag(s+1j*np.sqrt(1-s*s))@Vh;D1=W@np.diag(s-1j*np.sqrt(1-s*s))@Vh
  Q=[np.eye(d)];P=[D0];G=[[np.eye(d),D1@st(D0)]];B=[[D0,D1]];A=[M];w=[.5,.5]
  # m=1, check any initial repeated partial multiplicity (avoid numerical spectral reordering at Jordan).
  for r in range(1,d):check_frame(A,B,G,P,Q,w,Sig,U[:,:r],T[:r,:r])
  ck('zero_eigenvalues_omitted_trace_not_QR_normalized',abs(np.trace(K)-np.trace(T[:-1,:-1]))<1e-10)
# Exact rational anti-root finite group, anti shifts unlike periodic shifts, all group permutations.
B=np.array([[3,-2],[-4,3]],dtype=object);I2=np.eye(2,dtype=object)
for h in range(1,7):
 M=np.linalg.matrix_power(B,h)+I2;det=int(M[0,0]*M[1,1]-M[0,1]*M[1,0]);adj=np.array([[M[1,1],-M[0,1]],[-M[1,0],M[0,0]]],dtype=object)
 roots={(0,0)};queue=deque(roots);gen=[tuple(int(x%det) for x in adj[:,i]) for i in (0,1)]
 while queue:
  a=queue.popleft()
  for g in gen:
   v=tuple((x+y)%det for x,y in zip(a,g))
   if v not in roots:roots.add(v);queue.append(v)
 ck('exact_anti_root_group_cardinality',len(roots)==abs(det))
 for a in roots:ck('exact_anti_root_membership',all(int(x%det)==0 for x in M@np.array(a,dtype=object)))
 for l in ((1,0),(0,1),(3,-1),(-7,4),(0,0)):
  for c in (0,h//2,h):
   shift=np.linalg.matrix_power(np.array([[3,2],[4,3]],dtype=object),c)@adj@np.array(l,dtype=object)
   ck('exact_homogeneous_localized_shift_group_permutation',{tuple(int((x+y)%det) for x,y in zip(a,shift)) for a in roots}==roots)
   ck('exact_opposite_anti_end_shift',all(int(x%det)==0 for x in M@shift))
# Actual scalar-free ordinary Weyl cocycle at transparent proxy coupling (not a numerical
# verification of tiny literal tau, which is an exact algebraic source check above).
mp.mp.dps=72;L=mp.matrix([[3,-4],[-2,3]]);Li=L**-1;lam=3+2*mp.sqrt(2);ls=1/lam
proj_s=(L-lam*mp.eye(2))/(ls-lam);proj_u=mp.eye(2)-proj_s
S=np.array([[3,2],[4,3]],int);C0=mp.matrix([[0,1],[1,0]])
for n in (3,5,7):
 def W(u,l):
  return np.exp(2j*np.pi*((u*np.arange(n)+u*l/2)%n)/n)[:,None]*np.eye(n)[(np.arange(n)+l)%n]
 def deck(z):return W(-int(z[1]),int(z[0]))
 # Build the metaplectic by one generator eigenvector and transformed shift recursion.
 Z=W(*S[:,0]);X=W(*S[:,1]);v= np.linalg.svd(Z-np.eye(n))[2][-1].conj();M=np.column_stack([np.linalg.matrix_power(st(X),j)@v for j in range(n)])
 for u,l in itertools.product(range(-2,3),repeat=2):ck('actual_scalar_free_bare_Weyl_covariance',np.max(abs(M@W(u,l)@st(M)-W(*(S@np.array([u,l])))))<2e-12)
 def U(x):
  x=L*x;gs={(1,0):.33+0.07j,(0,1):.2-.11j,(1,1):.07+.03j};A=np.zeros((n,n),complex)
  for (u,l),g in gs.items():
   a=g*complex(mp.exp(2j*mp.pi*mp.fmod((u*x[0]+l*x[1])/n,1)))*W(u,l);A+=a+st(a)
  return expm(1j*n*.013*A)@M
 def forw(x,t):
  Q=np.eye(n,dtype=complex)
  for j in range(t):Q=U(x)@Q;x=L*x
  return Q
 def back(x,t):
  Q=np.eye(n,dtype=complex)
  for j in range(t):x=Li*x;Q=st(U(x))@Q
  return Q
 def H(x,z):
  z=mp.matrix(z);s=proj_s*z;u=-proj_u*z;j=22
  return st(forw(x,j))@forw(x+s,j)@deck(z)@st(st(back(x,j))@back(x+u,j))
 for h in (1,2,3):
  # Exact anti-root x=(L^h+I)^-1 a, so closing deck b=a. Signs survive arbitrary lift.
  for b in ([1,-2],[2,1]):
   b=mp.matrix(b);x=(L**h+mp.eye(2))**-1*b
   Kp=st(deck(b))@forw(x,h);Km=st(deck(-b))@forw(-x,h);Sig=swap(n)
   T=Sig@np.kron(Kp,Km)
   for z in ([1,0],[0,1],[1,-1]):
    z=mp.matrix(z);G=np.kron(H(x,z),H(-x,-z));routed=-(L**h)*z;want=np.kron(H(x,routed),H(-x,-routed));wrong=np.kron(H(x,-routed),H(-x,routed))
    got=T@G@st(T); ph=np.vdot(want,got); ph/=abs(ph)
    res=np.linalg.norm(got-ph*want,2);md('max_proxy_physical_anti_swap_routing_error_adjoint_gauge',res);md('max_unremoved_projective_scalar_proxy_error',np.linalg.norm(got-want,2));
    ck('actual_deformed_holonomy_anti_swap_routing_negative_label',res<2e-8)
    pw=np.vdot(wrong,got);pw=pw/abs(pw) if abs(pw)>1e-12 else 1;md('max_wrong_positive_label_even_after_actual_swap',np.linalg.norm(got-pw*wrong,2))
    V=forw(x,h);w=H(L**h*x,L**h*z);ck('exact_all_base_covariance_forward',np.linalg.norm(V@H(x,z)@st(V)-w,2)<2e-8)
    ck('pullback_from_future_center_inverse_boost',np.linalg.norm(st(V)@H(L**h*x,z)@V-H(x,(Li**h)*z),2)<2e-8)
ck('counterexample_wrong_unshifted_closing_frame',diag['max_unshifted_endpoint_wrong_norm_frobenius']>.5)
ck('counterexample_wrong_anti_swap_sign',diag['max_wrong_positive_label_even_after_actual_swap']>.5)
print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':C,'diagnostics':diag},indent=2,sort_keys=True))
