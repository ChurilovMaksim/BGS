import itertools as I, math, collections, json, random
import numpy as np
from fractions import Fraction

def require(c):
    if not c:raise RuntimeError('failed')
rng=random.Random(101781); R=np.random.default_rng(42)
counts=collections.Counter()
def mat(n):return np.array([[rng.randrange(-2,3) for _ in range(n)] for _ in range(n)],dtype=object)
# Noncommutative operator-valued histogram symmetry, exact integer date sums.
for _ in range(10):
 U=mat(2); M=[mat(2) for _ in range(3)]
 for j in range(1,4):
  labels=list(I.product(range(3),repeat=j)); dates=list(I.permutations(range(3),j))
  def word(l,d):
   x=np.eye(2,dtype=object);D=dict(zip(d,l))
   for t in range(3):x=(M[D[t]]@U if t in D else U)@x
   return x
  typ=lambda l:tuple(l.count(i) for i in range(3))
  A={l:sum((word(l,d) for d in dates),np.zeros((2,2),dtype=object)) for l in labels}
  B=collections.defaultdict(lambda:np.zeros((2,2),dtype=object)); groups=collections.defaultdict(list)
  for l in labels:B[typ(l)]+=A[l];groups[typ(l)].append(l)
  for l in labels:require(np.array_equal(A[l],A[groups[typ(l)][0]]));counts['histogram_symmetry']+=1
  f=lambda l,m:int(l[-1]==m[-1] and l[-1]!=0 and all(x==0 or x!=y for x,y in zip(l[:-1],m[:-1])))
  direct=np.zeros((4,4),dtype=object); comp=np.zeros((4,4),dtype=object)
  for l in labels:
   for m in labels:direct+=f(l,m)*np.kron(A[l],A[m])
  for a,la in groups.items():
   for b,lb in groups.items():
    c=Fraction(sum(f(l,m) for l in la for m in lb),len(la)*len(lb))
    comp+=c*np.kron(B[a],B[b])
  require(np.array_equal(direct,comp));counts['operator_histogram']+=1
# Exact rational/integer occupation identity at formal z,
# any U; no unitarity or numerical division needed.
for n in [2,3,4]:
 for rank in range(1,n):
  for _ in range(10):
   U=mat(n);P=np.diag([1]*rank+[0]*(n-rank)).astype(object);Q=np.eye(n,dtype=object)-P
   maxm=9; step0=Q@U;step1=P@U
   coeff=[np.eye(n,dtype=object)]; traces={}
   for m in range(1,maxm+1):
    nxt=[np.zeros((n,n),dtype=object) for _ in range(m+1)]
    for k,x in enumerate(coeff):nxt[k]+=step0@x;nxt[k+1]+=step1@x
    coeff=nxt
    for k,x in enumerate(coeff):traces[m,k]=np.trace(x)
   Rz=[np.zeros((rank,rank),dtype=object)]
   cur=P.copy()
   for j in range(1,maxm+1):
    Rz.append((P@U@cur)[:rank,:rank]);cur=Q@U@cur
   pw=[np.eye(rank,dtype=object)]+[np.zeros((rank,rank),dtype=object) for _ in range(maxm)]
   for k in range(1,maxm+1):
    new=[np.zeros((rank,rank),dtype=object) for _ in range(maxm+1)]
    for m in range(k,maxm+1):
     for j in range(1,m+1):new[m]+=Rz[j]@pw[m-j]
    pw=new
    for m in range(k,maxm+1):require(m*np.trace(pw[m])==k*traces[m,k]);counts['occupation_coeff']+=1
# Quantum Kac tails and Woodbury soft resolvent exact numerical comparisons.
for _ in range(30):
 n=6;r=3;G=R.normal(size=(n,n))+1j*R.normal(size=(n,n));U=np.linalg.qr(G)[0]
 A=U[r:,r:];B=U[r:,:r];C=U[:r,r:];D=U[:r,:r]
 cur=B; total=np.linalg.norm(D)**2/r;mean=total
 for j in range(2,5000):
  Rj=C@cur;p=np.linalg.norm(Rj)**2/r;total+=p;mean+=j*p;cur=A@cur
  if np.linalg.norm(cur)<1e-12:break
 require(abs(total-1)<1e-8 and abs(mean-n/r)<1e-7);counts['quantum_kac']+=1
 c=R.random(n);W=np.diag(c);z=np.exp(1j*R.uniform(0,6.28));S=np.diag(np.sqrt(c));Res=z*np.linalg.inv(np.eye(n)-z*U);tau=.2+.1j
 L=np.eye(n)-(tau/r)*Res@W@U;K=np.eye(n)+2*S@U@Res@S
 right=np.eye(n)+(tau/r)*Res@S@np.linalg.inv(np.eye(n)-tau*(K-np.eye(n))/(2*r))@S@U
 require(np.linalg.norm(L@right-np.eye(n))<1e-9);counts['soft_woodbury']+=1
 # scalar spectrum thresholds
 for x in R.random(20):
  for t in [.1,.01,.001]:
   require((int(x>=t)-x)**2<=x*(1-x)/t+1e-15 and abs(int(x>=t)-x)<=2*x*(1-x)/t+1e-15);counts['projector_threshold']+=1
print(json.dumps(counts,sort_keys=True))
