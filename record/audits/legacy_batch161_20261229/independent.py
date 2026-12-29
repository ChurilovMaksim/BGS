"""Independent exact finite arithmetic/scale checks, not a proof of native analytic gap."""
from fractions import Fraction as F
from itertools import product,permutations
from collections import Counter,deque
from math import comb,gcd
import json
counts=Counter()
def ck(tag,ok):
 if not ok:raise ArithmeticError(tag)
 counts[tag]+=1
# Exact position-coordinate and ordinary-half Weyl transpose scalar identity.
for a,b,a2,b2 in product(range(-5,6),repeat=4):
 for c,d in [(0,0),(1,-2),(-3,4)]:
  x,y=c,c+d
  original=b*(2*x+a)+b2*(2*y-a2)
  target=(b+b2)*(2*c+a)+b2*(2*d-a-a2)
  ck('weyl_paired_phase',original==target)
  ck('unimodular_shift',(x+a,y-a2-(x+a))==(c+a,d-a-a2))
# Center/relative Fourier labels and anisotropic multiplier scaling.
for np,nq,jp,jq in product(range(-4,5),repeat=4):
 for w,N in [(2,16),(3,49),(5,101)]:
  actual=F(abs(np-jp)*w,N)+F(abs(nq),w)+F(abs(np),w)+F(abs(jq)*w,N)
  bound=2*F(abs(np)+abs(nq),w)+F((abs(jp)+abs(jq))*w,N)
  ck('anisotropic_defect',actual<=bound)
# Exact two-endpoint sine-residual coefficient expansion for polynomial b(c,d).
# If output is pure relative derivative (center degree untouched), C-D plus D cancels every odd power.
for a,b in product(range(9),repeat=2):
 for m in range(3,17,2):
  for i in range(a+1):
   j=m-i
   if j<0 or j>b:continue
   outgoing=2*comb(a,i)*comb(b,j)*(-1)**j
   incoming=2*comb(b,j) if i==0 else 0
   value=outgoing+incoming
   if i==0:ck('pure_relative_sine_cancel',value==0)
   else:ck('paired_center_derivative',j<=m-1 and value==outgoing)
# Direct numerical-free finite-difference identity (4)-(5) on monomials using exact integral polynomial.
# Integral in t of epsilon [e^(epsilon(tC-D))+e^(-...)-2] C b; binomial compare.
for a,b in product(range(7),repeat=2):
 for c,d in [(0,1),(2,-1),(-3,3)]:
  for eps in [F(1,3),F(1,7),F(2,9)]:
   def v(x,y):return x**a*y**b
   def R(du,dv):
    linear=(a*c**(a-1)*d**b*du if a else 0)+(b*c**a*d**(b-1)*dv if b else 0)
    return v(c+eps*du,d+eps*dv)-v(c-eps*du,d-eps*dv)-2*eps*linear
   lhs=R(1,-1)+R(0,1)
   rhs=F(0)
   if a:
    for i in range(a):
     for j in range(b+1):
      if (i+j)%2 or i+j==0:continue
      rhs+=F(2*a*comb(a-1,i)*comb(b,j)*c**(a-1-i)*d**(b-j)*(-1)**j,i+1)*eps**(i+j+1)
   ck('paired_integral_identity',lhs==rhs)
# Second-carrier calibration and adaptive cutoff exact rational exponent margins.
for beta in [F(j,1000) for j in range(1,600)]:
 ck('second_carrier_CV',-2+3*beta<0 and -3+5*beta<0 and F(3,2)*beta-1<0)
for beta in [F(j,200) for j in range(1,200)]:
 alpha=min(F(2,3),1-beta)/2
 ck('all_polynomial_scales',alpha>0 and -2+3*alpha<0 and 2*(beta+alpha-1)<0 and beta+alpha-1<0)
 ck('paired_residual_integrated',-2*alpha<0 and -alpha/2<0)
# Adaptive endpoint exponents before rounding; K≈N^(1/3)*factor, choose exact integer scales.
for n0 in range(2,35):
 N=n0**6
 for growth in (2,3,5,7):
  K=n0**2*growth
  M=min(n0**3, __import__('math').isqrt(n0**2*K))
  ck('adaptive_low_cut',M<=n0**3 and M*M<=n0**2*K and M>=n0**2)
# Group arithmetic in rational torus represented by integer numerators / D_m.
I=((1,0),(0,1));L=((3,-4),(-2,3))
def mul(A,B,mod=None):
 C=tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*B)) for row in A)
 return tuple(tuple(x%mod for x in row) for row in C) if mod else C
def addm(A,B,mod=None):
 C=tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(A,B))
 return tuple(tuple(x%mod for x in row) for row in C) if mod else C
def sub(A,B):return tuple(tuple(x-y for x,y in zip(a,b)) for a,b in zip(A,B))
def power(A,n,mod=None):
 z=I
 while n:
  if n%2:z=mul(z,A,mod)
  n//=2;A=mul(A,A,mod)
 return z
def matvec(A,x,D):return tuple(sum(a*b for a,b in zip(row,x))%D for row in A)
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def addv(x,y,D):return tuple((a+b)%D for a,b in zip(x,y))
def subv(x,y,D):return tuple((a-b)%D for a,b in zip(x,y))
def dotdet(x,y):return x[0]*y[1]-x[1]*y[0]
def polysum(A,k,mod=None):
 if k==1:return I
 h=k//2;P=polysum(A,h,mod);z=addm(P,mul(power(A,h,mod),P,mod),mod)
 return addm(z,power(A,k-1,mod),mod) if k%2 else z
for h,k in [(1,2),(1,3),(1,4),(2,2)]:
 m=h*k;B=sub(power(L,m),I);D=abs(det(B));A=power(L,h);P=polysum(A,k)
 ad=((B[1][1],-B[0][1]),(-B[1][0],B[0][0]))
 gens=[(ad[0][j]%D,ad[1][j]%D) for j in range(2)]
 G={(0,0)};Q=deque(G)
 while Q:
  x=Q.popleft()
  for g in gens:
   y=addv(x,g,D)
   if y not in G:G.add(y);Q.append(y)
 Hplus={x for x in G if matvec(sub(A,I),x,D)==(0,0)}
 Hk={x for x in G if matvec(P,x,D)==(0,0)}
 image=Counter(matvec(P,x,D) for x in G)
 ck('exact_subgroup_fiber',len(G)==D and set(image)==Hplus and set(image.values())=={len(Hk)})
 ck('exact_complement_orders',len(Hplus)*len(Hk)==D)
 for x in G:
  u=tuple(sum(a*b for a,b in zip(row,x))//D for row in B)
  ck('perfect_bare_pairing',x==(0,0) or any(dotdet(u,g)%D!=0 for g in gens))
  for g in gens:
   v=tuple(sum(a*b for a,b in zip(row,g))//D for row in B)
   ck('symmetric_bare_pairing',dotdet(u,g)%D==dotdet(v,x)%D)
 for x in Hplus:
  u=tuple(sum(a*b for a,b in zip(row,x))//D for row in B)
  for g in Hk:ck('orthogonal_complement',dotdet(u,g)%D==0)
 for lag in range(1,m):
  Hlag=sub(power(L,lag),I);n=sum(matvec(Hlag,matvec(P,x,D),D)==(0,0) for x in G)
  expected=len(Hk)*abs(det(sub(power(L,gcd(lag,h)),I)))
  ck('reroot_geometric_fiber',n==expected)
 common=Hplus&Hk
 ck('restricted_radical',common=={x for x in Hplus if all(k*z%D==0 for z in x)} and len(common)<=k*k)
 for N in (3,5,9,41):
  nz=sum(all(N*z%D==0 for z in x) for x in Hk)
  pre=sum(tuple(N*z%D for z in x) in common for x in Hk)
  ck('radical_preimage_bound',pre<=k*k*nz<=k*k*N*N)
 if m%2==0:
  Bhalf=sub(power(L,m//2),I);Ghalf={x for x in G if matvec(Bhalf,x,D)==(0,0)}
  ker=sum(matvec(P,x,D)==(0,0) for x in Ghalf)
  c=abs(det(sub(power(L,gcd(h,m//2)),I)))
  ck('bare_imprimitive_intersection',ker*c<=4*len(Ghalf))
# General 41-adic valuation formula incl huge resonant k. Binary geometric sum, modulo 41^power.
v41=lambda a:next((j for j in range(12) if a%41**(j+1)),12)
for h in list(range(1,101))+[5*41,41**2,5*41**2]:
 for k in list(range(2,125))+[41**2,5*41**2,41**3,5*41**3]:
  n=5;mod=41**n;A=power(L,h,mod);P=polysum(A,k,mod)
  b=v41(k) if h%5==0 else (1+v41(h)+v41(k) if k%5==0 else 0)
  s=min(n,b)
  ck('valuation_divisibility',all(x%41**s==0 for row in P for x in row))
  if s<n:
   unit=tuple(tuple(x//41**s for x in row) for row in P)
   ck('valuation_unit_matrix',det(unit)%41!=0)
  if k==41**(2*(v41(k)//2)) and k>1 and k==41**v41(k):ck('bare_nonzero_resonant',41**(2*s)!=k)
  elif k not in {41**(2*j) for j in range(1,4)}:ck('bare_nonzero_integer',41**(2*s)!=k)
# Cyclic seam centralizer trace exactly k.
for k in range(2,9):
 sigma=tuple((i+1)%k for i in range(k))
 cyc=sum(all(p[sigma[i]]==sigma[p[i]] for i in range(k)) for p in permutations(range(k)))
 ck('cyclic_seam_trace',cyc==k)
# Exact 41-adic bare tooth multiplicity and pair formula for finite truncations.
def mult(l,n):
 return 8*(1+min(v41(l),n-1))+(l==0)
for n in (1,2,3,4):
 T=5*41**(n-1);N=41**n
 if n<=3:
  r=[mult(l,n) for l in range(T)]
  ck('cluster_intensity',sum(r)==N)
  for d in (0,1,2,40,41,82,41**2,2*41**2):
   # Ignore exceptional singleton, which is separate and vanishes in limit.
   exact=sum( (r[l]-(l==0))*(r[(l+d)%T]-((l+d)%T==0)) for l in range(T))
   rhs=64*sum(F(T,41**max(i,j)) for i,j in product(range(n),repeat=2) if min(i,j)<=v41(d))
   ck('finite_pair_tail_congruence',exact==rhs)
  for l in range(T):
   # Direct nested root sets.
   direct=8*sum(l%(41**j)==0 for j in range(n))+(l==0)
   ck('nested_tooth_count',r[l]==direct)
# Derive limit signatures exactly via geometric series.
rho=F(1,41);a=F(41,5);E=1/(1-rho);E2=(1+rho)/(1-rho)**2
ck('intensity_exact',8*E==a)
ck('coincident_pairs', (64*E2-8*E)/a==F(37,5))
for v in range(10):
 ck('separated_pair_coeff',64*E2*(1-rho**(v+1))/a==F(42,5)*(1-rho**(v+1)))
for k in range(3,15):
 for j in range(1,100):
  eta=F(j,100*k);s=(F(k-1)+(1/eta-1))/2
  ck('all_fixed_factorial_corridor',s>k-1 and eta*(s+1)<1)
print(json.dumps({'counts':dict(counts),'total':sum(counts.values())},sort_keys=True))
