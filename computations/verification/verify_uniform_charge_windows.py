"""Finite exact/counterexample controls for operator packets, Schmidt subspaces and spectral cells."""
import sys
if not __debug__:raise SystemExit('REFUSED: optimized interpreter')
import numpy as np,itertools as it,math,random,json
from fractions import Fraction as F
rng=np.random.default_rng(20261230);rg=random.Random(101);C={}
def ck(x,s):
 if not x:raise ValueError(s)
def cnt(k,n=1):C[k]=C.get(k,0)+int(n)
def adj(x):return x.conj().T
def U(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q*np.exp(-1j*np.angle(np.diag(r)))
def hf(n,x):
 if abs(math.remainder(x,1))<1e-12:return 1.
 return (math.sin(math.pi*n*x)/(n*math.sin(math.pi*x)))**2
B=np.array([[3,2],[4,3]],dtype=object);BI=np.array([[3,-2],[-4,3]],dtype=object);L=BI.T
def po(b,ib,t):return np.linalg.matrix_power(b if t>=0 else ib,abs(t))
for h in range(-19,20):
 P=po(B,BI,h);Q=po(L,B.T,h)
 ck(np.array_equal(P.T@Q,np.eye(2,dtype=object)),'dual covariance')
 for k in it.product(range(-3,4),repeat=2):
  x=np.array([rg.randrange(43),rg.randrange(43)],dtype=object)
  ck(np.dot(P@k,Q@x)==np.dot(k,x),'exact transported scalar character')
  cnt('exact_frequency_charge_transport')
# Hyperbolic true integer lattice for the linear orbit comparator, not numerical BGS.
for p in (7,11,13,17,19,23,29,31,37,41,43):
 ih=lambda v:tuple(int(y)%p for y in L@np.array(v,dtype=object))
 left=set(it.product(range(p),repeat=2));orb=[]
 while left:
  v=next(iter(left));o=[];w=v
  while w in left:left.remove(w);o.append(w);w=ih(w)
  ck(w==v,'genuine orbit cycle');orb.append(o)
 for h in range(1,9):
  A=po(L,B.T,h)-np.eye(2,dtype=object)
  det=int(A[0,0]*A[1,1]-A[0,1]*A[1,0])
  fixed=sum(len(o) for o in orb if h%len(o)==0)
  ck(abs(det)%fixed==0,'actual toral fixed-point bound');cnt('exact_fixed_point_kernel_bounds')
 for o in orb:
  d=len(o);t=min(6,d-1)
  if t<1:continue
  # The spectral law of a delta on a d-cycle is exactly the uniform d-grid;
  # centered local arc discrepancy ≤1/d for arbitrary arc endpoints.
  for z in range(8):
   l=F(rg.randrange(340),340);w=F(rg.randrange(380),380)
   actual=F(sum((F(i,d)-l)%1<w for i in range(d)),d)
   ck(abs(actual-w)<=F(1,d),'true orbit spectral arc discrepancy');cnt('exact_comparator_spectral_windows')
  for h in range(1,t+1):
   ck(o[h]!=o[0],'zero short compressed correlation');cnt('exact_shift_autocorrelation')
# Noncommuting positive common cut and moving-bad-directions negative.
for d in (3,7,17,31,53):
 for rep in range(5):
  G=np.diag([0]+[1]*(d-1));E=U(d)
  leak=adj(E)@np.diag(np.r_[.4,np.geomspace(.0001,.01,d-1)])@E
  terms=[U(d) for s in range(11)]
  R=[G@u@np.diag(np.r_[.001,np.geomspace(1e-12,1e-5,d-1)])@adj(u)@G for u in terms]
  K=np.eye(d)-G+leak+sum(R);budget=np.trace(K).real/d;h=math.sqrt(budget)
  e,q=np.linalg.eigh(K);keep=q[:,e<=h];ck(sum(e>h)*h<=np.trace(K).real+1e-10,'rank trace budget')
  if keep.shape[1]:
   for w in [np.eye(d)-G,leak]+R:
    ck(np.linalg.eigvalsh(adj(keep)@w@keep)[-1]<=h+1e-9,'all-vector operator property');cnt('noncommuting_trimmed_operator_tests')
  # If only final time-averages were o(1), small trace does not imply
  # simultaneous majorization on a near-full rank space.
  q=U(d)[:,:max(1,d//2)];v=np.diag(q@adj(q)).real
  ck(max(v)>=q.shape[1]/d-1e-10,'moving spike control');cnt('per_time_only_negatives')
# Fejer/Jackson finite smoothing normalization, central lobe, spectral arc boundaries.
for t in (8,13,31,53):
 n=t//2;grid=np.arange(1024)/1024
 f=np.array([hf(n,x) for x in grid]);j=f*f/np.mean(f*f);freq=np.fft.fft(j)/len(j)
 ck(max(abs(freq[2*n-1:-(2*n-2)]))<1e-10,'Jackson degree support');cnt('jackson_bandlimited_kernels')
 for a in range(3,80,7):
  for w in (0,1,37,127,900):
   indicator=((np.arange(1024)-a)%1024)<w
   conv=np.fft.ifft(np.fft.fft(indicator)*freq).real
   mu=np.ones(1024)/1024
   ck(abs(conv@mu-indicator@mu)<1e-10 and conv.min()>=-1e-10 and conv.max()<=1+1e-10,'positive interval convolution')
   cnt('jackson_endpoint_controls')
# Exact control of all coherent superpositions on a nontrivial test space:
# antisymmetric 3x3 matrices have nonzero singular values equal in pairs,
# hence every normalized pure state has top Schmidt mass precisely 1/2.
A=[]
for i,j in [(0,1),(1,2),(0,2)]:
 x=np.zeros((3,3),complex);x[i,j]=1/math.sqrt(2);x[j,i]=-1/math.sqrt(2);A.append(x)
for rep in range(400):
 z=rng.normal(size=3)+1j*rng.normal(size=3);z=z/np.linalg.norm(z)
 x=sum(a*b for a,b in zip(z,A));sv=np.linalg.svd(x,compute_uv=False)
 ck(abs(sv[0]**2-.5)<1e-10 and sv[-1]<1e-10,'exact antisymmetric coherence')
 v=U(3)[:,0];w=U(3)[:,0];prod=np.outer(v,w);p=sum(abs(np.vdot(a,prod))**2 for a in A)
 ck(p<=.5+1e-10,'subspace witness all product states');cnt('schmidt_witness_nontrivial_states')
# A superposition ACROSS certified pieces need not have the same Schmidt rank:
# two equal-Schmidt Bell states add to the rank-one e00. Never claim a union.
a=np.diag([1,1])/math.sqrt(2);b=np.diag([1,-1])/math.sqrt(2)
ck(np.linalg.matrix_rank(a)==2 and np.linalg.matrix_rank(b)==2 and np.linalg.matrix_rank(a+b)==1,'interpiece negative');cnt('interpiece_negative')
for m in range(1,101):
 for M in range(1,m+1):
  r=m%M;q=m//M
  ck((M-r)*q+r*(q+1)==m and q>=m/(2*M),'orthogonal dimension accounting');cnt('exact_balanced_partition')
# Spherical net prefactor eventually uniformly absorbed for m>=M: explicit
# conservative constants, use log probabilities rather than float underflow.
c=.001
for M in (10**12,10**18,10**24):
 for ratio in (1,2,7,10000):
  m=M*ratio;u2=M**(-.5)
  ck(math.log(2*M)+4*m/M*math.log(5)-c*m*u2<0,'large cell concentration budget');cnt('net_uniform_exponent_controls')
# Full nontrivial projector block compression for a finite cyclic-shift model,
# including rank>1, degenerate eigenphases, non-normalized auxiliary law error.
for n in (11,23,41):
 copies=3;d=copies*n;shift=np.kron(np.eye(copies),np.roll(np.eye(n),1,axis=0))
 E=np.eye(d)[:,np.arange(copies)*n]
 for h in (1,2,6):
  ck(np.linalg.norm(adj(E)@np.linalg.matrix_power(shift,h)@E)<1e-11,'degenerate comparator autocorrelation')
 Fourier=np.fft.fft(np.eye(n))/math.sqrt(n)
 for start in range(n):
  for width in (0,1,3,n//2,n):
   ii=(np.arange(width)+start)%n;p=Fourier[:,ii]@adj(Fourier[:,ii]);Q=np.kron(np.eye(copies),p)
   ck(np.linalg.norm(adj(E)@Q@E-(width/n)*np.eye(copies))<1e-10,'whole arc compressed operator');cnt('degenerate_full_window_compressions')
print(json.dumps({'status':'PASS','coverage':C,'boundary':'finite mechanisms and exact linear comparators; no numerical proof of TRACE1308 or native limit'},sort_keys=True))
