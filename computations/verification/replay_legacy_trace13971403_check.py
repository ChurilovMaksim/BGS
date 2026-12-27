if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from itertools import permutations,product,combinations
from fractions import Fraction as F
from math import comb
import sympy as s
n=0
def ck(b):
 global n
 assert b
 n+=1
def matchings(L):
 if not L:yield ();return
 a,*rest=L
 for b in rest:
  for tail in matchings([x for x in rest if x!=b]):yield ((a,b),)+tail
def wraps(m,ch):
 p=list(range(m))
 for a,b in ch:p[a],p[b]=p[b],p[a]
 p=[(x+1)%m for x in p]
 return iscycle(p)
def iscycle(p):
 j=p[0];k=1
 while j!=0:j=p[j];k+=1
 return k==len(p)
for q in range(1,6):
 counts=[0]*(q+1); qmatch=0
 for ch in matchings(list(range(2*q))):
  qmatch+=1
  for r in range(q+1):
   for sub in combinations(ch,r):counts[r]+=wraps(2*q,sub)
 for r in range(q+1):ck(F(counts[r],qmatch)==(F(comb(q,r),r+1) if r%2==0 else 0))
 ck(F(sum(counts),qmatch)==F(2**q,q+1))
# exact average beta identity rational polynomial
t,x=s.symbols('t x')
for r in range(1,21):
 p=s.Poly((1+t)**(r-1)*(1-t)**r,t)
 total=sum(F(int(p.nth(j)),comb(2*r-1,j)) for j in range(2*r))/ (2*r)
 ck(total==(F(1,r+1) if r%2==0 else 0))
# queues, all admissible permutations up to m=7
for m in range(3,8):
 for tail in permutations(range(1,m)):
  cyc=(0,)+tail
  pi=[0]*m
  for a,b in zip(cyc,cyc[1:]+cyc[:1]):pi[a]=b
  d=[(pi[r]-r)%m for r in range(m)]
  if min(d)>=2:
   h=sum(d)//m;ck(sum(d)==m*h)
   pred=lambda j:j-d[pi.index(j%m)]
   Q=lambda r:{j for j in range(r,r+m-1) if pred(j)<r}
   for r in range(m):
    q=Q(r); new=r+d[r]
    ck(len(q)==h and r in q and r+1 in q and new not in q)
    ck(Q(r+1)==(q-{r})|{new})
    # each canonical comparator has both labels simultaneously pending
    for j in range(r+2,new):
     k=max(r,pred(j))
     ck(j in Q(k+1) and new in Q(k+1))
  # mixed shortest arcs
  ds=[v if v<=m/2 else v-m for v in d]
  if min(map(abs,ds))<2:continue
  incoming=[[] for _ in range(m)]; outgoing=[[] for _ in range(m)]
  for r in range(m):
   for dr in (1,ds[r]):
    a,b=sorted((r,r+dr));outgoing[a%m].append(b-a);incoming[b%m].append(b-a)
  gd=[max(row) for row in incoming]
  Nnew=Nold=Nzero=0
  for r in range(m):
   nr=sum(gd[(r+l)%m]==l for l in outgoing[r]);o=len(outgoing[r])-nr
   Nnew+=nr;Nold+=o;Nzero+=nr==0
   ck(nr+o<=3 and (nr>0 or o>0))
  ck(Nnew==Nold==m and 3*(Nold-Nzero)>=m)
  pend=lambda r:{v for v in range(r,r+m) if v-gd[v%m]<r}
  ck(sum(len(pend(r)) for r in range(m))==sum(gd)<=m+sum(map(abs,ds)))
  mem=[]
  for r in range(m):
   a,b=sorted((r+1,r+ds[r]));g=b-gd[b%m]
   if g<a:ck(b in pend(a))
   else:
    mem.append((a,g));ck(g<b)
  ck(sum(b-a for a,b in mem)<=m+sum(map(abs,ds)))
# exact monitor spectral bound scalar floor scaling and canonical integral
ck(16*(s.integrate(x*(1-4*(s.Rational(3,2)-x))**2,(x,s.Rational(5,4),s.Rational(3,2)))+s.integrate(x*(1-4*(x-s.Rational(3,2)))**2,(x,s.Rational(3,2),s.Rational(7,4))))==4)
print("exact guards:",n)
