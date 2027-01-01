import sys,json,hashlib,itertools,math
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
import numpy as np
from scipy.linalg import expm
ROOT=Path(__file__).resolve().parents[2];D=ROOT/'paired_rank_jan1';rng=np.random.default_rng(285105);C=Counter();diag={}
def ck(n,b):C[n]+=1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
def st(A):return A.swapaxes(-1,-2).conj()
def hs(A):return np.vdot(A,A).real
def haar(n):
 Q,R=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));z=np.diag(R);return Q*(z/abs(z))[None,:]
for p,h in [('multiscale_schmidt_min_entropy_addendum.md','28561035b4be44067eccf4fee2ffe9d3572ad48e46808b3df5b7afa483289436'),('native_multiscale_bott_schmidt_dimension.md','3441f6b97bdcc758db950074794a98b81776cc6065f40ebc3e551948762a03c7')]:ck('source_binding',hashlib.sha256((D/p).read_bytes()).hexdigest()==h)
# Actual pure states on a 13|24 pairing, U=U1*U3 and conjU on other side. Highly nonnormal coefficient matrices and true correlated probes.
for a,b in ((2,2),(2,3),(3,3),(3,4)):
 n=a*b
 for rep in range(25):
  U0,V0=haar(n),haar(n);coefs=np.sort(rng.random(n))[::-1]
  if rep%4==0:coefs[n//2:]=0
  if rep%4==1:coefs[:n//2]=1
  if rep%4==2:coefs=np.geomspace(1,1e-10,n)
  coefs/=np.linalg.norm(coefs);X=U0@np.diag(coefs)@st(V0);rho=X@st(X)
  # actual one-side marginal via exact normalized amplitude representation
  ck('true_marginal_eigenvalues',np.max(abs(np.linalg.eigvalsh(rho)[::-1]-coefs**2))<1e-10)
  w=rng.dirichlet(np.ones(5));U=[np.kron(haar(a),haar(b)) for z in range(len(w))]
  p=sum(s*abs(st(U0)@v@U0)**2 for s,v in zip(w,U));t=sum(s*hs(v@X@st(v)-X) for s,v in zip(w,U));beta2=coefs**2
  E=np.sum(p*(coefs[:,None]-coefs[None,:])**2);TV=np.sum(p*abs(beta2[:,None]-beta2[None,:]));cross=[p[:d,d:].sum() for d in range(1,n)]
  ck('nonreversible_bistochastic_kernel',np.max(abs(p.sum(0)-1))+np.max(abs(p.sum(1)-1))<1e-12)
  ck('actual_dilation_energy_bound',E<=2*t+1e-12)
  ck('actual_TV_bistochastic_Cauchy',TV<=2*np.sqrt(E)+1e-12)
  md('maximum_nonreversed_TV_to_sqrt_true_defect',TV/np.sqrt(t));ck('exact_layercake_full_flow',abs(TV-2*np.dot(np.diff(beta2)*-1,cross))<1e-11)
  for D0 in (1,max(1,n//3),n-1):
   for Dcap in range(D0,n):
    beta=min(cross[d-1]/min(d/D0,1) for d in range(1,Dcap+1))
    near=beta2[:D0].mean()-beta2[Dcap]
    ck('clipped_rank_boundary_sum',TV>=2*beta*near-1e-11)
    ck('ranked_plateau_telescope',abs(sum((beta2[d-1]-beta2[d])*min(d/D0,1) for d in range(1,Dcap+1))-near)<1e-11)
    for k in range(1,Dcap+1):
     ck('simultaneous_order_statistics',beta2[:k].sum()<=max(k,D0)*(1/(Dcap+1)+np.sqrt(2*t)/beta)+1e-11)
  Bmax=beta2[0];neg=(coefs.sum()**2-1)/2
  ck('actual_pure_negativity_from_max_Schmidt_weight',neg>=(1/Bmax-1)/2-1e-12)
  # Direct partial transpose eigenvalues verify expression, including tied spectra and exact zero.
  if rep<5:
   v=X.reshape(-1);den=np.outer(v,v.conj()).reshape(n,n,n,n);pt=den.transpose(0,3,2,1).reshape(n*n,n*n)
   z=np.linalg.eigvalsh(pt);ck('true_partial_transpose_negativity',abs(-z[z<0].sum()-neg)<1e-9)
# Sharp plateau code, all unit vectors satisfy identical max weight; arbitrary paired local rays.
for logical in (2,3,5):
 for d in (2,3,4):
  nA=logical*d;nB=d;Phi=np.eye(d).reshape(-1)/np.sqrt(d);J=np.column_stack([np.kron(np.eye(logical)[:,i],Phi) for i in range(logical)])
  P=J@st(J);ck('code_isometry',np.max(abs(st(J)@J-np.eye(logical)))<1e-12)
  # local basis rotations make rays generically entangled inside internal tensor decomposition
  Q=np.kron(haar(nA),haar(d));J=Q@J;P=J@st(J)
  for r in range(30):
   x=haar(logical)[:,0];s=np.linalg.svd((J@x).reshape(nA,nB),compute_uv=False)
   ck('uniform_all_code_pure_weight',abs(max(s)**2-1/d)<1e-12)
   v=haar(nA)[:,0];u=haar(d)[:,0];z=np.kron(v,u);p=np.vdot(z,P@z).real/logical
   ck('normalized_code_product_observer',p<=1/(d*logical)+1e-12)
  # Equality realized by product aligned with a Schmidt branch of any fixed code vector.
  U,s,V=np.linalg.svd(J[:,0].reshape(nA,nB),full_matrices=False);z=np.kron(U[:,0],V[0,:]);ck('sharp_product_ray_weight',abs(np.vdot(z,P@z).real/logical-1/(d*logical))<1e-12)
# Bell mixture negative control: pure negativity cannot be convexly lower bounded for arbitrary mixing.
Phi=np.eye(2).reshape(-1)/np.sqrt(2);bell=[np.kron(np.eye(2),u)@Phi for u in (np.eye(2),np.array([[0,1],[1,0]]),np.diag([1,-1]),np.array([[0,-1],[1,0]]))];rho=sum(np.outer(v,v.conj()) for v in bell)/4
ck('convex_pure_negativity_does_not_lower_bound_mixture',np.max(abs(rho-np.eye(4)/4))<1e-12 and min(np.linalg.eigvalsh(rho.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)))>0)
# Exact dyadic choice in the stated all-rank domain, integer sampler including endpoint N/100.
for N in (10**5,10**9,10**15,10**30,10**60):
 # use high precision exact denominator power comparison k^10000<=N^4999
 maxk=1
 while (2*maxk)**10000<=N**4999:maxk*=2
 d0=1
 # choose sample ranks and dyadic thresholds; avoid expensive exact irrational ceil via high-precision decimal.
 from decimal import Decimal,getcontext,ROUND_CEILING
 getcontext().prec=100;d0=int((Decimal(N)**Decimal('.0002')).to_integral_value(rounding=ROUND_CEILING));D=N//100
 for d in sorted(set([1,2,d0,max(1,d0-1),d0+1,D,D-1]+[max(1,N//(16*2**(2*j))) for j in range(1,min(maxk.bit_length(),25))])):
  if d>D:continue
  k=1
  while 2*k<=maxk and 16*d*(2*k)**2<=N:k*=2
  area=F(k*k,N);ck('full_linear_rank_domain_dyadic_upper',area<=F(1,16*d))
  ck('actual_rank_tuned_absolute_area_lower',area>=F(1,64*max(d,d0)))
  ck('max_dyadic_legal_by_next_scale',2*k>maxk or 16*d*(2*k)**2>N)
print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':C,'diagnostics':diag},indent=2,sort_keys=True))
