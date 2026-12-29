from fractions import Fraction as F
from itertools import product,combinations
from collections import Counter,defaultdict
from math import factorial,comb,prod
counts=Counter()
def ck(c,k):
 if not c:raise ArithmeticError(k)
 counts[k]+=1
def add(a,b,N):return tuple((x+y)%N for x,y in zip(a,b))
def sub(a,b,N):return tuple((x-y)%N for x,y in zip(a,b))
def sh(a,p=1):return a[p:]+a[:p]
def L(a,N):return tuple((6*x-y-z)%N for x,y,z in zip(a,sh(a),sh(a,-1)))
# Exact seam contraction using small integer noncommuting 2x2 matrices.
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
A=((1,2),(3,-1));B=((0,1),(-2,1));C=((3,0),(1,-2))
for r in range(2,7):
 for Ms in product((A,B,C),repeat=r):
  M=((1,0),(0,1))
  for X in Ms:M=mm(M,X)
  lhs=M[0][0]+M[1][1]
  rhs=sum(prod(Ms[i][x[(i-1)%r]][x[i]] for i in range(r)) for x in product((0,1),repeat=r))
  ck(lhs==rhs,'2063_cyclic_seam')
 for f in product((0,1),repeat=r):ck((f==sh(f))==(len(set(f))==1),'2063_flags')
for p in range(1,14):
 for bits in product((0,1),repeat=p):
  bad=sum(bits);good_edges=sum(not(bits[i] or bits[i+1]) for i in range(p-1))
  ck(good_edges>=max(0,p-1-2*bad),'2063_internal')
  cyc=sum(not(bits[i] or bits[(i+1)%p]) for i in range(p))
  ck(cyc>=p-2*bad,'2063_cyclic')
def setparts(n):
 if n==0:yield ();return
 for p in setparts(n-1):
  yield p+((n-1,),)
  for j in range(len(p)):yield p[:j]+(p[j]+(n-1,),)+p[j+1:]
def J(p):return sum(len(b) for b in p if len(b)>=2)
for n in range(2,8):
 for p in setparts(n):
  ck(sum(len(b)//2 for b in p)*3>=J(p),'2063_pairpay')
  for i,j in combinations(range(len(p)),2):
   q=tuple(b for z,b in enumerate(p) if z not in (i,j))+(p[i]+p[j],)
   ck(J(q)>=J(p),'2063_merge')
# exact force fibres and affine periods in odd composite modulus, true cyclic gauge recurrence at all words.
for N,m in ((3,3),(3,4),(3,6),(5,4),(9,3),(9,4),(15,3)):
 G=list(product(range(N),repeat=m));fib=defaultdict(list)
 for d in G:
  r=L(d,N);fib[r].append(d)
  x=tuple((d[(j+1)%m]-6*d[j])%N for j in range(m));h=tuple((-r[(j+1)%m])%N for j in range(m))
  ck(all((h[j]-(d[j]+x[(j+1)%m]))%N==0 and (x[j]+6*d[j]-d[(j+1)%m])%N==0 for j in range(m)),'2064_gauge')
 K=len(fib[(0,)*m]);ck(K<=N*N,'2064_kernelrank');ck(all(len(v)==K for v in fib.values()),'2064_equal_fibres')
 for p in range(1,m):
  if m%p:continue
  seen=defaultdict(list)
  for r,ds in fib.items():
   for d in ds:
    h=sub(sh(d,p),d,N);ck((sh(r,p)==r)==(L(h,N)==(0,)*m),'2066_period_equiv')
    if sh(r,p)==r:seen[h].append(d)
  ck(len(seen)<=N*N,'2066_kernel_coset_count')
  for h,ds in seen.items():
   ck(len(ds)==N**p,'2066_coset_size')
   ck(all(sh(sub(d,ds[0],N),p)==sub(d,ds[0],N) for d in ds),'2066_affine')
# finite field exact partial Parseval with signed integer fibre array and complete local force test.
for N,m,q in ((3,3,109),(5,3,101),(9,2,109)):
 g=next(g for g in range(2,q) if pow(g,N,q)==1 and len({pow(g,i,q) for i in range(N)})==N)
 G=list(product(range(N),repeat=m))
 B=Counter()
 for d in G:B[L(d,N)]+=sum((i+1)*x*x for i,x in enumerate(d))-m
 for i in range(m):
  V=list(product(range(N),repeat=m-1))
  for h in range(N):
   a={r[:i]+r[i+1:]:val for r,val in B.items() if r[i]==h}
   def ft(v):return sum(val*pow(g,sum(x*y for x,y in zip(r,v))%N,q) for r,val in a.items())%q
   rhs=sum(ft(v)*ft(tuple(-x%N for x in v)) for v in V)*pow(N**(m-1),-1,q)%q
   ck(sum(val**2 for val in a.values())%q==rhs,'2064_partial_parseval')
 # annihilator average (finite field), p=1 constraint all x equal
 H=[(x,)*m for x in range(N)]
 Hp=[v for v in G if sum(v)%N==0]
 for r in G:
  val=sum(pow(g,sum(x*y for x,y in zip(v,r))%N,q) for v in Hp)*pow(len(Hp),-1,q)%q
  ck(val==int(r in H),'2066_subgroup')
# Local Ward exponent identity; exact common translation preserves all difference-only tests, including adjacent selected dates.
for N in (3,5,9,15):
 inv2b=pow(8,-1,N);b=4;m=3
 for x,y in product(product(range(N),repeat=m),repeat=2) if N<=5 else [(tuple((i+j)%N for j in range(m)),tuple((i*j+1)%N for j in range(m))) for i in range(N)]:
  d=sub(x,y,N);r=L(d,N)
  def phase(z):return sum((3*z[(j+1)%m]**2-2*z[(j+1)%m]*z[j]+3*z[j]**2)*inv2b for j in range(m))%N
  for u in ((1,0,0),(1,2,0),(1,1,1)):
   xp=add(x,tuple(b*t for t in u),N);yp=add(y,tuple(b*t for t in u),N)
   ck((phase(xp)-phase(yp)-phase(x)+phase(y))%N==sum(a*c for a,c in zip(r,u))%N,'2066_Ward')
   ck(L(sub(xp,yp,N),N)==r,'2066_invariant_test')
# Prouhet signs, polynomial finite differences and histogram preservation.
for r in range(3,9):
 d=2**r;sg=[(-1)**(r-u.bit_count()) for u in range(d)]
 ck(sum(sg)==0,'2065_balanced')
 for k in range(r):ck(sum(s*u**k for s,u in zip(sg,range(d)))==0,'2065_lower_moments')
 ck(sum(s*u**r for s,u in zip(sg,range(d)))==factorial(r)*2**(r*(r-1)//2),'2065_r_derivative')
 for j in (-50,-1,0,12,55):
  ck(sum(s*(j+u)**r for s,u in zip(sg,range(d)))==factorial(r)*2**(r*(r-1)//2),'2065_shifted')
  ck(all(sg[u^1]==-sg[u] for u in range(d)),'2065_date_map')
 A=tuple(int(s<0) for s in sg);B=tuple(int(s>0) for s in sg)
 for K in range(1,9):
  hist=Counter(A*K)
  for flips in product((0,1),repeat=K):
   target=tuple(v for t in flips for v in (B if t else A))
   ck(Counter(target)==hist and sum(x!=y for x,y in zip(target,A*K))==d*sum(flips),'2065_hypercube')
print(dict(sorted(counts.items())),sum(counts.values()))
