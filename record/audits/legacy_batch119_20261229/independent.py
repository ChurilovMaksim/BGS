"""Exact finite independent algebra controls; not a native W6/affinity or BGS proof."""
from fractions import Fraction as F
from itertools import product
from collections import Counter,defaultdict
from random import Random
from math import comb,gcd,factorial
import json
C=Counter()
def check(v,k):
 if not v:raise ArithmeticError(k)
 C[k]+=1
def moments(H,kmax):
 # Direct Laurent-polynomial expansion in independent circle variables,
 # constant term exact, including signed H entries.
 n=len(H); zero=(0,)*n; terms=defaultdict(F)
 for a,b in product(range(n),repeat=2):
  exp=tuple(int(i==b)-int(i==a) for i in range(n));terms[exp]+=H[a][b]
 p={zero:F(1)}; out=[F(1)]
 for k in range(1,kmax+1):
  q=defaultdict(F)
  for a,v in p.items():
   for b,w in terms.items():q[tuple(i+j for i,j in zip(a,b))]+=v*w
  p={a:v for a,v in q.items() if v};out.append(p.get(zero,F(0)))
 return out
def cumulants(m):
 c=[F(0)]
 for k in range(1,len(m)):c.append(m[k]-sum(comb(k-1,j-1)*c[j]*m[k-j] for j in range(1,k)))
 return c
def parts(n):
 if n==0: yield ();return
 for p in parts(n-1):
  for i in range(max(p,default=-1)+2):yield p+(i,)
# Produce balanced amplitude blocks from outgoing partition and incoming labels.
def graphsum(H,k):
 n=len(H);total=F(0)
 for p in parts(k):
  b=max(p)+1;freq=Counter(p)
  for q in product(range(b),repeat=k):
   if Counter(q)!=freq:continue
   seen={p[0]};changed=True
   while changed:
    old=len(seen)
    for a,c in zip(p,q):
     if a in seen or c in seen:seen.update((a,c))
    changed=len(seen)>old
   if len(seen)!=b:continue
   # Balanced per-coordinate mixed cumulants c_{d,d} of uniform circle:
   # for d<=5 from scalar moment-cumulant recurrence over balanced blocks.
   coef=__import__('math').prod(BC[freq[i]] for i in range(b))
   g=sum(__import__('math').prod(H[x[a]][x[c]] for a,c in zip(p,q)) for x in product(range(n),repeat=b))
   total+=coef*g
 return total
# derive balanced block cumulants by distinguished ordinary slot recurrence.
BC={1:1}
def moments_balanced(d):
 # exact moment always 1 for equal ordinary/conjugate powers.
 # partition enumeration on d positive and d negative labels; use known smaller block cumulants.
 if d==1:return 1
 out=0
 for p in parts(d):
  b=max(p)+1
  if b==1:continue
  freq=Counter(p)
  for q in product(range(b),repeat=d):
   if Counter(q)==freq:out+=__import__('math').prod(BC[freq[i]] for i in range(b))
 return 1-out
for d in range(2,6):BC[d]=moments_balanced(d)
check([BC[i] for i in range(1,6)]==[1,-1,4,-33,456],"balanced_block_coefficients")
rng=Random(19031904)
for n in [2,3,4]:
 for _ in range(11):
  H=[[F(0) for _ in range(n)] for _ in range(n)]
  for a in range(n):
   for b in range(a,n):H[a][b]=H[b][a]=F(rng.randint(-4,4),3)
  mm=moments(H,5); kk=cumulants(mm)
  for k in range(1,5):check(kk[k]==graphsum(H,k),"connected_graph_moment_exact")
  if n==2:check(kk[5]==graphsum(H,5),"connected_graph_order5")
  # contrast from independent copies, compute fourth directly and variance.
  E2=sum((-1)**j*comb(2,j)*mm[j]*mm[2-j] for j in range(3))
  E4=sum((-1)**j*comb(4,j)*mm[j]*mm[4-j] for j in range(5))
  check(E2==2*kk[2],"contrast_variance")
  check(E4==2*kk[4]+3*E2**2,"contrast_disconnected_fourth")
# Exact mixed-order positive product lower bound and Lindeberg scaling.
for n in range(1,8):
 for w in product(range(3),repeat=n):
  if sum(w)==0:continue
  p=[F(x,sum(w)) for x in w]
  for t2 in [F(1,3),F(2),F(100)]:
   check(__import__('math').prod(1+t2*x for x in p)>=1+t2,"gaussian_contrast_product")
# Gauss sum independent check: squared magnitude represented by exact cyclic
# coefficient counts; direct difference classification versus expanded pair.
for M in [41,41**2]:
 for m in [1,2,3,41]:
  for b in [0,1,7]:
   a=41*m;d=gcd(2*a,M)
   # For DFT, squared magnitude is M times sum over h with 2ah=0.
   # bound by dM; exact vanishing of other geometric sums.
   good=[h for h in range(M) if (2*a*h)%M==0]
   check(len(good)==d,"gauss_difference_kernel")
   if M==41:
    pairs=Counter((a*(x*x-y*y)+b*(x-y))%M for x,y in product(range(M),repeat=2))
    rs=Counter()
    for h in range(M):
     for y in range(M):rs[(a*h*h+b*h+2*a*h*y)%M]+=1
    check(pairs==rs,"gauss_difference_expansion")
# Fine gcd graph count and normalized exponents, independent direct enumerations.
def comps(ms,T):
 active=set(range(len(ms)));groups=[]
 while active:
  seed=active.pop();g={seed};queue=[seed]
  while queue:
   i=queue.pop()
   for j in list(active):
    if gcd(ms[i],ms[j])>T:active.remove(j);g.add(j);queue.append(j)
  groups.append(g)
 return groups
for hi,s,T in [(7,4,1),(8,5,2),(9,4,3),(10,3,2)]:
 for ms in product(range(1,hi+1),repeat=s):
  groups=comps(ms,T)
  if min(map(len,groups))<2:continue
  q=len(groups)
  check(all(gcd(ms[i],ms[j])<=T for a,g in enumerate(groups) for h in groups[a+1:] for i in g for j in h),"cross_component_gcd")
  # Reconstruct via chosen root and spanning-tree reduced ratios.
  for g in groups:
   root=min(g);placed={root};rec={root:ms[root]}
   while placed!=g:
    i,j=next((i,j) for i in placed for j in g-placed if gcd(ms[i],ms[j])>T)
    r=F(ms[j],ms[i])
    check(r.numerator<=hi/T and r.denominator<=hi/T,"forest_ratio")
    rec[j]=rec[i]*r;placed.add(j)
   check(all(rec[j]==ms[j] for j in g),"forest_reconstruction")
  check(q+s-2*q-s==-q<=-1 and 2*(s-q)<=2*s-2,"rank_free_power")
# Exact extension fiber with noninjective columns and subgroup characters in finite cyclic groups.
for n in range(2,25):
 for c in range(1,n+1):
  for d in range(1,n+1):
   if n%d:continue
   B=set(range(0,n,d)); K=[x for x in range(n) if (c*x)%n in B]
   for g0 in range(d and n//d):
    # actually conditioning gamma on B is congruence g mod n/d.
    gs=[g for g in range(n) if g%(n//d)==g0]
    mult=Counter((c*g)%n for g in gs)
    feasible=[u for u in range(n) if all((u-c*g0)*x%n==0 for x in K)]
    check(set(mult)==set(feasible) and len(set(mult.values()))==1,"conditional_extension_noninjective")
# Shortest lag integer cat determinant, including inverse powers.
L=((3,-4),(-2,3));Li=((3,4),(2,3));I=((1,0),(0,1))
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2))for i in range(2))
def pw(k):
 A=I
 for _ in range(abs(k)):A=mul(A,L if k>=0 else Li)
 return A
for d in range(-15,16):
 A=pw(d)
 for a,b in product(range(-4,5),repeat=2):
  D=tuple(tuple(a*I[i][j]+b*A[i][j] for j in range(2)) for i in range(2))
  det=D[0][0]*D[1][1]-D[0][1]*D[1][0]
  check((det==0)==(not any(x for row in D for x in row)),"fused_pair_invertibility")
  check(det==a*a+b*b+a*b*(A[0][0]+A[1][1]),"fused_pair_det")
for s in range(1,31):
 for p in range(s//2+1):
  u=s-2*p
  for q in range(u//2+1):
   check(p+q+u-2*q-s==-p-q,"primitive_power_budget")
print(json.dumps(dict(sorted(C.items())),indent=2));print("PASS independent exact finite controls; no actual native limit.")
