"""Exact rational tent quadrature with arbitrary fourth-root spectra, a second
basis-free adjoint readout and a noncentral empirical whitening experiment."""
if not __debug__:raise RuntimeError('optimized Python unsupported')
from fractions import Fraction as F
import itertools,random,math,json,collections,numpy as np
rng=random.Random(2227);c=collections.Counter()
def weight(t):return 16*max(0,1-4*abs(t-F(3,2)))**2
def interp(P,t,N):
 x=t*N; j=x.numerator//x.denominator; return (1-(x-j))*P[j]+(x-j)*P[j+1]
lo,hi,mid=F(5,4),F(7,4),F(3,2)
for N in range(2,59):
 D=N*N-1
 for z in range(10):
  labels=[rng.randrange(4) for a in range(N)];occ=collections.Counter(labels);diff=collections.Counter({k:sum(occ[i]*occ[(i-k)%4] for i in range(4)) for k in range(4)})
  P=[];t2=[]
  for j in range(2*N+2):
   counts=[(j+3-i)//4 for i in range(4)]
   def modulus(zs):
    return int(round(sum(val*(1j**k).real for k,val in zs)**2+sum(val*(1j**k).imag for k,val in zs)**2))
   # Compute all pair Fejer sums directly; no recurrence in construction.
   P.append(F(sum(val*modulus([(k*i,ck) for i,ck in enumerate(counts)]) for k,val in diff.items()),D*N))
   t2.append(modulus([(i*j,occ[i]) for i in range(4)]))
  V=sum(weight(F(j,N))*t2[j] for j in range(2*N))/N**2
  knots=[lo,*[F(j,N) for j in range(2*N) if lo<F(j,N)<hi],hi]
  mean=sum((b-a)*(interp(P,a,N)+interp(P,b,N)) for a,b in zip(knots,knots[1:]))
  ans=128*D*(mean-interp(P,mid,N))/N**2
  assert ans==V and ans>=0;c['exact_grid_tent_Jensen_identities']+=1
  for j in range(1,2*N):
   assert N*(P[j+1]+P[j-1]-2*P[j])==F(2*t2[j],D)
   c['positive_slope_jumps']=c.get('positive_slope_jumps',0)+1
  if N%2 and interp(P,mid,N)!=P[(3*N)//2]:c['odd_midpoint_floor_mutants_rejected']+=1
# Exact finite Haar 2nd moment density for the 3-dimensional adjoint of Clifford U(2).
# Tilt by noncentral weights to force covariance correction. Traceless matrices plus scalar.
elts=[]
for pi in itertools.permutations(range(3)):
 for s in itertools.product((-1,1),repeat=3):
  A=np.zeros((3,3))
  for i,q in enumerate(pi):A[i,q]=s[i]
  if np.linalg.det(A)>0:elts.append(A)
A=np.stack(elts); X=np.sqrt(3)*A.reshape(24,9);I=np.eye(9)
for tilted in range(5):
 wt=np.array([1+(i*(tilted+1)%7)*tilted/15 for i in range(24)]);wt=wt/wt.sum();center=X-wt@X;G=(center.T*wt)@center;vals,Q=np.linalg.eigh(G);assert min(vals)>.3
 B=center@((Q*vals**-.5)@Q.T);assert np.linalg.norm((B.T*wt)@B-I)<2e-14
 U=np.array([[.6,-.8,0],[.8,.6,0],[0,0,1.]])
 S=np.zeros((3,3));realizations=[]
 for j in range(1,18):
  S+=np.linalg.matrix_power(U,j-1); v=S.T.reshape(-1)/math.sqrt(6)
  single=(B@v+j/math.sqrt(6))**2;realizations.append(single)
  assert abs(wt@single-(np.linalg.norm(S)**2+j*j)/6)<2e-12
  for h,a in enumerate(A):
   assert abs(X[h]@v-sum(np.trace(np.linalg.matrix_power(U,k)@a) for k in range(j))/math.sqrt(2))<5e-14
   c['adjoint_comparator_transpose_prefixes']+=1
  c['noncentral_whitened_response_times']+=1
 values=np.array(realizations)
 c['individual_nonconvex_slope_examples']+=int((np.diff(values,n=2,axis=0)<-1e-6).sum())
assert c['individual_nonconvex_slope_examples']>0
print(json.dumps(dict(status='PASS',**c),sort_keys=True))
