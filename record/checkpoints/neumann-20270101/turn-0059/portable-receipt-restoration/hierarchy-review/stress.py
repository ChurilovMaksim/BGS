import sys,json,hashlib,math
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
import numpy as np
from scipy.linalg import block_diag
BASE=Path(__file__).resolve().parents[2];D=BASE/'paired_rank_jan1'
C={};diag={};rng=np.random.default_rng(41309)
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
for p,h in [('native_rare_wilson_lie_jordan_hierarchy.md','d097e2ad9fcc2a91e8936e813d22737df0a5e4c6ac8313fb0d090de63fe75fef'),('paired_hierarchy_and_geometric_mirror_clipping.md','8250456c66fbc6f27341da641e664b0b29b718a7160aa787dd894e31ee7c0141'),('paired_rank_physical_prerequisite.md','78661f3606eb60f089657ec06679a598fe76ce10945231fa61b206d7cdadc5ce')]:
 ck('frozen_source',hashlib.sha256((D/p).read_bytes()).hexdigest()==h)
def st(A):return A.swapaxes(-1,-2).conj()
def hs(A):return np.vdot(A,A).real
def sq(A):
 e,v=np.linalg.eigh((A+st(A))/2);return (v*np.sqrt(np.maximum(e,0)))@st(v)
def haar(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));z=np.diag(r);return q*(z/abs(z))[None,:]
def herm(n):
 A=(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))/(2*np.sqrt(n));return A+st(A)
def nuc(A):return np.linalg.svd(A,compute_uv=False).sum()/A.shape[-1]
# Variable shapes and rank-zero Schmidt directions hidden from reader; actual noise
# coupled with nonuniform probabilities. Hermitian dilations singular value inequality.
for d,e in ((2,4),(3,7),(8,3),(7,8),(10,10)):
 for mode in ('arbitrary','thin','almost_exact'):
  for rep in range(10):
   m=4
   p=rng.dirichlet(np.ones(m));A=np.array([herm(e) for j in range(m)])
   A/=np.sqrt(np.linalg.norm(np.einsum('a,aij,ajk->ik',p,A,A),2))
   v=1.
   r=min(d,e);U,V=haar(d),haar(e);s=np.geomspace(1,1e-12,r)
   if mode!='arbitrary':s[2:]=0
   s=s/np.linalg.norm(s);X=U[:,:r]@np.diag(s)@st(V[:,:r])
   B=[]
   for j in range(m):
    if mode=='arbitrary':b=herm(d)*10.**int(rng.integers(-2,9))
    else:
     a=st(V)@A[j]@V
     if mode=='almost_exact':
      # Construct matching active Hermitian blocks with equal top-two Schmidt singular values.
      s[0]=s[1] if r>1 else s[0];s=s/np.linalg.norm(s);X=U[:,:r]@np.diag(s)@st(V[:,:r])
      a[:2,2:]=0;a[2:,:2]=0
      A[j]=V@a@st(V)
     b=np.zeros((d,d),complex);b[:2,:2]=a[:2,:2];
     if d>2:b[2:,2:]=herm(d-2)*1e9
     b=U@b@st(U)
    B.append(b)
   B=np.array(B)
   v=max(1.,np.linalg.norm(np.einsum('a,aij,ajk->ik',p,A,A),2))
   K=np.einsum('a,aij,ajk->ik',p,B,B)
   S=np.concatenate([np.sqrt(p[j])*B[j] for j in range(m)],axis=0);T=np.concatenate([np.sqrt(p[j])*A[j] for j in range(m)],axis=0)
   _,ls,wh=np.linalg.svd(S,full_matrices=False);w=st(wh)
   c=(w*np.minimum(1.,np.sqrt(v)/np.maximum(np.sqrt(v),ls)))@st(w)
   c0=(w*np.maximum(ls-np.sqrt(v),0))@st(w)
   E=np.sum([p[j]*hs(B[j]@X-X@A[j]) for j in range(m)])
   XX=np.kron(np.eye(m),X)
   ck('full_actual_intertwiner_two_Hermitian_blocks',abs(hs(S@X-XX@T)-E)<1e-7*max(1,E) and abs(hs(st(S)@XX-X@st(T))-E)<1e-7*max(1,E))
   # Squared Hilbert-Schmidt is exact sum of entry defects with spectral Lipschitz.
   HS=np.block([[np.zeros((d,d)),st(S)],[S,np.zeros((m*d,m*d))]])
   HT=np.block([[np.zeros((e,e)),st(T)],[T,np.zeros((m*e,m*e))]])
   Z=block_diag(X,XX)
   s1,v1=np.linalg.eigh(HS);s2,v2=np.linalg.eigh(HT);F=lambda t:np.maximum(abs(t)-np.sqrt(v),0)
   W=st(v1)@Z@v2
   actual=hs((s1[:,None]-s2[None,:])*W)
   new=hs((F(s1)[:,None]-F(s2)[None,:])*W)
   ck('rectangular_dilation_both_blocks_energy',abs(actual-2*E)<5e-6*max(1,E))
   ck('true_scalar_Lipschitz_spectral_dilation',new<=actual+1e-6*max(1,actual))
   ck('reader_excess_singular_value_control',hs(c0@X)<=2*E+1e-6*max(1,E))
   bp=c@B@c
   EK=np.einsum('a,aij,ajk->ik',p,bp,bp)
   ck('Hermitian_clipped_readers',np.max(abs(bp-st(bp)))<=1e-7*max(1,np.max(abs(bp))))
   ck('reader_row_cap_no_Schmidt_inverse',np.linalg.norm(EK,2)<=v*(1+1e-5))
   Ep=sum(p[j]*hs(bp[j]@X-X@A[j]) for j in range(m))
   ck('double_clipping_linear_error_not_squared',Ep<=16*E+1e-6*max(1,E))
   md('unclipped_reader_row_over_v',np.linalg.norm(K,2)/v)
   md('clipping_cost_over_original_energy',Ep/max(E,1e-30))
# Exact one-sided non-Hermitian adverse witness (lack of adjoint equality).
for eps in (1e-1,1e-3,1e-6):
 X=np.diag([1.,eps]);A=np.array([[0.,1.],[1.,0.]]);B=X@A@np.linalg.inv(X)
 ck('one_sided_nonHermitian_exact_intertwiner',hs(B@X-X@A)<1e-20)
 ck('one_sided_adjoint_defect_nonzero',hs(st(B)@X-X@A)>10)
 K=st(B)@B;l,w=np.linalg.eigh(K);c=(w*np.minimum(1.,1/np.sqrt(np.maximum(1,l))))@st(w)
 ck('one_sided_clipping_fails',hs(c@B@c@X-X@A)>.1)
# Actual Hermitian nuclear norm bounds for strongly nonflat independent finite ensembles.
for N in (3,7,17):
 for rep in range(20):
  A=np.array([haar(N)@np.diag(np.r_[10.,np.full(N-1,-10./(N-1))])@st(haar(N)) for _ in range(3)])
  # Recompute genuine Hermitian draws with spikes.
  A=[]
  for weight in (1.,10.,1e3):
   U=haar(N);A.append(U@np.diag(np.r_[weight,np.full(N-1,-weight/(N-1))])@st(U))
  A=np.array(A);p=np.array([.7,.29,.01]);A/=np.sqrt(sum(a*hs(b) for a,b in zip(p,A))/N)
  row=np.linalg.norm(np.einsum('a,aij,ajk->ik',p,A,A),2)
  ar=sum(w*nuc(a)**2 for w,a in zip(p,A));energy={-1:0.,1:0.};nuclear={-1:0.,1:0.}
  for i,a in enumerate(A):
   # Fresh independently chosen B ensemble uses new physical rotations, same spectral rarity.
   for j,b in enumerate(A):
    ab=a@b;ba=b@a
    ck('true_nuclear_product_one_parent',nuc(ab)**2<=nuc(a)*np.trace(sq(a@a)@b@b).real/N+1e-10)
    for sign,G in [(-1,1j*(ab-ba)),(1,ab+ba-2*np.trace(ab).real/N*np.eye(N))]:
     ck('physical_traceless_binary_Hermitian',abs(np.trace(G))<1e-10 and hs(G-st(G))<1e-12)
     ck('physical_binary_nuclear_factor4',nuc(G)<=4*nuc(ab)+1e-10)
     energy[sign]+=p[i]*p[j]*hs(G)/N;nuclear[sign]+=p[i]*p[j]*nuc(G)**2
  for sign in (-1,1):ck('independent_ensemble_nuclear_rare_propagation',nuclear[sign]<=16*row*ar+1e-10)
# Order reversing mirror algebra on a genuine bipartite logical/physical tensor, embedding
# exact reader in one of the three complement slots; independent orientations.
for N in (2,3,4):
 x=np.eye(N).reshape(-1)/np.sqrt(N)
 for rep in range(40):
  A,C0=herm(N),herm(N);B,D0=A.T,C0.T
  # Since vec row order, first-factor target A, second-factor reader transpose.
  ck('true_product_reverse_reader',hs((np.kron(A@C0,np.eye(N))-np.kron(np.eye(N),D0@B))@x)<1e-20)
  ck('opposite_order_wrong_for_noncommuting',hs((np.kron(A@C0,np.eye(N))-np.kron(np.eye(N),B@D0))@x)>1e-6)
  G=1j*(A@C0-C0@A);H=1j*(D0@B-B@D0)
  ck('true_Lie_mirror_orientation',hs((np.kron(G,np.eye(N))-np.kron(np.eye(N),H))@x)<1e-20)
  G=A@C0+C0@A-2*np.trace(A@C0).real/N*np.eye(N);H=D0@B+B@D0-2*np.trace(A@C0).real/N*np.eye(N)
  ck('same_traceless_Jordan_scalar_in_reader',hs((np.kron(G,np.eye(N))-np.kron(np.eye(N),H))@x)<1e-20)
print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':C,'diagnostics':diag},indent=2,sort_keys=True))
