"""Finite author gate: arbitrary time permutations, actual cat affine closing and local records."""
import itertools,collections,random,math,json,sys
from fractions import Fraction as F
mut=sys.argv[1] if len(sys.argv)>1 else ''
C=collections.Counter()
def ck(key,cond):
 if not cond:raise ArithmeticError(key)
 C[key]+=1
def comps(n,es):
 p=list(range(n))
 def f(a):
  while a!=p[a]:p[a]=p[p[a]];a=p[a]
  return a
 for a,b in es:p[f(a)]=f(b)
 groups=collections.defaultdict(list)
 for a in range(n):groups[f(a)].append(a)
 return {frozenset(s) for s in groups.values()}
def cyc(x):
 return comps(len(x),enumerate(x))
def pair(a,b):return tuple(sorted((a,b)))
def trans(n,E,ss):
 P=comps(n,E);Q={frozenset(ss[x] for x in A) for A in P}
 TE={pair(ss[a],ss[b]) for a,b in E};s=len(E^TE)
 CK=cyc(ss)
 arrow={A:frozenset(ss[x] for x in A) for A in P}
 if mut=='arrow':arrow={A:next(B for B in P if ss[min(A)] in B) for A in P}
 arrow={A:B for A,B in arrow.items() if B in P}
 ck('valid arrows are EXACT full component images not representative destinations',all(B==frozenset(ss[x] for x in A) for A,B in arrow.items()))
 ck('partial exact component arrow injective',len(set(arrow.values()))==len(arrow))
 ck('only components touching changed edges have missing advancement',len(P)-len(arrow)<=2*s)
 positions={};orders=[];nc=0
 for A in list(P-set(arrow.values()))+list(P):
  if A in positions:continue
  path=[];B=A;z=min(A)
  while B not in positions:
   positions[B]=z;path.append(B)
   if B not in arrow:break
   B=arrow[B];z=ss[z]
  if path[-1] in arrow:
   nc+=1
   U=set().union(*path)
   ck('persistent quotient cycle lifts to a whole invariant union of original time cycles',{ss[i] for i in U}==U)
  orders.append(path)
 ck('paths and closed component families cover every component ONCE',len(positions)==len(P) and all(z in A for A,z in positions.items()))
 ck('constant path budget independent of number of date vertices',len(orders)<=2*s+len(CK) and nc<=len(CK))
 ck('one actual contiguous representative trajectory per component arc',all(all(positions[B]==ss[positions[A]] for A,B in zip(p,p[1:])) for p in orders))
 return P
R=random.Random(93811)
for n in (2,3,4,5):
 ed=list(itertools.combinations(range(n),2));Perm=list(itertools.permutations(range(n)))
 if n==5:Perm=R.sample(Perm,12)
 for so in Perm:
  for mask in range(1<<len(ed)):
   E={e for b,e in enumerate(ed) if mask>>b&1}
   trans(n,E,so)
for n in range(6,45):
 for j in range(24):
  pp=list(range(n));R.shuffle(pp)
  ed=[pair(*R.sample(range(n),2)) for _ in range(R.randrange(n,3*n))]
  trans(n,set(ed),pp)
# Exact calendars with arbitrary lag order; direct Euler when every connected component is a path or full alternating cycle.
for m in range(3,29):
 S=list(range(1,m))+[0]+list(range(m+1,2*m))+[m]
 for d in range(1,m):
  g=math.gcd(m,d);q=m//g
  for l in {max(1,m//2-1),(m+1)//2,2*m//3-1,min(m-1,m//2+2)}:
   for j in range(min(m,4)):
    st=(j*m//4)%m;E={(t,m+t) for t in range(l)}|{((st+t)%m,m+(st+t+d)%m) for t in range(l)}
    TE={pair(S[a],S[b]) for a,b in E};s=len(E^TE)
    ck('two contiguous different offset matchings have only four transported boundary changes',s<=4 and len(E)==2*l)
    CC=trans(2*m,E,S);A=set(range(l));B={(st+t)%m for t in range(l)}
    complete=sum(all(t in A and t in B for t in range(h,m,g)) for h in range(g))
    ck('Euler correction exactly counts intact date-residue cycles',len(CC)==2*m-len(E)+(0 if mut=='cycle' else complete))
    if q>=3 and m-l>=g:ck('any sufficiently long complementary interval cuts every growing-order cycle',complete==0)
    # affine full second matching: equations cancel on comparison of two feasible pairs; same component rank.
    E2={(t,m+(t+d)%m) for t in range(m)}|{(t,m+t) for t in range(l)}
    P2=comps(2*m,E2)
    if r:= (l*2>=m and 3*l<2*m):
     ck('affine radical full matching dimension obeys half-clock bound with actual gcd',len(P2)<=max(m-l,m//2))
    if m%3==0 and l>m//2 and q==2 and st==0:
     ck('genuinely nonempty cycles guard against false forest assumption',complete>0)
# Calibrated pressure upper in the full independently enumerable two-letter Gibbs model.
w=(F(3,5),F(4,5)); p=math.log(sum(w)); b=math.log(max(w));rho=p/(p-b)
ck('strict irregular positive front >1/2 without substituting uniform potential',.5<rho<2/3 and p+b>0)
for k in range(1,81):
 z=sum(t**k for t in w);bound=sum(w)*(min(w) if mut=='minimize' else max(w))**(k-1)
 ck('calibrated maximum applies to every follower of arbitrarily long connected class',z<=bound)
for m in (3,4,5,6):
 for d in range(1,m):
  for l in range(1,m):
   for j in (0,m//2):
    E={(t,m+t) for t in range(l)}|{((t+j)%m,m+(t+j+d)%m) for t in range(l)}
    CC=comps(2*m,E);T=2*m-len(CC)
    calc=math.prod(sum(v**len(A) for v in w) for A in CC)
    ck('component one-representative pressure upper holds against full finite product',calc<=sum(w)**len(CC)*max(w)**T)
    if m<=4:
     literal=sum(math.prod(w[v] for v in a) for a in itertools.product((0,1),repeat=2*m) if all(a[x]==a[y] for x,y in E))
     ck('literal hard pair-word sum independently equals product over actual connected parameter sets',literal==calc)
# Nonzero allowed template chosen by near maximal time-mean, compatible with all clocks without a divisibility assumption.
for m in range(9,43):
 for d in (1,2,3,4):
  if d>=m:continue
  l=m//2+1;T=(1,)*(l+d)
  for tails in ((0,)*(m-l-d),tuple(i%2 for i in range(m-l-d))):
   x=T+tails;y=T+tails[::-1]
   ck('same deterministic periodic template guarantees TWO original distinct offsets without requiring d|m',all(x[i]==y[i]==y[(i+d)%m] for i in range(l)))
# Literal eigenframe affine d-root closure in native cat: no unshifted periodic-root assumption.
S=(3,4,2,3);I=(1,0,0,1)
def mm(X,Y):
 a,b,c,d=X;e,f,g,h=Y;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def av(X,a):return X[0]*a[0]+X[1]*a[1],X[2]*a[0]+X[3]*a[1]
def plus(a,b):return a[0]+b[0],a[1]+b[1]
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def mod(a,n):return a[0]%n,a[1]%n
def mid(a,n):return ((a[0]+n//2)%n-n//2,(a[1]+n//2)%n-n//2)
pw=[I]
for j in range(46):pw.append(mm(pw[-1],S))
def DD(i):
 a,b,c,d=pw[i];return a-1,b,c,d-1
def adj(A):a,b,c,d=A;return d,-b,-c,a
def den(i):a,b,c,d=DD(i);return abs(a*d-b*c)
def root(i,n):return mod(tuple(-x for x in av(adj(DD(i)),n)),den(i))
def gs(d):
 q=den(d);vv=[root(d,b) for b in ((1,0),(0,1))];G=[(0,0)];seen=set(G)
 for x in G:
  for v in vv:
   y=mod(plus(v,x),q)
   if y not in seen:G.append(y);seen.add(y)
 return G
for d in range(1,5):
 h=den(d);gg=gs(d)
 for m in (12,24,36):
  q=den(m);v=root(m,(0,1))
  for z0 in gg[::max(1,len(gg)//5)]:
   for j in range(m):
    z=mod(tuple(t*(q//h) for t in z0),q);w=mod(plus(z,av(pw[j],v)),q);raw=mid(av(DD(d),w),q)
    a=av(adj(DD(d)),raw);zz=mod(tuple(h*x+(-1 if mut=='affine' else 1)*u for x,u in zip(w,a)),q*h)
    ck('affine shadow produces an exact true d-periodic point in the original torus',mod(av(DD(d),zz),q*h)==(0,0))
    K=d+2
    if all(max(map(abs,mid(av(pw[t],raw),q)))<q/500 for t in range(K)):
     W=tuple(h*x for x in w)
     ck('closed d-root actually shadows the original coherent interval at all dates',all(max(map(abs,mid(av(pw[t],sub(W,zz)),q*h)))<q*h/25 for t in range(K)))
  # Distinct d-roots cannot be in one tube for a complete period (enough to test differences).
 for v in gg[1:]:ck('arbitrary template center has at most one d-root within a small d-date tube',any(max(map(abs,mid(av(pw[t],v),h)))>=h/12 for t in range(d)))
# Categorical Boolean panel inversion support: requiring a close pair forces every nonzero monomial to contain it.
for offsets in ((0,1,7,12),(0,4,9,13),(0,1,2,8,15)):
 m=17;M=1<<len(offsets)
 def near(t):return any(t>>i&1 and t>>j&1 and min((x-y)%m,(y-x)%m)<=2 for i,x in enumerate(offsets) for j,y in enumerate(offsets) if i<j)
 H={t:(3*t*t+7)%17-8 if near(t) else 0 for t in range(M)}
 c={T:sum((1 if mut=='panel' else (-1)**(T.bit_count()-U.bit_count()))*H[U] for U in range(M) if U&~T==0) for T in range(M)}
 for T in range(M):
  ck('full sparse-panel exact coefficients require an actual close pair',c[T]==0 or near(T))
  ck('tested full panel is nonlinear and zero-extension inversion is exact',sum(c[U] for U in range(M) if U&~T==0)==H[T])
# A finite calibration makes an arbitrary potential's Birkhoff weights exactly invariant on cyclic orbits.
for m in range(2,32):
 v=[F(R.randint(-11,11)) for j in range(m)]
 for t in (1,2,4,7,m+3):
  b=[sum(v[(i+j)%m] for j in range(t))/t for i in range(m)]
  ck('averaged potential preserves every full periodic action without per-component endpoint loss',sum(b)==sum(v))
print(json.dumps(C,sort_keys=True));print('PASS: component transport, truthful cyclic endpoints, affine radical calendars, calibrated Gibbs controls, actual toral self-shadow roots and close-panel inversion. No analytic W6/FUP theorem inferred from finite fixtures.')
