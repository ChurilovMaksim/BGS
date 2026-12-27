if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import permutations,combinations,product
from math import factorial
import random
rng=random.Random(1053)
p=41; N=p**2
r=next(x for x in range(17,N,p) if x*x%N==2); lam=(3+2*r)%N
assert pow(lam,5,N)==1+2*p
def inv(a):return pow(a,-1,N)
def rank(a,p=41):
 a=[list(x) for x in a]; i=0
 for j in range(len(a[0])):
  k=next((k for k in range(i,len(a)) if a[k][j]%p),None)
  if k is None: continue
  a[k],a[i]=a[i],a[k]; v=pow(a[i][j],-1,p);a[i]=[x*v%p for x in a[i]]
  for h in range(i+1,len(a)):
   v=a[h][j];a[h]=[(x-v*y)%p for x,y in zip(a[h],a[i])]
  i+=1
 return i
def prefixes(order,lens):
 out=[0]*len(order);s=0
 for i in order:out[i]=s;s+=lens[i]
 return out
def succ(order):return {a:b for a,b in zip(order,order[1:]+order[:1])}
def predmat(order,t):
 k=len(order);M=[[0]*k for _ in range(k)]
 for i,j in zip(order,order[1:]):M[j][i]=1
 M[order[0]][order[-1]]=t
 return M
def cycles(perm):
 seen=set();n=0
 for j in perm:
  if j in seen:continue
  n+=1
  while j not in seen:seen.add(j);j=perm[j]
 return n
def matvec(M,x):return [sum(a*b for a,b in zip(row,x))%N for row in M]
def area(a,b,order):return sum(a[i]*b[j]-a[j]*b[i] for i,j in combinations(order,2))*inv(2)%N
def term(a,b,t):
 A=sum(a)%N;B=sum(b)%N
 assert A%p==B%p==0
 return B*((A//p)*pow((t-1)//p,-1,p)%p+A*inv(2))%N
def roots(order,b,t):
 s=sum(b)%N; assert s%p==0
 return [((s//p)*pow((t-1)//p,-1,p)+sum(b[j] for j in order[order.index(i)+1:]))%N for i in range(len(order))]
checks=0;green=0
for k in range(4,9):
 upper=list(range(k))
 for z in range(125):
  lower=[0]+rng.sample(upper[1:],k-1)
  lens=[40]*k;m=sum(lens)
  if m%41==0:continue
  t=pow(lam,m,N);t1=prefixes(upper,lens);t2=prefixes(lower,lens)
  T=[pow(lam,b-a,N) for a,b in zip(t1,t2)]
  A=predmat(upper,t);B=predmat(lower,t)
  B=[[T[i]*B[i][j]*inv(T[j])%N for j in upper]for i in upper]
  E=[[(B[i][j]-A[i][j])%N for j in upper]for i in upper]
  sa,sb=succ(upper),succ(lower);ia={v:k for k,v in sa.items()};pi={i:ia[sb[i]] for i in upper}
  j=k-cycles(pi)
  assert rank(E)==j
  # confirm prefix gauge formula
  for i,jj in product(upper,repeat=2):
   assert pow(lam,t1[i],N)*E[i][jj]*pow(lam,-t1[jj],N)%N==((i==sb[jj])-(i==sa[jj]))*pow(lam,lens[jj],N)%N
  aa=[rng.randrange(N) for _ in upper];bb=[rng.randrange(N) for _ in upper]
  aa[-1]-=sum(aa)%p;bb[-1]-=sum(bb)%p
  a2=[a*t%N for a,t in zip(aa,T)];b2=[b*inv(t)%N for b,t in zip(bb,T)]
  f=roots(upper,bb,t); f2=[x*y%N for x,y in zip(roots(lower,b2,t),T)]
  assert [(x-y)%N for x,y in zip(matvec(A,f),f)]==[x%N for x in bb]
  assert [(x-y)%N for x,y in zip(matvec(B,f2),f2)]==[x%N for x in bb]
  direct=(area(aa,bb,upper)+term(aa,bb,t)-area(a2,b2,lower)-term(a2,b2,t))%N
  assert direct==sum(a*(x-y) for a,x,y in zip(aa,f,f2))%N
  # analytic rank–cross minor for inversion matrix. Terminal low-rank correction check.
  pos={v:i for i,v in enumerate(lower)}
  C=[[((i<j)-(i>j)-(pos[i]<pos[j])+(pos[i]>pos[j]))*pow(2,-1,p)%p for j in upper]for i in upper]
  assert all(C[i][j]==-C[j][i]%p for i in upper for j in upper)
  h=rank(C)//2
  assert 2*h>=k-cycles(pi)-2
  if h:
   found=False
   for a in combinations(upper,h):
    for b in combinations([i for i in upper if i not in a],h):
     if rank([[C[i][j] for j in b]for i in a])==h:found=True;break
    if found:break
   assert found
  checks+=1
print("1049/1050 exact nontrivial split Green phase, rank and skew minors",checks)
# Independent partition-lattice once-count against literal tuples.
def partitions(n):
 if n==0:yield ();return
 for p in partitions(n-1):
  for j in range(max(p,default=-1)+2):yield p+(j,)
def p_rank(p):return len(p)-len(set(p))
def refines(p,q):return all(p[i]!=p[j] or q[i]==q[j] for i in range(len(p)) for j in range(i))
def mob(p,q):
 ans=1
 for j in set(q):
  v=len({p[i] for i in range(len(p)) if q[i]==j})
  ans*=(-1)**(v-1)*factorial(v-1)
 return ans
def eqpart(x):
 d={};return tuple(d.setdefault(v,len(d))for v in x)
n=0
for k in range(2,6):
 P=list(partitions(k));lib=list(permutations(range(k)))[::3]
 for tup in product(range(3),repeat=k):
  pi=eqpart(tup)
  direct=len({tuple(tup[i] for i in m)for m in lib})
  total=0
  for a in P:
   reps=len({tuple(a[i] for i in m)for m in lib})
   total+=reps*sum(mob(a,b) for b in P if refines(a,b) and refines(b,pi))
  assert direct==total;n+=1
print("1050 Boolean partition inversion",n)
# 1051 determinant and S^5 exact.
S=((3,4),(2,3))
def mul(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2))for j in range(2))for i in range(2))
S5=((1,0),(0,1));sums=[[0]*2 for _ in range(2)]
for i in range(5):
 for a,b in product(range(2),repeat=2):sums[a][b]+=S5[a][b]
 S5=mul(S5,S)
assert S5==((3363,4756),(2378,3363))
assert all(x%p==0 for row in sums for x in row)
print("1051 support block cancellation and determinant division")
# 1048/1053 independent determinant ratio + hook adjacencies without symbolic library.
# Use real unitary eigenvalues ±1; elementary and complete recurrence.
def pmul(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return c
n=0
for N0 in range(2,10):
 for minus in range(N0+1):
  lam0=[-1]*minus+[1]*(N0-minus)
  D=[1]
  for x in lam0:D=pmul(D,[1,-x])
  H=[1]
  for i in range(1,20):H.append(-sum(D[j]*H[i-j] for j in range(1,min(i,N0)+1)))
  for m in range(1,20):
   Q=[D[j]*H[m-j] for j in range(min(m,N0)+1)]
   P=[];s=0
   for j in range(len(Q)-1):s+=Q[j];P.append(s)
   assert sum(Q)==0 and pmul([1,-1],P)==Q and sum(P)==sum(x**m for x in lam0)
   # recurrence coefficientwise m>N
   if m>N0:
    for j in range(N0+1):
     assert sum(D[a]*D[j]*H[m-a-j] for a in range(min(N0,m-j)+1))==0
   n+=1
print("1048/1053 exact quotient-hook coefficient adjacency and coherent sum",n)
# 1052 rank under directed affine cycle constraints.
n=0
for m in range(3,50):
 for h in range(1,m):
  for L in range(1,m+1):
   parent=list(range(m))
   def root(i):
    while parent[i]!=i:i=parent[i]
    return i
   for i in range(L):parent[root(i)]=root((i+h)%m)
   assert 2*(m-len({root(i)for i in range(m)}))>=L
   n+=1
print("1052 foreign shift equality graph ranks",n)
