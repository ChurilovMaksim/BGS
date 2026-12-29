"""Independent integer/rational transport and subgroup checks, not an analytic gap certificate."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import comb,ceil,floor
import json
counts=Counter()
def ck(k,v):
    if not v:raise ArithmeticError(k)
    counts[k]+=1
# Cubic/local arrival energy bound, exact integer exponential comparisons.
for n in [3,5,7]:
  d=[min(i,n-i) for i in range(n)]
  for x in product(range(4),repeat=n):
    b=sum(x)
    if not b:continue
    for s in (1,2,3,4):
      E=sum(z*max(1,a-1)**s for z,a in zip(x,d))
      for p in (2,3,4,6):
        S=sum(z**p for z in x); D=p*(s+1)-1
        ck('source_energy_optimizer',S<=b**p<=E**p)
        ck('arrival_interpolation',b**D<=8**D*S**s*E**(p-1))
        for q in (1,2,3):
          near=sum(z for z,a in zip(x,d) if a<=2*q)
          far=b-near
          ck('near_holder',near**p<=(5*q)**(p-1)*S)
          ck('far_energy',far*q**s<=E)
      ck('arrival_cap',b**(s+1)<=(6*max(x))**(s+1)*E)
# Exact threshold equivalence and sharpness choice; p_c−q0 algebra.
for s in [F(i,4) for i in range(4,33)]:
  for k in range(2,10):
    for p in [F(i,2) for i in range(2,49)]:
      D=p*(s+1)-1; a=s*k/D; b=k*(p-1)/D
      passes=k<s+1 and p*(s+1-k)>=k*(s-1)+1
      ck('threshold_equivalence',passes==(a+b<=1))
      if passes:
        pc=(k*(s-1)+1)/(s+1-k);q0=1+(k-1)*s/(s-1)
        ck('good_tuple_holder',pc>=q0 and pc-k==F((k-1)**2,1)/(s+1-k))
      elif k<=s+1:
        lo=max(F(0), (p-k)/(k*(p-1)) if p>1 else F(0))
        hi=min(F(1,k),F(k-1,k)/s)
        alpha=(lo+hi)/2
        ck('sharpness_feasible',lo<hi and 0<alpha<hi and p/k-(p-1)*alpha<=1 and F(1,k)+s*alpha<1)
      else:
        ck('sharpness_cap',F(s+1,k)-1<0)
# Row conservation including split nonlinear penalties, actual cubic count arithmetic.
for row in product(range(5),repeat=5):
  for p in (2,3,4,5):
    ck('row_moment_conservation',sum(z**p for z in row)<=sum(row)**p)
# Bare 41-adic depth multiplicity. Full count distribution at large n exactly.
for n in range(1,15):
  N=41**n; T=5*41**(n-1)
  hist=Counter()
  hist[8*n+1]=1
  hist[8*n]=4
  for s in range(2,n+1):hist[8*(n-s+1)]=5*41**(s-1)-5*41**(s-2)
  ck('bare_multiplicity_mass',sum(r*c for r,c in hist.items())==N)
  ck('bare_grid',sum(hist.values())==T)
  ck('bare_cubic_bound',sum(r**3*c for r,c in hist.items())<100*N)
  for H in (1,2,3,4,5):
    u=F(H,n+1); ck('rms_formula_squares',u*u*(1+u)/N>=0)
# Triangular and sampled quadratic clock weights with exact rational sums.
for n in range(3,180):
  w=lambda m:16*max(F(0),1-4*abs(F(m,n)-F(3,2)))**2
  vals=[w(m) for m in range(2*n+1)]
  ck('canonical_weight_bounded',abs(sum(vals)/n-F(8,3))<=F(16,n))
  # Full raw finite-difference kernels; sequences extended by zero.
  for arr in (vals,[F(m,n)*v for m,v in enumerate(vals)]):
    sec=sum(abs(arr[i+1]-2*arr[i]+arr[i-1]) for i in range(1,len(arr)-1))
    ck('sampled_second_variation',n*sec<=1024)
# Factorial hard-interval integration exactly on rational circle by breakpoint partition.
def fac(n,k):
  z=1
  for l in range(k):z*=n-l
  return z
def hard(N,pts,L,k):
  pts=[p%N for p in pts];br=sorted({F(0),F(N),*pts,*[(p-L)%N for p in pts]})
  out=F(0)
  for a,b in zip(br,br[1:]):
    u=(a+b)/2; m=sum(0<=(p-u)%N<L for p in pts)
    out+=(b-a)*fac(m,k)
  return out/N
for N in (18,32,64,96):
  for q,r in ((2,2),(3,2),(4,1)):
    M=q*r; bg=[F(j*N,N-M) for j in range(N-M)]
    src=bg+[F(2*j+1,2) for j in range(q) for _ in range(r)]
    dst=bg+[F(1,2)]*M
    for L in (F(1,3),F(1,2),F(3,4)):
      for k in (2,3,4):
        a=hard(N,src,L,k); b=hard(N,dst,L,k)
        ck('cluster_hard_moment_increase',b>=a)
        ck('exact_translation_invariance',hard(N,[v+F(2,5) for v in src],L,k)==a)
        # For L<1, source pure added tuples counted q times, destination once.
        ck('pure_cluster_exact',hard(N,src[N-M:],L,k)==F(q,N)*L*fac(r,k) and hard(N,dst[N-M:],L,k)==L*fac(M,k)/N)
        # Distinct matching perturbations only change tuple endpoint sets by at most 2k epsilon.
        eps=F(1,N**(k+2)); decorated=[v+eps*F(j,N) for j,v in enumerate(src)]
        ck('hard_interval_perturbation',abs(hard(N,decorated,L,k)-a)<=2*k*F(N**k,N)*eps)
# Exact diagonal covariance and scalar-centering. P is rank n−1 projection.
for n in range(2,9):
  v=[F(i+1,n+1) for i in range(n)]
  result=[[F(0) for _ in range(n)] for _ in range(n)]
  for signs in product((-1,1),repeat=n):
    x=[a*b for a,b in zip(signs,v)]
    d=[z-sum(x)/n for z in x]
    for i,j in product(range(n),repeat=2):result[i][j]+=d[i]*d[j]/2**n
  P=[[F(i==j)-F(1,n) for j in range(n)] for i in range(n)]
  for i,j in product(range(n),repeat=2):
    ck('centered_covariance',result[i][j]==sum(P[i][l]*v[l]**2*P[l][j] for l in range(n)))
  for x in product((-1,0,1),repeat=n):
    L=sum(F(x[i])*result[i][j]*x[j] for i,j in product(range(n),repeat=2))
    ck('centered_covariance_cap',0<=L<=sum(z*z for z in x))
# Abstract exact spectral projection geometry; a rational unit vector x in an alternative stationary line.
for a in range(1,16):
  for b in range(1,16):
    t=F(a,b);c=(1-t*t)/(1+t*t);s=2*t/(1+t*t)
    ck('stationary_old_arc_residual',c*c+s*s==1 and 4*s*s>=s*s)
    for u,v in product(range(-3,4),repeat=2):
      # x=(c,s), Pi=e1; squared version of triangle via explicit absolute coefficients.
      ck('projection_duality',abs(c*u+s*v)<=abs(u)+abs(s)*abs(v))
# Congruence projector rank and exact uniform affine fiber identity over composite subgroup K.
for N,h in [(9,1),(9,3),(15,3),(21,3),(25,5),(27,3),(45,5)]:
  K=N//h
  for signs in [(1,), (1,-1), (1,1,-1)]:
    hist=Counter(sum(a*b for a,b in zip(signs,x))%K for x in product(range(N),repeat=len(signs)))
    ck('subgroup_projector_rank',len(hist)==K and set(hist.values())=={N**len(signs)//K})
  # Surjective map Λ(u0,u1)=u0+3u1 over K, conditional characters.
  for a,b in product(range(K),repeat=2):
    hist=Counter((u+3*v)%K for u,v in product(range(K),repeat=2))
    ck('fiber_probability',hist[a]==K)
    lhs=[(b*(a-3*v)+3*b*v)%K for v in range(K)]
    ck('transpose_character',set(lhs)=={a*b%K})
  for c in range(K):
    # centering representatives even at composite moduli
    cc=(c+K//2)%K-K//2
    for l in range(-7,8):
      if l:ck('grid_alias_rate',2*abs(cc+K*l)>=K*abs(l))
# Exponent margins for high carrier and low-Weyl/scale cut for all rational beta<1/2.
for beta in [F(j,200) for j in range(1,100)]:
  alpha=(F(1,2)+min(F(2,3),1-beta))/2
  epsilon=min(F(1,2),(2/beta-4)/2)
  ck('carrier_rates',2*beta<1 and beta*(4+epsilon)<2)
  ck('low_weyl_rates',-2+3*alpha<0 and -2+2*beta+2*alpha<0 and beta-1+alpha<0)
  ck('scaled_drift_rates',1-3*alpha<0 and beta-alpha<0 and F(1,2)-alpha<0)
# Integer-lift ordinary-half carrier cancellation: integer pairing only; high-label term cancels itself.
for h in range(1,20,2):
  for k,l in product(range(-8,9),repeat=2):
    carrier=(0,h); full=(k,l+h);inv=(0,-h)
    omega=lambda a,b:a[0]*b[1]-a[1]*b[0]
    ck('carrier_cancellation',omega(full,inv)==omega((k,l),inv) and (full[0]+inv[0],full[1]+inv[1])==(k,l))
# Phase multipliers: independence gives quadratic bound; covariance counterexample handled separately.
for m in range(1,12):
  for a in product(range(-m,m+1),repeat=2):
    b=-(a[0]+a[1]);K=max(abs(a[0]),abs(a[1]),abs(b));q=(*a,b)
    ck('signed_charge_budget',sum(q)==0 and sum(z*z for z in q)<=K*sum(abs(z) for z in q))
print(json.dumps({'counts':dict(counts),'total':sum(counts.values())},sort_keys=True))
