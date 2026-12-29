"""Finite discrete matrix/circle, signed independent-moment and interpolation controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import numpy as np, math,itertools,collections,json,random
cnt=collections.Counter();rng=random.Random(2228)
# True stationary Frobenius increments using an explicitly noncentral whitened subset of input words.
elts=[]
for pi in itertools.permutations(range(3)):
 for signs in itertools.product((-1,1),repeat=3):
  O=np.eye(3)[:,pi]*signs
  if np.linalg.det(O)>0:elts.append(O)
A=np.stack(elts); X=np.sqrt(3)*A.reshape(24,9); jidx=np.arange(24); U=np.array([[.6,-.8,0],[.8,.6,0],[0,0,1.]])
for tilt in (0,1,3,7):
 wt=(1+(jidx*3%13)*tilt/22.);wt/=wt.sum();cent=X-wt@X;lam,vec=np.linalg.eigh((cent.T*wt)@cent);B=cent@((vec*lam**-.5)@vec.T)
 C=np.zeros((3,3));L=[]
 for j in range(32):
  L.append(B@C.T.reshape(9)/math.sqrt(6)+j/math.sqrt(6));C+=np.linalg.matrix_power(U,j)
 L=np.array(L);S=(L**2)@wt;K=(L*wt)@L.T
 for j,k in itertools.product(range(32),repeat=2):
  assert abs(K[j,k]-(S[j]+S[k]-S[abs(j-k)])/2)<3e-12
  assert abs((L[j]-L[k])**2@wt-S[abs(j-k)])<3e-12
  cnt['stationary_exact_population_grid_comparisons']+=1
 for j in range(31):
  v=(S[j]+S[j+1])/2;u=(((L[j]+L[j+1])/2)**2)@wt
  assert abs(v-u-S[1]/4)<2e-12;cnt['interpolated_diagonals_not_equal']+=1
# Exact stable L2 power sums and shell estimates for clock horizons up to 2N.
for N in range(3,53):
 occ=[rng.randrange(N) for _ in range(N)]; nn=collections.Counter(occ); cntshell={k:sum(nn[i]*nn[(i-k)%N] for i in nn) for k in range(N)}; B=sum(v for k,v in cntshell.items() if min(k,N-k)<=1);D=N*N-1
 for h in range(1,2*N+1):
  major=sum(F(v)*min(h*h,F(N*N,max(1,min(k,N-k))**2)) if k else F(v*h*h) for k,v in cntshell.items())
  # One-sided occupied bins, estimated by the true B independently of h.
  assert major<=9*B*N*h;cnt['independent_short_span_shell_bounds']+=1
# Exact Rademacher moment enumerator: compare the multiplicity proof with occupancy recursion.
for q in range(2,13,2):
 for R in range(1,42):
  exact=F(sum(math.comb(R,k)*(R-2*k)**q for k in range(R+1)),2**R)
  dp=[1]+[0]*q
  for _ in range(R):dp=[sum(math.comb(k,a)*dp[k-a] for a in range(0,k+1,2)) for k in range(q+1)]
  assert exact==dp[q] and exact<=math.factorial(q)*R**(q//2)
  cnt['exact_iid_high_moment_sample_counts']+=1
# 2D empirical snapshot: dyadic truncated-grid comparison and subcell increments.
for ell in range(2,7):
 n=2**ell;grid=np.array([[math.sin(.17*i*j)+(i-j)/(n+1) for i in range(n+1)] for j in range(n+1)]);grid-=grid[0,0]
 for alpha in (0,.125,.25,.375):
  spine=0
  for e in range(ell+1):
   w=grid[::2**(ell-e),::2**(ell-e)];mx=max(np.abs(np.diff(w,axis=a)).max() for a in (0,1));spine+=2**(alpha*e)*mx
  for _ in range(500):
   a,b,c,d=[rng.randrange(n+1) for i in range(4)];t=max(abs(a-c),abs(b-d))/n
   if t:
    assert abs(grid[a,b]-grid[c,d])/t**alpha<8*spine;cnt['dyadic_two_time_fourier_profiles']+=1
print(json.dumps(dict(status='PASS',**cnt),sort_keys=True))
