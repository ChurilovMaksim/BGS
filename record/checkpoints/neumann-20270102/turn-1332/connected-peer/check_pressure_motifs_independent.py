"""Finite actual torus + separate finite graph/tree/Poisson stress checks. Gibbs pressure input is mathematical, not fitted."""
from collections import Counter,defaultdict
from functools import lru_cache
import random,itertools,math,cmath,json
from fractions import Fraction as F
import numpy as np
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1);R=random.Random(99503);D=Counter();Ngs=set();records=[]
def ck(c,m):
 if not c:raise RuntimeError(m)
 D[m]+=1
def act(x):return (3*x[0]-4*x[1],-2*x[0]+3*x[1])
def allroots(m):
 a,b=(1,0),(0,1)
 for _ in range(m):a,b=act(a),act(b)
 c,d=a[0]-1,b[1]-1;det=abs(c*d-b[0]*a[1]);gg=[(d,-a[1]),(-b[0],c)];X={(0,0)};todo=list(X)
 while todo:
  x=todo.pop()
  for g in gg:
   w=tuple((u+v)%det for u,v in zip(x,g))
   if w not in X:X.add(w);todo.append(w)
 return sorted(X),det
def cycle(x,m,den):
 o=[]
 for _ in range(m):o.append(x);x=tuple(q%den for q in act(x))
 return o
def theta(T,pi,E):
 n=len(pi);tree=defaultdict(list)
 for a,b in E:tree[a].append(b);tree[b].append(a)
 def dfs(a,b):
  f=np.ones(n)
  for v in tree[a]:
   if v!=b:f*=T@(pi*dfs(v,a))
  return f
 return pi@dfs(0,None)
def prufer(t,k):
 rem=set(range(k));ee=[]
 for i in range(len(t)):
  v=min(x for x in rem if x not in t[i:]);ee.append((v,t[i]));rem.remove(v)
 return ee+[tuple(rem)]
for m in (2,3):
 X,n=allroots(m);O={x:cycle(x,m,n) for x in X};prim={x for x in X if len(set(O[x]))==m};clean={}
 for x in X:
  o=[tuple((v+n//2)%n-n//2 for v in p) for p in O[x]]
  starts=[all(act(o[(j+l)%m])==o[(j+l+1)%m] for l in range(k)) for j in range(m) for k in range(1,m+1)]
  clean[x]=max([0]+[1+i%m for i,v in enumerate(starts) if v])
 pi=np.array([(1+((min(O[x])[0]//3+min(O[x])[1])%21)/21) for x in X]);pi/=pi.sum();w=np.sqrt(pi);bb=w*np.exp(2j*np.pi*np.array([(min(O[x])[0]+3*min(O[x])[1])%n for x in X])/n)
 orbits=np.array([[z in O[x] for z in X] for x in X]);primitive=np.array([[x in prim and z in prim for z in X] for x in X])
 length=np.array([[max(clean[tuple((a-b)%n for a,b in zip(x,y))] for y in O[z]) for z in X] for x in X],dtype=int)
 for v in range(1,m+1):
  A=primitive&~orbits&(length>=v);Q=(A|orbits).astype(float);A=A.astype(float);enl=np.maximum(Q,Q.T);d=enl@pi
  ck(not np.any(np.diag(A)) and np.all(np.diag(Q)),'true primitive no self-loop, full mask includes orbit')
  for k in range(2,7):
   tuples=itertools.product(range(k),repeat=k-2) if k<6 else [tuple(R.randrange(k) for _ in range(k-2)) for it in range(89)]
   for word in tuples:
    E=prufer(word,k);p=theta(enl,pi,E);ck(p<=pi@(d**(k-1))+1e-12,'actual weighted tree-to-star inequality from explicit leaf elimination')
  for k in (2,3,4,5,7):
   masks=[(A,Q,Q.T,A.T)[i%4] for i in range(k)]
   root=np.eye(n,dtype=complex);prod=np.eye(n)
   for B in masks:root=root@(bb[:,None]*bb.conj()*B);prod=prod@(B*pi)
   ck(abs(np.trace(root)-np.trace(prod))<3e-13,'true complex cyclic kernel vs positive weighted oriented motifs')
   ss=np.linalg.svd((w[:,None]*w)*A,compute_uv=False)
   if k%2==0:
    tr=float(np.sum(ss**k));W=(w[:,None]*w)*A;ck(abs(tr-np.trace(np.linalg.matrix_power(W.T@W,k//2)))<3e-13,'ordinary directed singular moments')
  if v==m:ck(not A.any(),'distinct primitive full-circle sector actually zero');Ngs.add('extrapolate clique theorem to v=m')
  records.append([m,v,n,len(prim),round(float(pi@(A@pi)),8)])
# Exact rational finite synthetic masks make loop and directed/independent-edge mistakes visible.
def pm(A,pi,E):return sum(math.prod(pi[x] for x in xs) for xs in itertools.product(range(len(pi)),repeat=1+max(max(a,b) for a,b in E)) if all(A[xs[a]][xs[b]] for a,b in E))
for n in (3,4):
 for seed in range(19):
  X=range(n);raw=[1+R.randint(0,7) for _ in X];pi=tuple(F(w,sum(raw)) for w in raw);A=[[R.randrange(2) for _ in X] for _ in X]
  B=[[A[i][j] or A[j][i] for j in X] for i in X];d=[sum(pi[j] for j in X if B[i][j]) for i in X]
  for k in (3,4):
   for t in itertools.product(range(k),repeat=k-2):
    E=prufer(t,k);form=pm(A,pi,E);up=sum(p*dd**(k-1) for p,dd in zip(pi,d));ck(form<=up,'exact rational marked connected trees with both edge orientations')
    if form!=pm(A,pi,[(0,1)])**(k-1):Ngs.add('overlapping edges cannot be multiplied independently')
  # Explicit one-vertex stationary marginals of biased tree walk, finite rational arithmetic only.
  z=sum(pi[i]*d[i] for i in X)
  if z:
   frac=[pi[i]*d[i]/z for i in X]
   for j in X:
    pred=sum(frac[i]*pi[j]/d[i] for i in X if B[i][j] and d[i]);ck(pred==frac[j],'weighted reversible tree-walk common marginal')
# First-occurrence on every subset with genuine dependent overlaps vs fitted independent draws; direct exact counts by ternary vectors.
pp=[F(1,2),F(1,3),F(1,6)]
for k in (2,3,4,5):
 pr=sum(x**k for x in pp)
 for ell in range(k+1,2*k):
  pj=sum(x**ell for x in pp);ck(pj**k<pr**ell,'strict pressure ratio sign for nondegenerate finite Gibbs law')
 for q in range(k,min(8,k+4)):
  E=list(itertools.combinations(range(q),k));times=defaultdict(F)
  for color in itertools.product(range(3),repeat=q):
   idx=sum(len({color[j] for j in e})==1 for e in E);times[idx]+=math.prod(pp[i] for i in color)
  m=float(len(E)*pr);mu=sum(s*p for s,p in times.items());ck(mu==len(E)*pr,'exact unoriented subset count mean')
  d1=sum(pr**2 for e in E for f in E if set(e)&set(f));d2=sum(sum(t**len(set(e)|set(f)) for t in pp) for e in E for f in E if e!=f and set(e)&set(f))
  var=sum((s-mu)**2*p for s,p in times.items());ck(var==mu+d2-d1,'dependency-neighbourhood mixed pressure products')
  pois=math.exp(-m);M=max(times);lp=[];term=pois
  for i in range(M+1):lp.append(term);term*=m/(i+1)
  tv=(sum(abs(float(times.get(i,0))-p) for i,p in enumerate(lp))+max(0,1-sum(lp)))/2
  ck(tv<=float(d1+d2)*(1-math.exp(-m))/m+2e-13,'actual finite count total variation versus local dependency bound')
Ngs.add('self-edge B(x,x) is identically zero, use distinct slots');print(json.dumps(dict(total=sum(D.values()),sections=D,actual=records,negative=sorted(Ngs)),indent=2,sort_keys=True))
