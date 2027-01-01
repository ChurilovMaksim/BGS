import sys,json,hashlib,itertools,math
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
import numpy as np
from scipy.special import betainc
from scipy.integrate import quad
import mpmath as mp
BASE=Path(__file__).resolve().parents[2];D=BASE/'cold_reflection_jan1';rng=np.random.default_rng(41387);C={};diag={}
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
ck('frozen_source',hashlib.sha256((D/'literal_optimal_coherent_transmission_dark_channel_threshold.md').read_bytes()).hexdigest()=='87bc6f7c1e22730b4726b673ba23b3286154542bdcee0d258ec5f964b195d744')
def st(A):return A.swapaxes(-1,-2).conj()
def hs(A):return np.vdot(A,A).real
def haar(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));z=np.diag(r);return q*(z/abs(z))[None,:]
# Actual complete finite physical opening, retain spectators in E and complement R.
for N in (8,13,23,41):
 for m,p,spect in ((2,2,1),(3,2,0),(2,3,1),(1,3,2)):
  d=m+p+spect
  for rep in range(5):
   U=haar(N);# independent random physical basis, U represented in that basis
   for q in (.2+.1j,.6-.3j,.93+.1j):
    M=np.eye(N)-q*st(U);G=np.linalg.inv(M)[:d,:d];S=np.eye(d)-np.linalg.inv(G)
    A=np.arange(m);B=np.arange(m,m+p);R=np.arange(d,N)
    block=lambda i,j:M[np.ix_(i,j)]
    Z=block(A,B)-block(A,R)@np.linalg.solve(block(R,R),block(R,B))
    ck('true_rectangular_spectator_Schur_block',np.max(abs(S[np.ix_(A,B)]+Z))<1e-10)
    pencil=block(np.r_[A,R],np.r_[B,R])
    ck('actual_complementary_rectangular_pencil_rank',np.linalg.matrix_rank(pencil)==len(R)+np.linalg.matrix_rank(S[np.ix_(A,B)]))
    if m==p:
     ck('true_signed_square_pencil_det_with_spectators',abs(np.linalg.det(S[np.ix_(A,B)])-(-1)**p*np.linalg.det(pencil)/np.linalg.det(block(R,R)))<1e-10)
# Full count reference: independent exact beta monomial restriction and p=2 r=.5 high-precision product.
mp.mp.dps=75
for p in (1,2,3,5):
 for r in (.12,.5,.75,.93):
  x=r*r
  for j in (0,1,2,5,11,20):
   full=math.factorial(j)*math.factorial(p-1)/math.factorial(j+p)
   value=quad(lambda u:u**j*(1-u)**(p-1),0,x,epsabs=1e-16)[0]/full
   ck('weighted_Bergman_restricted_monomial_beta_ratio',abs(value-betainc(j+1,p,x))<1e-10)
   if p==2 and r==.5:ck('exact_p2_rhalf_parameter',(3*j+7)/4**(j+2)==betainc(j+1,p,x) or abs((3*j+7)/4**(j+2)-betainc(j+1,p,x))<1e-15)
params=[mp.mpf(3*j+7)/mp.mpf(4)**(j+2) for j in range(100)]
hole=mp.fprod(1-t for t in params);tail=mp.fsum((mp.mpf(3*j+7)/mp.mpf(4)**(j+2) for j in range(100,300)))
prob=1-hole
ck('positive_probability_decimal_certified',mp.mpf('.55941404838')<prob<mp.mpf('.55941404839') and tail<mp.mpf('1e-50'))
diag['p2_rhalf_probability']=str(prob)
# Rectangular near-dark deterministic geometry: column distance argument and singular Lipschitz.
for m,p in ((3,2),(4,2),(6,3),(8,5)):
 for rep in range(100):
  X=(rng.normal(size=(m,p))+1j*rng.normal(size=(m,p)))/np.sqrt(2)
  u,s,v=np.linalg.svd(X,full_matrices=False);a=st(v)[:,-1];j=np.argmax(abs(a));others=np.delete(X,j,axis=1)
  proj=np.eye(m)-others@np.linalg.pinv(others)
  ck('column_span_nearest_condition_no_fixed_input',np.linalg.norm(proj@X[:,j])<=np.sqrt(p)*s[-1]+1e-10)
  ck('projected_complex_dimension_m_minus_p_plus_one',round(np.trace(proj).real)==m-p+1)
  Y=X+.01*(rng.normal(size=(m,p))+1j*rng.normal(size=(m,p)))
  ck('least_singular_Lipschitz_true_operator_norm',abs(np.linalg.svd(Y,compute_uv=False)[-1]-s[-1])<=np.linalg.norm(Y-X,2)+1e-10)
# Finite Gaussian analytic rectangular polynomial: top minor roots generally not shared by all minors.
for rep in range(40):
 # p=2 m=3, degree 3; true coefficient determinant polynomial.
 X=(rng.normal(size=(3,2,4))+1j*rng.normal(size=(3,2,4)))/np.sqrt(2)
 det=lambda i,j:np.convolve(X[i,0],X[j,1])-np.convolve(X[i,1],X[j,0])
 top=det(0,1);alt=det(0,2)
 roots=np.roots(top[::-1])
 for z in roots:
  if abs(z)<.95:
   mat=np.array([[sum(X[i,j,k]*z**k for k in range(4)) for j in range(2)]for i in range(3)])
   ck('square_dark_root_not_rectangular_dark_generically',np.linalg.svd(mat,compute_uv=False)[-1]>1e-7 and abs(sum(alt[k]*z**k for k in range(7)))>1e-7)
print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':C,'diagnostics':diag},indent=2,sort_keys=True))
