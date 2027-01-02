import itertools,math,json
from collections import Counter
from fractions import Fraction as F
C=Counter()
def ck(b,k):
 if not b: raise AssertionError(k)
 C[k]+=1
# Exact physical hyperbolic maps at two small clocks. Rational pairs use a common denominator.
L=(3,-4,-2,3)
def mul(A,B):return (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
for m in (3,4):
 A=(1,0,0,1)
 for _ in range(m):A=mul(L,A)
 a,b,c,d=A;a-=1;d-=1;den=abs(a*d-b*c);g=[(d%den,(-c)%den),((-b)%den,a%den)];G={(0,0)};todo=[(0,0)]
 while todo:
  x=todo.pop()
  for p in g:
   v=( (x[0]+p[0])%den,(x[1]+p[1])%den)
   if v not in G:G.add(v);todo.append(v)
 ck(len(G)==den,'actual root cardinality')
 def act(v):return (3*v[0]-4*v[1],-2*v[0]+3*v[1])
 def cyc(v):
  out=[]
  for _ in range(m):out.append(v);v=tuple(i%den for i in act(v))
  return tuple(out)
 def center(n):return (n+den//2)%den-den//2
 def runs(x):
  V=[tuple(center(k) for k in v) for v in cyc(x)];bits=[act(V[i])==V[(i+1)%m] for i in range(m)]
  if all(bits):return ('circle',)
  out=[]
  for i in range(m):
   if bits[i] and not bits[i-1]:
    n=0
    while bits[(i+n)%m]:n+=1
    out.append((i,n))
  return tuple(out)
 cache={x:runs(x) for x in G};ck([x for x in G if cache[x]==('circle',)]==[(0,0)],'only zero full circle')
 W=sorted(G)[::max(1,len(G)//7)]; Ls={}
 for x in G:
  lst=[]
  for w in W:
   for i,z in enumerate(cyc(w)):
    for flag in cache[( (x[0]-z[0])%den, (x[1]-z[1])%den)]:
     lst.append((w,i,flag))
  Ls[x]=lst
  ck(any(f=='circle' for _,_,f in lst)==any(x in cyc(w) for w in W),'entire-catalogue equality branch')
 for x in sorted(G)[::11]:
  for y in sorted(G)[::13]:
   prim=len(set(cyc(x)))==m and len(set(cyc(y)))==m
   n=sum(y==z for z in cyc(x)); ck(not prim or n==int(y in cyc(x)),'primitive disjoint graph')
# Full joint-library Newton inversion and all finite orders/truncation on a signed stress fixture.
items=range(6); subs=[frozenset(e) for j in range(7) for e in itertools.combinations(items,j)]
for X in range(3):
 for Z in range(3):
  def fun(S):return 0 if (X,Z)==(0,0) else (17*sum((x+1)**2 for x in S)+3*X+Z+7*X*len(S)**2)%19-9
  cf={S:sum((-1)**(len(S)-len(E))*fun(E) for E in subs if E<=S) for S in subs}
  for S in subs:
   for J in range(7):
    v=sum(cf[E] for E in subs if E<=S and len(E)<=J);ck(len(S)>J or v==fun(S),'arbitrary coupled truncated inversion');ck((X,Z)!=(0,0) or v==0,'zero at empty library survives truncation');
weights={(1,1):1,(1,0):-1,(0,1):-1};a=sum(q for (x,y),q in weights.items() if x);b=sum(q for (x,y),q in weights.items() if y);ck(a==b==0 and sum(weights.values())!=0,'reject naive signed union bound');print(json.dumps({'total':sum(C.values()),'sections':C,'scope':'independent small exact group & generic signed-mask controls'},indent=2,sort_keys=True))
