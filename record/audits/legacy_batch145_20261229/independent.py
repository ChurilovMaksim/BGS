"""Independent finite constituent tests: no semiclassical, LW, or pin claim."""
from itertools import product, permutations, combinations
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import gcd,prod, factorial
import random,json,sys
rng=random.Random(19571960)
counts=Counter()
def require(cond,label):
 if not cond: raise ArithmeticError(label)
 counts[label]+=1
def center(x,n): return (x+n//2)%n-n//2
def l1(x,n):return sum(abs(center(a,n)) for a in x)
def plus(x,y): return tuple(a+b for a,b in zip(x,y))
def om(x,y):return sum(x[2*i]*y[2*i+1]-x[2*i+1]*y[2*i] for i in range(len(x)//2))
for _ in range(10000):
 n=rng.choice([3,5,7,15,41,123,1681]); r=rng.randrange(1,5)
 k=tuple(rng.randrange(-n//2,n//2+1) for _ in range(2*r)); l=tuple(rng.randrange(-3,4) for _ in k); w=plus(k,l)
 a=1+l1(k,n);b=1+l1(w,n);L=sum(abs(z) for z in l); s=rng.randrange(1,5)
 require(abs(a-b)<=L,'modular_metric')
 require(max(a,b)<=min(a,b)*(1+L),'weight_ratio')
 require(a*abs(a**(2*s)-b**(2*s))<=2*s*L*(1+L)**(3*s-1)*a**s*b**s,'weighted_commutator')
 kc=tuple(center(z,n) for z in k)
 require((om(l,k)-om(l,kc))%n==0 and abs(om(l,kc))<=L*l1(k,n),'wrapped_weyl')
 Sk=tuple(z for j in range(0,2*r,2) for z in (3*k[j]+4*k[j+1],2*k[j]+3*k[j+1]))
 require(l1(Sk,n)<=7*l1(k,n),'bare_permutation_weight')
 lam=tuple(rng.randrange(-4,5) for _ in range(r)); cap=max(1,max(map(abs,lam)))
 require(abs(center(sum(lam[i]*kc[2*i] for i in range(r)),n))<=cap*l1(k,n),'small_label_strip')
# Weighted skew commutator as exact quadratic derivative, and nested
# projection losses on nontrivial rational orthogonal rotations.
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def norm2(a):return dot(a,a)
def cut(a,S):return [x if i in S else F(0) for i,x in enumerate(a)]
def sub(a,b):return [x-y for x,y in zip(a,b)]
def rotate(x):
 x=x[:]
 for j in range(0,len(x)-1,2):
  a,b=x[j],x[j+1]
  x[j]=(3*a-4*b)/5;x[j+1]=(4*a+3*b)/5
 return x
for _ in range(1000):
 d=6;x=[F(rng.randrange(-7,8),9) for i in range(d)]
 require(norm2(rotate(x))==norm2(x),'rational_rotation')
 small=[];large=[]
 for j in range(3):
  a={i for i in range(d) if rng.randrange(2)}; b=a|{i for i in range(d) if rng.randrange(2)}
  small.append(a);large.append(b)
 u=cut(rotate(x),small[0]);y=cut(rotate(u),small[1]);q=cut(rotate(y),small[2])
 z=cut(rotate(u),large[1]);Q=cut(rotate(z),large[2])
 L=norm2(u)-norm2(q);Lb=norm2(u)-norm2(Q)
 require(L>=0 and Lb>=0 and Lb<=3*L,'nested_two_step_loss')
 x0=x[:];y0=x[:];tails=F(0)
 for j,a in enumerate(small,1):
  y0=rotate(y0);x0=cut(rotate(x0),a);tails+=norm2(sub(y0,cut(y0,a)))
  require(norm2(sub(x0,y0))<=j*tails,'projected_path_telescope')
# exact structural torus groups via integer adjugate column generation, not
# numerical roots or approximated propagators
def mm(A,B):return tuple(tuple(sum(A[i][h]*B[h][j] for h in range(2)) for j in range(2)) for i in range(2))
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def adj(A):return ((A[1][1],-A[0][1]),(-A[1][0],A[0][0]))
I=((1,0),(0,1));L=((3,-4),(-2,3));G=I
for m in range(1,5):
 G=mm(G,L); B=tuple(tuple(G[i][j]-I[i][j] for j in range(2)) for i in range(2));D=abs(det(B));A=adj(B)
 gens=[(A[0][i]%D,A[1][i]%D) for i in range(2)]
 tor=lambda p:tuple(x%D for x in p)
 roots={(0,0)};stack=[(0,0)]
 while stack:
  x=stack.pop()
  for g in gens:
   y=tor(plus(x,g))
   if y not in roots:roots.add(y);stack.append(y)
 require(len(roots)==D,'root_group')
 orb={}
 for x in roots:
  y=tor(mv(L,x));d=1
  while y!=x:y=tor(mv(L,y));d+=1
  require(m%d==0,'least_period');orb[x]=d
 geot=sum(orb.values())
 for N in (3,5,9,15,41):
  rad=[v for v in roots if all(N*a%D==0 for a in v)]
  grid=sum(all(a%N==0 for a in mv(B,p)) for p in product(range(N),repeat=2))
  require(grid==len(rad),'grid_radical_count')
  geoK=0
  for x in roots:
   y=x
   for j in range(orb[x]):
    geoK+=tor(tuple(a-b for a,b in zip(y,x))) in set(rad)
    y=tor(mv(L,y))
  require(D<=geoK<=geot,'geometric_diagonal_normalization')
  for v0 in rad:
   v=tuple(F(a,D) for a in v0); w=mv(B,v)
   require(all(z.denominator==1 and int(z)%2==0 for z in w),'radical_even_winding')
   for x0 in list(roots)[:16]:
    x=tuple(F(a,D) for a in x0); n=mv(B,x)
    # Weyl three-displacement product using original symplectic convention;
    # compare direct multiplication phase to collected formula, exact
    sig=lambda a,b:a[1]*b[0]-a[0]*b[1]
    neg=lambda a:tuple(-z for z in a)
    exponent=N*(sig(v,neg(n))+sig(plus(v,neg(n)),neg(mv(G,v))))
    collected=-N*(2*sig(v,n)+sig(w,n)+sig(v,w))
    require(exponent==collected,'weyl_conjugation_phase')
    require(collected.denominator==1 and int(collected)%2==0,'radical_even_phase')
    require((n[0]*n[1]-(n[0]+w[0])*(n[1]+w[1]))%2==0,'deck_even_parity')
# Integer 41-adic order lifted square root; check reciprocal valuation and
# exact diagonal conjugation fixed-grid cardinal formula without large grids.
for k in range(1,9):
 N=41**k
 if k==1:s=17
 else:
  old=41**(k-1);s=next(s+j*old for j in range(41) if (s+j*old)**2%N==2)
 lam=(3+2*s)%N; inv=pow(lam,-1,N)
 order=5*41**(k-1)
 require(pow(lam,order,N)==1 and pow(lam,order//5,N)!=1,'41adic_order5')
 if k>1:require(pow(lam,order//41,N)!=1,'41adic_primary_order')
 for m in [1,2,5,10,205,5*41**(k-1),5*41**k]+[rng.randrange(1,10*N) for _ in range(30)]:
  f=gcd(pow(lam,m,N)-1,N);h=gcd(pow(inv,m,N)-1,N)
  v=m//5;r=0
  if m%5==0:
   r=1
   while v%41==0 and r<k:r+=1;v//=41
  require(f==h==41**r,'reciprocal_valuation')
# 1959 exact isotropic pair covariance, arbitrary real correlations in phases;
# no assertion about native charges.
for N in range(2,19):
 ds=[tuple(F(rng.randrange(-9,10),11) for _ in range(N)) for j in range(12)]
 for d in ds:
  dc=[x-sum(d)/N for x in d]
  mean=sum((d[i]-d[j]) for i in range(N) for j in range(N) if i!=j)/ (N*(N-1))
  ms=sum((d[i]-d[j])**2 for i in range(N) for j in range(N) if i!=j)/ (N*(N-1))
  require(mean==0 and ms==F(2,N-1)*norm2(dc),'isotropic_covariance')
 for i in range(N):
  for j in range(N):
   def coord(a,b,k):return (a==k)-(b==k)
   x=F(sum(coord(a,b,i)*coord(a,b,j) for a in range(N) for b in range(N) if a!=b),N*(N-1))
   require(x==F(2,N-1)*(int(i==j)-F(1,N)),'isotropic_matrix')
# exponent budget b=N^q,R=N^s (strict negative exponents needed).
for q in range(-20,41):
 for s in range(-30,61):
  q0=F(q,40);s0=F(s,40)
  if 2*q0+s0-1<0 and 2*q0-s0<0: require(q0<F(1,4),'single_cut_exponent')
# exact dyadic geometric coefficient budget for doubling phase ring represented
# by pairs, epsilon=4^-k: sum sqrt(2^j epsilon)*2^-j <= C sqrt(eps).
for k in range(1,40):
 v=sum(F(1,2**j) for j in range(k+1))
 require(v<2,'dyadic_geometric')
# 1960 group set recursion, atom permutations, exact disjoint matching IE.
def all_matchings(S):
 if not S: yield (); return
 i,*rest=sorted(S)
 yield from all_matchings(set(rest))
 for j in rest:
  for u in all_matchings(set(rest)-{j}):yield ((i,j),)+u
def blocks(r,fam):
 a=defaultdict(set)
 for i in range(r):a[tuple(i in S for S in fam)].add(i)
 return list(a.values())
def commute_pi(p,a):return all({p[i] for i in S}==S for S in a)
def trans(p):return {tuple(sorted((i,p[i]))) for i in range(len(p)) if p[i]!=i and p[p[i]]==i}
for r in range(1,7):
 allS=[set(i for i in range(r) if j>>i&1) for j in range(1,1<<r)]
 nums=(2**len(allS) if r<=3 else 120)
 for t in range(nums):
  fam=[S for j,S in enumerate(allS) if (t>>j&1)] if r<=3 else rng.sample(allS,rng.randrange(1,min(8,len(allS))+1))
  if not fam or set.union(*fam)!=set(range(r)):continue
  A=blocks(r,fam)
  for a in A:
   cur=next(S for S in fam if a<=S).copy();length=1
   for S in fam:
    if a<=S:cur&=S;length=2*length+2
    else:cur-=S;length=3*length+2
   require(cur==a and length<=5**len(fam),'bounded_atom_word')
  ps=[p for p in permutations(range(r)) if all(p[i]!=i for i in range(r))]
  expected=prod(sum(all(x[i]!=i for i in range(len(a))) for x in permutations(range(len(a)))) for a in A)
  require(sum(commute_pi(p,A) for p in ps)==expected,'atom_derangement_rank')
  Ms=list(all_matchings(set(range(r))))
  for p in ps:
   keep=commute_pi(p,A)
   require(keep==commute_pi(p,fam),'membership_permutation')
   matches=0
   for M in Ms:
    aug=blocks(r,fam+[set(pair) for pair in M])
    valid=commute_pi(p,aug)
    ref=keep and set(M)<=trans(p)
    require(valid==ref,'matching_augmented_atoms')
    if valid:matches+=(-1)**len(M)
   require(matches==int(keep and not trans(p)),'matching_sign_ie')
  rots=[tuple((i+k)%r for i in range(r)) for k in range(r)]
  for p in ps:
   fixed_cyc=all(p[(i+1)%r]==(p[i]+1)%r for i in range(r))
   if fixed_cyc:require(p in rots,'rotation_boundary')
# Exact finite affine image size and Hamming ball counting, including composite N.
for N,r in [(3,2),(4,2),(9,3),(6,3),(5,4)]:
 for _ in range(25):
  fam=[{i for i in range(r) if rng.randrange(2)} for j in range(3)]
  fam=[S for S in fam if S]
  if not fam:continue
  image={tuple(sum(x[i] for i in S)%N for S in fam) for x in product(range(N),repeat=r)}
  require(N<=len(image)<=N**len(fam),'aggregate_image')
if '--negative' in sys.argv:
 k=sys.argv[sys.argv.index('--negative')+1]
 if k=='wrap':
  # Wrongly treat the centered signed representative as a Lipschitz real lift.
  require(abs(center(22,41)-center(20,41))<=2,'negative_raw_signed_wrap')
 elif k=='parity':
  # The odd-N hypothesis is essential to this parity argument: N=2, v=(1/2,0).
  B=((2,-4),(-2,2));w=mv(B,(F(1,2),F(0)))
  require(all(int(z)%2==0 for z in w),'negative_even_dimension_parity')
 elif k=='rank':
  # The full collective permutation (0 2)(1 3) crosses distinct atoms.
  require(commute_pi((2,3,0,1),[{0,1},{2,3}]),'negative_cross_atom_invariant')
 elif k=='noise':
  # At the claimed ceiling q=1/4, no strict r can satisfy both constraints.
  require(any(F(1,2)+s<1 and F(1,2)<s for s in [F(i,100) for i in range(1,100)]),'negative_critical_single_cut')
 elif k=='cut':
  # Further projection may increase a product norm: V=I, outer projections
  # are e1,e2, hard middle I, narrowed middle onto (1,1)/sqrt2.
  x=[F(1),F(0)]; hard=cut(x,{1}); mid=[sum(x)/2]*2
  require(norm2(cut(mid,{1}))<=norm2(hard),'negative_false_norm_monotonicity')
 elif k=='matching':
  # A cross-atom opposite pair {0,2} splits both atoms into singletons.
  a=blocks(4,[{0,1},{2,3},{0,2}])
  require(all(len(S)>=2 for S in a),'negative_cross_atom_matching')
 elif k=='fiber':
  # The common fixed group for m=2,j=1 has four toral roots, not a singleton.
  B=((2,-4),(-2,2));D=abs(det(B));A=adj(B)
  gens=[(A[0][i]%D,A[1][i]%D) for i in range(2)]
  pts={(0,0)};front=[(0,0)]
  while front:
   x=front.pop()
   for v in gens:
    y=tuple(z%D for z in plus(x,v))
    if y not in pts:pts.add(y);front.append(y)
  require(len(pts)==1,'negative_wrong_gcd_fiber')
 else:raise ValueError(k)
print(json.dumps({'checks':sum(counts.values()),'categories':dict(sorted(counts.items()))},sort_keys=True))
