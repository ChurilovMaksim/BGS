from itertools import product,combinations
from math import ceil
from functools import lru_cache
def require(x):
 if not x: raise ArithmeticError
def record(m,r,S):
 g=[(S[(i+1)%len(S)]-s)%m if len(S)>1 else m for i,s in enumerate(S)]
 I=[i for i in range(len(S)) if g[i-1]>r]
 if not I: return None
 R=[]
 for i in I:
  c=[S[i]]
  while g[i]<=r:
   c.append(c[-1]+g[i]);i=(i+1)%len(S)
  R.append(tuple(c))
 return R
def count(L,r):
 end=-1;a=0
 for s in L:
  if s>end: a+=1;end=s+r
 return a
nall=nfull=nseam=nsolo=ncomb=0
for m in range(5,15):
 for r in range(2,min(m,7)):
  solo={};comb=set()
  for mask in range(1,1<<m):
   S=tuple(j for j in range(m) if mask>>j&1);nall+=1
   Cs=record(m,r,S)
   if Cs is None:
    nfull+=1
    if m>=4*r:
     J=[v for v in S if v<m-r]
     require(J[0]<r and J[-1]>=m-2*r and 4*r*count(J,r)>=m)
    continue
   seen=set()
   for C in Cs:
    d=C[-1]+r-C[0]
    require(d<m and count(C,r)>=ceil(d/(2*r)))
    locs={(C[0]+j)%m for j in range(d+1)}
    require(not (locs&seen));seen.update(locs)
    if d==m-1:nseam+=1
   if len(Cs)==1:
    form=tuple(s-Cs[0][0] for s in Cs[0])
    solo[form]=solo.get(form,0)+1;nsolo+=1
   else:
    code=tuple((c[0],tuple(s-c[0] for s in c)) for c in Cs)
    require(code not in comb)
    comb.add(code);ncomb+=1
  require(all(n==m for n in solo.values()))
print('layouts',nall,'cover',nfull,'proper m-1',nseam,'solo',nsolo,'multiple',ncomb)
def mm(X,Y):
 return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*Y)) for row in X)
def hh(v):
 return tuple(tuple((i==j)*sum(t*t for t in v)-2*x*y for j,y in enumerate(v)) for i,x in enumerate(v))
def tr(X):return sum(r[i] for i,r in enumerate(X))
def rank(x):return len(x)-len(set(x))
def path(x,A):
 b=1
 for i in range(1,len(x)):b*=A[x[i]][x[i-1]]
 return b
num=0
for n,m,r in [(2,8,3),(3,7,3),(3,7,4)]:
 A=mm(hh((1,2,-1)[:n]),hh((3,1,1)[:n]))
 I=tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
 @lru_cache(None)
 def pw(l):return mm(A,pw(l-1)) if l else I
 for k in range(3,r+1):
  @lru_cache(None)
  def local(form):
   d=form[-1]+r;B=[[0]*n for _ in range(n)]
   for x in product(range(n),repeat=d+1):
    if all(rank(x[t:t+r+1])>=k for t in form):B[x[-1]][x[0]]+=path(x,A)
   return B
  X=[]
  for x in product(range(n),repeat=m):
   X.append((sum((rank((x+x)[i:i+r+1])>=k)<<i for i in range(m)),path(x+x[:1],A)))
  union=0
  for mask in range(1,1<<m):
   S=tuple(j for j in range(m) if mask>>j&1)
   Cs=record(m,r,S)
   d=sum(w for b,w in X if b&mask==mask)
   if Cs is not None:
    B=I
    for j,c in enumerate(Cs):
     g=Cs[(j+1)%len(Cs)][0]+m*(j==len(Cs)-1)-c[-1]-r
     B=mm(pw(g),mm(local(tuple(i-c[0] for i in c)),B))
    require(d==tr(B));num+=1
   union+=(-1)**(1+len(S))*d
  require(union==sum(w for b,w in X if b))
print('exact direct proper traces',num)
