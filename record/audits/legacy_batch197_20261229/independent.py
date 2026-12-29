from fractions import Fraction as F
from itertools import product, permutations, combinations
from collections import Counter
from math import factorial,gcd,prod
counts=Counter()
def ck(v,k):
 if not v:raise ArithmeticError(k)
 counts[k]+=1
# Finite exact circulant column stabilizers and commuting seam permutation count.
for k in range(2,8):
 T=lambda i:(i+1)%k
 filters=[tuple(int(i%d==0) for i in range(k)) for d in range(1,k+1) if k%d==0]+[tuple((i*i+3*i)%5 for i in range(k))]
 for A in filters:
  cols=[tuple(A[(j-i)%k] for j in range(k)) for i in range(k)]
  J={i for i in range(k) if cols[i]==cols[0]}
  ck(all(cols[i]==cols[j] for i,j in product(range(k),repeat=2) if (i-j)%k in J),'2073_stabilizer')
  ck(all(cols[i]!=cols[j] for i,j in product(range(k),repeat=2) if (i-j)%k not in J),'2073_classes')
  count=sum(all(p[T(i)]==T(p[i]) and cols[p[i]]==cols[i] for i in range(k)) for p in permutations(range(k)))
  ck(count==len(J),'2073_seam_centralizer')
  doubled=[(c,tuple(int(i==j) for j in range(k))) for i,c in enumerate(cols)]+[(tuple(0 for _ in range(k)),tuple(int(i==j) for j in range(k))) for i in range(k)]
  ck(len(set(doubled))==2*k and all(any(a) for a in [tuple(c)+e for c,e in doubled]),'2073_two_seam_columns')
for k in range(2,60):
 div=[s for s in range(1,k+1) if k%s==0]
 hist=Counter(tuple(s for s in div if i%(k//s)==0) for i in range(k))
 for q in div:
  ck(hist[tuple(s for s in div if s%q==0)]==sum(gcd(j,q)==1 for j in range(q)),'2073_totient')
# Gram exponent sign combinatorics, noninternal pairings transposition always gcd1.
def cycles(p):
 seen=set();ret=[]
 for i in range(len(p)):
  if i in seen:continue
  c=[];j=i
  while j not in seen:seen.add(j);c.append(j);j=p[j]
  ret.append(c)
 return ret
def internal(p,r):return all((i<r)==(p[i]<r) for i in range(len(p)))
for r in (1,2,3):
 n=2*r;ps=list(permutations(range(n)))
 for p in ps:
  if internal(p,r):continue
  for i,j in combinations(range(n),2):
   q=list(p);q[i],q[j]=q[j],q[i]
   if internal(q,r):continue
   inv={a:k for k,a in enumerate(q)}
   cs=cycles(tuple(inv[a] for a in p))
   ex=[sum(i<r for i in c)-sum(p[i]<r for i in c) for c in cs]
   ck(sum(ex)==0 and gcd(*map(abs,ex))==1,'2074_distance_one')
# Arbitrary cycle gcd + torsion cardinality abelian character orthogonality exact.
for N in (3,5,9,15,21,35,41):
 for a,b,c in product(range(-3,4),repeat=3):
  e=(a,b,c,-a-b-c);d=gcd(*map(abs,e))
  v=[x for x in range(N) if all((x*z)%N==0 for z in e)]
  ck(len(v)==gcd(N,d),'2074_torsion')
 for r in range(1,5):
  ck(F(N*N-1,N*N)==1-F(1,N*N),'2074_missing_zero')
# Rational Gaussian arithmetic, exact circular chord magnitudes via rational half-angle points.
Z=(F(0),F(0));ONE=(F(1),F(0))
def ca(a,b):return (a[0]+b[0],a[1]+b[1])
def cs(a,b):return (a[0]-b[0],a[1]-b[1])
def cm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cj(a):return (a[0],-a[1])
def cscale(a,k):return (a[0]*k,a[1]*k)
def cd(a,b):return cscale(cm(a,cj(b)),1/(b[0]*b[0]+b[1]*b[1]))
def cp(a,k):
 if k<0:return cp(cj(a),-k)
 out=ONE
 for _ in range(k):out=cm(out,a)
 return out
def half(t):return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def sin_diff(a,b):return cm(a,cj(b))[1]
def cot(a,b):
 c=cm(a,cj(b));return c[0]/c[1]
def chord(a,b):return 2*abs(sin_diff(a,b))
def invtrace(A):
 n=len(A);M=[list(row)+[ONE if i==j else Z for j in range(n)] for i,row in enumerate(A)]
 for i in range(n):
  j=next(j for j in range(i,n) if M[j][i]!=Z)
  M[i],M[j]=M[j],M[i]
  p=M[i][i];M[i]=[cd(x,p) for x in M[i]]
  for j in range(n):
   if j==i:continue
   p=M[j][i];M[j]=[cs(x,cm(p,y)) for x,y in zip(M[j],M[i])]
 out=Z
 for i in range(n):out=ca(out,M[i][n+i])
 if out[1]!=0:raise ArithmeticError('trace imaginary')
 return out[0]
def det(A):
 M=[list(row) for row in A];n=len(M);out=F(1)
 for i in range(n):
  j=next((j for j in range(i,n) if M[j][i]),None)
  if j is None:return F(0)
  if i!=j:out=-out;M[i],M[j]=M[j],M[i]
  p=M[i][i];out*=p
  for j in range(i+1,n):
   q=M[j][i]/p
   for l in range(i+1,n):M[j][l]-=q*M[i][l]
 return out
# Fixed deterministic varied ordered spectra; no float operations.
for m in (1,2,3,4):
 N=2*m
 for seed in range(1,10):
  ts=[F(0)]+[F(j*(seed+2),N+seed+j) for j in range(1,N)]
  hs=list(map(half,ts));zs=[cm(h,h) for h in hs]
  eps=[-1 if j%2==0 else 1 for j in range(N)]
  w=[1/prod(chord(hs[i],hs[j]) for j in range(N) if i!=j) for i in range(N)];A=[v/sum(w) for v in w]
  for k in range(-m+1,m):
   u=Z
   for j in range(N):u=ca(u,cscale(cp(zs[j],k),eps[j]*A[j]))
   ck(u==Z,'2075_moments')
  T=[]
  for i in range(m):
   row=[]
   for j in range(m):
    u=Z
    for l in range(1,N,2):u=ca(u,cscale(cp(zs[l],i-j),2*A[l]))
    row.append(u)
   T.append(row)
  tr=invtrace(T)
  ck(tr>=m,'2075_trace_lower')
  # Jacobian of parity log ratios; reciprocal log derivative rows anchored t1.
  G=[]
  for i in range(N):
   row=[]
   for j in range(1,N):
    row.append(-sum(cot(hs[i],hs[l])/2 for l in range(N) if l!=i) if i==j else cot(hs[i],hs[j])/2)
   G.append(row)
  J=[tuple(a-b for a,b in zip(G[i],G[i%2])) for i in range(2,N)]+[tuple(eps[1:])]
  ck(abs(det(J))==factorial(m-1)**2*tr,'2075_jacobian')
  # Rank-one Clark weight formula exact from interlaced support and phase product.
  hp=ONE
  for i in range(m):hp=cm(hp,cm(hs[2*i+1],cj(hs[2*i])))
  c=hp[0]/hp[1];s2=hp[1]**2
  p=[prod(chord(hs[i],hs[j]) for j in range(1,N,2))/(2*hp[1]*prod(chord(hs[i],hs[j]) for j in range(0,N,2) if i!=j)) for i in range(0,N,2)]
  q=[prod(chord(hs[i],hs[j]) for j in range(0,N,2))/(2*hp[1]*prod(chord(hs[i],hs[j]) for j in range(1,N,2) if i!=j)) for i in range(1,N,2)]
  ck(sum(p)==sum(q)==1 and min(p+q)>0,'2076_weights')
  C=[[cot(hs[2*k+1],hs[2*i]) for k in range(m)] for i in range(m)]
  for i in range(m):ck(sum(q[k]*C[i][k] for k in range(m))==c,'2076_reverse')
  for k in range(m):ck(sum(p[i]*C[i][k] for i in range(m))==c,'2076_forward')
  for i,j in product(range(m),repeat=2):
   ck(sum(q[k]*(C[i][k]-c)*(C[j][k]-c) for k in range(m))==(F(int(i==j))/p[i]-1)/s2,'2076_centered_gram')
   ck(sum(p[k]*(C[k][i]-c)*(C[k][j]-c) for k in range(m))==(F(int(i==j))/q[i]-1)/s2,'2076_centered_gram')
print(dict(sorted(counts.items())),sum(counts.values()))
