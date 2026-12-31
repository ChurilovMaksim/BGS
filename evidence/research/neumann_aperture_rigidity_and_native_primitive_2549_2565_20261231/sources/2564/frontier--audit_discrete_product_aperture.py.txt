"""Independent multidimensional product-comb compression, centering and crossing replay."""
import hashlib,sys,itertools,json,math
from pathlib import Path
import numpy as np
from collections import Counter
if not __debug__: raise RuntimeError("normal verification required; optimized Python rejected")
C=Counter();E={};z=np.exp;tw=2*np.pi
def ck(n,t):
 if not t: raise AssertionError(n)
 C[n]+=1
def err(n,x,tol):
 m=float(np.max(abs(x)));E[n]=max(m,E.get(n,0));ck(n,m<tol)
def proj(N):
 j=np.arange(N); gs=sum(np.exp(-np.pi*(j+N*l)**2/N) for l in range(-5,5)); g=gs/np.linalg.norm(gs)
 Ws=[];waves=[]
 for a,b in itertools.product(range(N),repeat=2):
  w=np.zeros((N,N),complex);w[(j+a)%N,j]=z(1j*tw*(j+a/2)*b/N)
  Ws.append(w);waves.append(w@g)
 return g,np.array(Ws),np.array(waves)
def kronlist(a,b):
 return np.array([np.kron(v,w) for v in a for w in b])
rng=np.random.default_rng(998233)
for N,d in [(3,2),(5,2),(3,3),(7,1)]:
 g1,W1,V1=proj(N);g=g1;W=W1;V=V1
 for _ in range(d-1):
  g=np.kron(g,g1);W=kronlist(W,W1);V=kronlist(V,V1)
 D=N**d;K=abs(V.conj()@V.T)**2-1/D
 err('actual_product_frame_tight',V.T@V.conj()/D-np.eye(D),5e-14)
 err('single_overall_scalar_removed',K.sum(axis=1),2e-12)
 q=abs(V.conj()@g)**4;q[0]=0
 # Covariance action read directly on arbitrary matrices, retaining actual rank-one frame.
 a=rng.normal(size=(D,D))+1j*rng.normal(size=(D,D));a=(a+a.conj().T)/2
 true=V.T@(K*(V.conj()@a@V.T))@V.conj()/D**2
 via=sum(s*(w@a@w.conj().T) for s,w in zip(q,W))/D
 err('literal_real_field_covariance_vs_Weyl_sum',true-via,2e-13)
 U,s,_=np.linalg.svd(a,full_matrices=True)
 P0=None
 for r in sorted(set([0,1,2,4,min(2**(d+1),D),D//2,D-1,D])):
  P=U[:,:r]@U[:,:r].conj().T;M=V.conj()@P@V.T
  obs=(np.sum(K*abs(M)**2)/D**2).real
  qw=np.einsum('ij,ajk,kl->ail',P,W,P,optimize=True)
  rhs=(q@(abs(qw)**2).sum(axis=(1,2)))/D
  err('genuine_rank_compressed_field_variance',obs-rhs,1e-12)
  lower=((q.sum()+1)/D)*r*r/D-r/D
  ck('finite_compression_floor_with_finite_b0_exact',obs>=lower-1e-12)
  if r==D:err('unnormalized_HS_rank_scaling',obs-q.sum(),1e-12)
 if d>1:
  wsing=abs(V1.conj()@g1)**4;wsing[0]=0;bad=wsing
  for _ in range(d-1):bad=np.kron(bad,wsing)
  ck('zeroing_each_coordinate_separately_is_false',max(abs(bad-q))>.02)
def one(n):
 g=np.arange(n);v=sum(np.exp(-np.pi*(g+n*l)**2/n) for l in range(-3,4));v/=np.linalg.norm(v)
 u=np.array([abs(np.fft.fft(v*np.roll(v,a)))**4 for a in range(n)])
 # omega((a,b),(c,d))=b*c-a*d, opposite sign gives same real part
 s=np.fft.fft2(u);i=np.arange(n);F=s[np.ix_(i,(-i)%n)].T
 return u.sum()/n,np.sum(F*u).real/n**2
for n in [21,33,45,71]:
 alpha,beta=one(n)
 for d in [1,2,3,4,5]:
  D=n**d;M2=alpha**d-1/D
  M4=2*M2**2+beta**d-2*alpha**d/D+1/D**2
  err('native_multidimensional_second_with_separate_finite_DC',M2+1/D-2**(-d),1e-11)
  err('true_tensor_Wick_crossing_to_negative_determinant_power',
      M4-(2*M2**2+0.2**d-2*alpha**d/D+1/D**2),1e-10)
  if d>1:ck('crossing_is_not_a_single_determinant_power',abs(.2**d-2**(-2*d)/1.25)>1e-6)
# Physical tangent Gaussian determinant and nonzero rank-deficient Hessian example.
for d in [1,2,3,4,6]:
 for i in range(25):
  q,_=np.linalg.qr(rng.normal(size=(d,d)));s=rng.normal(size=d);s[-1]=0 if d>=2 else s[-1]
  L=(q*s)@q.T;A=np.block([[np.eye(d),np.zeros((d,d))],[L,np.eye(d)]])
  err('full_dimensional_tangent_shear_normalizer',
   2**d/np.sqrt(np.linalg.det(np.eye(2*d)+A.T@A))-np.prod((1+s*s/4)**(-.5)),1e-12)
  if d>=2:ck('Hessian_rank_loss_is_not_Hessian_zero',np.prod((1+1e12*s*s/4)**(-.5))<.003)
print(json.dumps(dict(total=sum(C.values()),counts=C,max_errors=E,scope="actual product frame at finite odd levels; large-level one-site first two even moments, positive-rank compression and rank-deficient Hessian"),indent=2,sort_keys=True))
