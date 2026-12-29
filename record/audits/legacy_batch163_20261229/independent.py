"""Independent exact finite arithmetic/projection/threshold controls; not analytic gap proof."""
from fractions import Fraction as F
from itertools import product,permutations,combinations
from collections import Counter
from math import gcd,comb,ceil
import json
counts=Counter()
def ck(k,z):
 if not z:raise ArithmeticError(k)
 counts[k]+=1
# Joint source-energy and interpolation exponents.
for k in range(2,13):
 for p in [F(j,4) for j in range(4*k+1,4*k+45)]:
  S=F(k-1)*(p-1)/(p-k)
  for s in (S,S+F(1,10),S+1):
   den=p*(s+1)-1; b=k*(p-1)/den
   ck('bad_arrival_exponent',s*b>=k-1)
   ck('joint_holder_exponent',s*(1-F(k,p))+(k-1)/p>=k-1)
   ck('good_weighted_holder',1+(k-1)*s/(s-1)<=p)
   ck('joint_interpolation_q',1-F(k,p)+F(k,p)/k==F(p-k+1,p))
  ck('cap_exponent',F(k*(k-1),k)==k-1)
# Exact signed finite differences on smooth polynomial surrogate, oriented integration parity.
def fd_poly(x,j,ds):
 y={0:F(1)}
 # (T_delta-I) x^ell, repeated differences
 def E(v):return v**j
 for d in ds:
  z={}
  for shift,c in y.items():
   z[shift+d]=z.get(shift+d,F(0))+c
   z[shift]=z.get(shift,F(0))-c
  y=z
 return sum(c*E(x+shift) for shift,c in y.items())
for j in range(1,8):
 for x in (-2,-1,0,1,2):
  for d in (F(1,3),F(2,7),F(3,10)):
   D=[d*(i+1) for i in range(j)]
   for eps in (-1,1):
    val=fd_poly(F(x),j,[eps*z for z in D])*eps
    ori=eps**(j+1)*fd_poly(F(x),j,D)
    ck('signed_echo_parity',val==ori)
# h-subgroup calibration exact with integer shifts and bounded echo order.
for N,h in [(41**n,41**j) for n in range(2,12) for j in range(1,n)]:
 eta=F(h,N);s0=2
 while N*eta**s0>1:s0+=1
 j=s0-1;ds=[eta]*(j-1)+[eta*ceil(1/(N*eta**s0))]
 K=N//h;coef=N*eta
 for d in ds:coef*=d
 ck('echo_grid_integrality',all((d/eta).denominator==1 and d>0 for d in ds))
 ck('echo_calibration',1<=coef<=2)
 ck('echo_max_shift',ds[-1]<=eta+1/(N*eta**(s0-1)))
 if s0>=3:
  ds2=[eta]*(s0-2);coef2=N*eta
  for d in ds2:coef2*=d
  ck('echo_bounded_branch',coef2==N*eta**(s0-1)>1)
# Pairwise independence with unequal sign functions, not full independence.
rows=[(x,y,(x+y)%5,(x+2*y)%5) for x,y in product(range(5),repeat=2)]
Fs=[(0,1,3,-2,4),(-4,2,1,0,5),(3,2,1,0,-1),(1,0,1,0,2)]
means=[F(sum(f),5) for f in Fs];vs=[sum((F(z)-m)**2 for z in f)/5 for f,m in zip(Fs,means)]
for b in product(range(-2,3),repeat=4):
 zz=[sum(q*f[x] for q,f,x in zip(b,Fs,row)) for row in rows];mu=F(sum(zz),len(zz));var=sum((F(z)-mu)**2 for z in zz)/len(zz)
 ck('class_charge_variance',var==sum(q*q*v for q,v in zip(b,vs)))
# Arithmetic signed rows direct enumeration, composite K and sign reversal.
for N in (3,9,15):
 for r in (2,3):
  for row in product((-1,0,1),repeat=r):
   if not any(row):continue
   for h in [i for i in range(1,N+1) if N%i==0]:
    K=N//h
    hist=Counter(sum(a*b for a,b in zip(row,x))%N for x in product(range(N),repeat=r))
    ck('signed_total_attainability',len(hist)==N and set(hist.values())=={N**(r-1)})
    H=Counter()
    for b,c in hist.items():H[b%K]+=c
    ck('congruence_projector_rank',len(H)==K and set(H.values())=={h*N**(r-1)})
    for a in range(K):
     ck('coarse_exact_fibers',sum(b%K==a for b in hist)==h)
     ck('global_reversal',H[a]==H[(-a)%K])
# Full original sign-distinct record inclusion-exclusion before arithmetic projection.
for N in (3,5,9):
 d=2;r=3;vecs=list(product(range(N),repeat=d));zero=(0,)*d
 events=[('zero',i,-1,1) for i in range(r)]+[('equal',i,j,s) for i,j in combinations(range(r),2) for s in (-1,1)]
 for ws in product(vecs,repeat=r):
  # Each bad event is exact modulo original N, not coarse.
  bad=[k for k,i,j,s in events if (ws[i]==zero if k=='zero' else all((a-s*b)%N==0 for a,b in zip(ws[i],ws[j])))]
  sign_distinct=not any(w==zero for w in ws) and all(ws[i]!=ws[j] and any((a+b)%N for a,b in zip(ws[i],ws[j])) for i,j in combinations(range(r),2))
  ck('full_record_IE',sum((-1)**k*comb(len(bad),k) for k in range(len(bad)+1))==int(sign_distinct))
# Exact 41-adic support units condition.
for a,b in product(range(-1,2),range(-9,10)):
 if a or b:ck('split_support_unit',(a*a-2*b*b)%41!=0)
# Exact quadratic derivative root-center count and Gauss compatibility.
def vp(n,p,cap=50):
 if n==0:return cap
 v=0
 while n%p==0:v+=1;n//=p
 return v
for p in (5,7,41):
 for M in (7,8,9,10,11):
  h=(M+2)//3;L=M-h;B=M-2*h
  if p==41 and h>3:continue
  ph=p**h
  for a,r,c,ct in [(1,0,1,2),(2,1,3,-8),(3,2,0,-3),(1,1,p,p),(2,0,p-1,1),(2,1,p*p,-2*p),(1,0,0,0),(1,2,p,p*p)]:
   b=1;A=b*p**r;J=b*a+c*p**r+ct;C=c*a
   dep=min(vp(A,p),vp(J,p),vp(C,p));A//=p**dep;J//=p**dep;C//=p**dep
   hist=Counter();big=0
   # Representative classes are units with unit a+p^r v.
   for v in range(ph):
    if v%p==0 or (a+p**r*v)%p==0:continue
    P=A*v*v+J*v+C;Pp=2*A*v+J;D=v*(a+p**r*v);Dp=a+2*p**r*v
    b0=vp(Pp*D-P*Dp,p);v0=vp(P,p)
    if v0<min(h+b0,L):continue
    if b0<B:
      ck('low_stationary_derivative',vp(Pp,p)==b0)
      hist[b0]+=1
    else:
      ck('high_stationary_derivative',vp(Pp,p)>=B);big+=1
   ck('low_stationary_center_bound',all(x<=2 for x in hist.values()))
   # Across all residue classes rather than single class: same polynomial still obeys same bound.
   ck('high_stationary_center_bound',big<=p**(h-B)<=p*p)
# Modular p-adic logarithm via exact term valuation and inversion of denominator units.
def logmod(y,p,m):
 mod=p**m; y%=mod
 if y%p:raise ValueError('nonprincipal')
 out=0
 for j in range(1,2*m+8):
  v=vp(j,p);den=j//p**v
  num=y**j
  if num%p**v:raise ArithmeticError('nonintegral log term')
  val=(num//p**v)*pow(den,-1,mod)%mod
  out=(out+(val if j%2 else -val))%mod
 return out
def phase_diff(v,dx,a,b,c,ct,r,p,m):
 mod=p**m
 y1=dx*pow(v,-1,mod)%mod
 y2=(p**r*dx*pow(a+p**r*v,-1,p**(m+r)))%p**(m+r)
 z2=logmod(y2,p,m+r)
 ck('log_content_integrality',z2%p**r==0)
 return (b*dx+c*logmod(y1,p,m)+ct*(z2//p**r))%mod
for p in (5,7,41):
 for m in (7,8,9,10):
  h=(m+2)//3
  for b,c,ct,r in [(1,0,0,0),(1,3,4,0),(1,5,-2,1),(1,p*p,-p,2)]:
   a=2;A=b*p**r;J=b*a+c*p**r+ct;C=c*a;dep=min(vp(A,p),vp(J,p),vp(C,p))
   # Use reduced modulus m, original modulus m+dep.
   A//=p**dep;J//=p**dep;C//=p**dep;M=m+dep
   mod=p**m
   for v in (1,2,3,4,5,7,11,12):
    if v%p==0 or (a+p**r*v)%p==0:continue
    D=v*(a+p**r*v);Dp=a+2*p**r*v;P=A*v*v+J*v+C;Pp=2*A*v+J
    f1=P*pow(D,-1,mod)%mod; f2=(Pp*D-P*Dp)*pow(D*D,-1,mod)%mod
    for t in (0,1,2,3,5,7):
     dx=p**h*t;raw=phase_diff(v,dx,a,b,c,ct,r,p,M)
     ck('log_reduced_integrality',raw%p**dep==0)
     approx=(dx*f1+dx*dx*f2*pow(2,-1,mod))%mod
     ck('cubic_taylor_exact',raw//p**dep==approx)
# Exact simple-root lifting counts for quadratic leading-unit/nonunit cases, modest moduli.
for p in (5,7,41):
 for m in (1,2):
  mod=p**m
  for A,B,C in [(1,0,0),(1,0,-1),(1,p,-p*p),(p,1,1),(p,p,1),(2,3,4)]:
   if gcd(gcd(A,B),C)%p==0:continue
   roots=sum((A*x*x+B*x+C)%mod==0 for x in range(mod))
   ck('primitive_quadratic_root_cap',roots<=2*p**(m//2))
# Exact 2x2 pole-crossing Hermitian Schur inertia; bare pole at z=1.
for a,b,c in product(range(-3,4),repeat=3):
 t=F(1,1000)
 def inertia(t):
  P=-1/t-a;Q=t-c;S=Q-b*b/P
  return int(P<0)+int(S<0)
 jump=inertia(t)-inertia(-t)
 ck('cayley_pole_jump',jump==1-int(c==0))
# Sharp cut-moment exponents from depth sums and correction budget.
for k in range(2,36):
 # exponent at r=0 and r=n/2, add normalized -1/k
 exp=min(F(2*(k-1),3*k),F(1,2))+F(1,k)
 expected={2:F(5,6),3:F(7,9),4:F(3,4)}.get(k,F(1,2)+F(1,k))
 ck('sharp_depth_exponent',exp==expected)
 ck('tan_correction',6*exp/2-3-F(1,k)<0)
 ck('all_fixed_margin',exp/2>F(1,4))
print(json.dumps({'counts':dict(counts),'total':sum(counts.values())},sort_keys=True))
