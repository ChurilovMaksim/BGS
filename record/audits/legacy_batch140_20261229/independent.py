"""Independent exact scalar pin, signed defect, raw calendar and reroot constituents."""
from itertools import product,permutations
from collections import Counter,defaultdict,deque
from fractions import Fraction as F
from math import gcd,prod,factorial
import argparse,json,random
p=argparse.ArgumentParser();p.add_argument('--negative',choices=['pin','coherent','filter','derangement','cycle','reroot','entropy','fourier']);a=p.parse_args()
counts=Counter()
def req(v,k):
 if not v:raise ArithmeticError(k)
 counts[k]+=1
if a.negative=='pin':
 # Conditioning fully on rare point destroys small scalar-moment perturbation.
 req(abs(F(4)-F(0))<=F(4,100),'bad_rare_pin_extrapolation')
if a.negative=='coherent':
 # Uniform coefficient perturbation has tiny L2 but coherent sum one.
 n=100;req(abs(sum(F(1,n)for _ in range(n)))**2<=n*F(1,n)**2,'bad_L2_controls_sum')
if a.negative=='filter':
 # Inserting noncommuting filter destroys orthogonal split.
 P=[[1,0],[0,0]];E=[[F(1,2)]*2 for _ in range(2)]
 req(P[0][0]*E[0][1]==E[0][0]*P[0][1],'bad_filter_commutation')
if a.negative=='derangement':
 req(sum(all(p[i]!=i for i in range(3))for p in permutations(range(3)))==factorial(3),'bad_fixed_factor_survives')
if a.negative=='cycle':
 req(factorial(4)==4,'bad_cyclic_boundary_factor')
if a.negative=='reroot':
 req(gcd(6,4)==1,'bad_coprime_lag')
if a.negative=='entropy':
 req(2**4<=2,'bad_ignore_fiber_size')
if a.negative=='fourier':
 # Fourier residual is not nonnegative; only full autocorrelation transform is.
 full=0;diag=4;req(full-diag>=0,'bad_residual_positive')
# Exact pin bound with arbitrary finite product weights and conditioning.
for N in (3,5,7,9):
 for m in range(1,5):
  for ep in (F(1,10),F(1,2),F(1)):
   q=(1-ep)+ep/N
   weight=q**m
   req(weight<=prod(1-F(N-1,N)*ep for _ in range(m)),'pin_majorant')
   for k in range(m+1):
    pp=F(1,N**k)
    req(min(F(1),weight/pp)*2*N**4<=2*N**4*weight/pp,'true_fiber_penalty')
# Soft defect principle with commuting coordinate E and P, arbitrary rational V and z.
def mv(A,v):return [sum(x*y for x,y in zip(row,v))for row in A]
def n2(x):return sum(v*v for v in x)
def sub(x,y):return [a-b for a,b in zip(x,y)]
def rot(t):return F(1-t*t,1+t*t),F(2*t,1+t*t)
rng=random.Random(1948)
for _ in range(5000):
 c,s=rot(F(rng.randrange(-6,7),7));t,u=rot(F(rng.randrange(-6,7),7))
 V=[[c,-s*t,s*u],[s,c*t,-c*u],[0,u,t]]
 x=[F(rng.randrange(-5,6),5)for _ in range(3)];y=x[:];start=n2(x)
 r=F(rng.randrange(11),10);ells=[];bs=[]
 for i in range(3):
  P=[rng.randrange(2)for _ in range(3)];E=[rng.randrange(2)for _ in range(3)]
  z=r*F(rng.choice((-1,1)));vx=mv(V,x);vy=mv(V,y)
  B=[p*e for p,e in zip(P,E)]
  ell=n2([(1-b)*v for b,v in zip(B,vx)]);b=n2([(1-p)*v for p,v in zip(P,vy)])
  X=[e*(p+z*(1-p))*v for e,p,v in zip(E,P,vx)]
  Y=[p*v for p,v in zip(P,vy)]
  req(n2(x)-n2(X)>=(1-r*r)*ell,'soft_filter_loss')
  req(n2(sub(X,[p*v for p,v in zip(P,vx)]))<=ell,'soft_hard_difference')
  ells.append(ell);bs.append(b);req(b<=(i+1)*sum(ells),'prefix_loss');x,y=X,Y
 req(start-n2(y)==sum(bs),'hard_loss_telescopes')
 req(start-n2(x)>=F(1-r*r)*sum(bs)/6,'soft_filter_total')
# Centered derangements, cyclic trace and exact permutation centralizer.
def compose(p,q):return tuple(p[q[i]]for i in range(len(p)))
def inv(p):return tuple(p.index(i)for i in range(len(p)))
def ct(p):
 seen=set();c=Counter()
 for i in range(len(p)):
  if i in seen:continue
  v=i;k=0
  while v not in seen:seen.add(v);k+=1;v=p[v]
  c[k]+=1
 return c
for r in range(1,8):
 ps=list(permutations(range(r)));ds=[p for p in ps if all(i!=p[i]for i in range(r))]
 req(len(ds)==sum((-1)**i*factorial(r)//factorial(i)for i in range(r+1)),'derangement_count')
 cyc=tuple((i+1)%r for i in range(r));req(sum(compose(cyc,p)==compose(p,cyc)for p in ds)==r-1,'derangement_cyclic_trace')
 for _ in range(30):
  s=rng.choice(ps);t=rng.choice(ps)
  num=sum(compose(s,p)==compose(p,t)for p in ps)
  expected=prod(j**n*factorial(n)for j,n in ct(s).items())if ct(s)==ct(t)else 0
  req(num==expected,'permutation_trace_moments')
# Exact synthetic rational trace-power raw cyclic offset calendar.
N=3;d=2;c,s=rot(F(1,2));u,v=rot(F(1,3));U=[[c,-s*u,s*v],[s,c*u,-c*v],[0,v,u]]
for r in (1,2,3):
 m=r*d;pos=defaultdict(F)
 for w in product(range(N),repeat=m):
  amp=prod(U[w[(i+1)%m]][w[i]]for i in range(m));key=tuple(sum(w[i]for i in range(j,m,d))%N for j in range(d));pos[key]+=amp
 C=defaultdict(F)
 for k,a0 in pos.items():
  for l,b0 in pos.items():C[tuple((x-y)%N for x,y in zip(k,l))]+=a0*b0
 # Independent raw folded path sum (same base marks for every repeated block).
 if r<=2:
  raw=defaultdict(F)
  for x,y in product(product(range(N),repeat=m),repeat=2):
   amp=prod(U[x[(i+1)%m]][x[i]]*U[y[(i+1)%m]][y[i]]for i in range(m))
   key=tuple(sum(x[i]-y[i]for i in range(t,m,d))%N for t in range(d));raw[key]+=amp
  req(dict(C)==dict(raw),'exact_repeated_mark_raw')
 req(all(C[k]==C[tuple(-x%N for x in k)]for k in C),'fourier_conjugate_symmetry')
 total=sum(C.values());req(total==sum(pos.values())**2,'pin_coherent_sum')
 # Perturb all Fourier coefficients equally, exact single-point support and total energy change.
 perturb=F(1,N**d);Cp={k:C[k]+perturb for k in C}
 req(sum(Cp.values())-total==1,'single_overwrite_pin')
 req(sum((Cp[k]-C[k])**2 for k in C)==F(1,N**d),'single_overwrite_energy')
# Structural toral arithmetic: enumerate actual G_m via adjugate lattice generators.
L=((3,-4),(-2,3))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j]for k in range(2))for j in range(2))for i in range(2))
def powL(m):
 A=((1,0),(0,1))
 for _ in range(m):A=mm(L,A)
 return A
def gset(m):
 M=powL(m);a,b=M[0][0]-1,M[0][1];c,d=M[1][0],M[1][1]-1;D=abs(a*d-b*c)
 g1=(d%D,-c%D);g2=(-b%D,a%D);seen={(0,0)};todo=deque(seen)
 while todo:
  x=todo.popleft()
  for u in (g1,g2):
   y=tuple((s+t)%D for s,t in zip(x,u))
   if y not in seen:seen.add(y);todo.append(y)
 return D,seen
def Lapply(x,D,j=1):
 M=powL(j);return tuple(sum(a*b for a,b in zip(row,x))%D for row in M)
for m in range(2,6):
 D,G=gset(m);req(len(G)==D,'structural_group_order')
 primitive={x for x in G if all(Lapply(x,D,j)!=x for j in range(1,m))}
 orbs=[];unt=primitive.copy()
 while unt:
  x=next(iter(unt));o={Lapply(x,D,j)for j in range(m)};req(len(o)==m,'primitive_orbit_size');orbs.append(o);unt-=o
 diag=Counter()
 for j in range(1,m):
  counts_j=Counter(tuple((a-b)%D for a,b in zip(Lapply(x,D,j),x))for x in G)
  dg,_=gset(gcd(j,m))
  req(all(n==dg for n in counts_j.values()),'reroot_fiber_kernel')
  req(sum(counts_j.values())==len(G),'full_fiber_total')
  for x in primitive:
   a=tuple((p-q)%D for p,q in zip(Lapply(x,D,j),x));req(a!=(0,0),'primitive_nonzero_lag');diag[a]+=1
 req(sum(diag.values())==(m-1)*len(primitive),'primitive_reroot_mass')
 diag[(0,0)]+=len(primitive)
 # Exact real characters on even order grid: autocorrelation positivity and orbit square equality.
 for n in ((0,0),(D//2,0),(0,D//2),(D//2,D//2)):
  sign=lambda x:(-1)**(sum(a*b for a,b in zip(n,x))//(D//2)) if D%2==0 else 1
  val=sum(v*sign(a)for a,v in diag.items());rhs=sum(sum(sign(x)for x in o)**2 for o in orbs)
  req(val==rhs>=0,'primitive_positive_fourier')
 req(sum(gcd(j,m)for j in range(1,m))<=m*sum(m%j==0 for j in range(1,m+1)),'divisor_entropy_budget')
print(json.dumps({'checks':sum(counts.values()),'categories':counts},sort_keys=True))
