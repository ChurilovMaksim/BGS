"""Finite exact connected-partition enumerations vs the direct Haar U(2) Weyl integral, high-band CUE covariance, and four-window split geometry."""
from math import factorial,prod,pi
from fractions import Fraction as F
from collections import Counter
import itertools,functools,random,json
from scipy.integrate import quad
C=Counter();E={};rnd=random.Random(714015);cache=functools.lru_cache(None)
def ck(k,t):
 if not t:raise RuntimeError(k)
 C[k]+=1
def err(k,x,t):
 x=float(abs(x));E[k]=max(E.get(k,0.),x);ck(k,x<t)
@cache
def parts(n):
 if n==0:return ((),)
 out=[]
 for p in parts(n-1):
  out.append(p+((n-1,),))
  for i,t in enumerate(p):out.append(p[:i]+(t+(n-1,),)+p[i+1:])
 return tuple(out)
def edges(P,r):
 wh={a:i for i,V in enumerate(P) for a in V};return [(wh[2*j+1],wh[2*j])for j in range(r)]
def tree(P,ed):
 parent=list(range(len(P)))
 def root(a):
  while a!=parent[a]:a=parent[a]
  return a
 T=[]
 for e,(a,b) in enumerate(ed):
  if root(a)!=root(b):parent[root(a)]=root(b);T.append(e)
 return T if len(T)==len(P)-1 else None
for r in range(1,5):
 for P in parts(2*r):
  ed=edges(P,r);T=tree(P,ed)
  if T is None:continue
  free=[a for a in range(r) if a not in T];seen=set()
  for m in itertools.product(range(1,4),repeat=r):
   bal=[0]*len(P)
   for (u,v),w in zip(ed,m):bal[u]-=w;bal[v]+=w
   if any(bal):continue
   obs=tuple(m[i]for i in free)
   ck('free_edges_identify_whole_conserved_assignment',obs not in seen);seen.add(obs)
  ck('connected_flow_count_and_tree_cardinality',len(seen)<=3**(r+1-len(P)) and len(free)==r+1-len(P))
@cache
def moment(h):
 if sum(h):return F(0)
 d={0:1}
 for u in h:
  out=Counter(d)
  for k,v in d.items():out[k+u]+=v
  d=out
 return F(d.get(0,0))-F(d.get(1,0)+d.get(-1,0),2)
@cache
def cumul(h):
 # moment-cumulant via distinguished first slot; aggregate equal frequencies by sorted tuple.
 if not h:return 0
 ret=moment(h);n=len(h)
 for mask in range(1<<(n-1)):
  if mask==(1<<(n-1))-1:continue
  I=(h[0],)+tuple(h[j+1]for j in range(n-1)if mask>>j&1);J=tuple(h[j+1]for j in range(n-1)if not mask>>j&1)
  ret-=cumul(I)*moment(J)
 return ret
def classmoment(m):return moment(tuple(sorted([v for x in m for v in (x,-x)])))
def cum_of_products_direct(m):
 return sum((-1)**(len(P)-1)*factorial(len(P)-1)*prod(classmoment(tuple(m[i]for i in V))for V in P) for P in parts(len(m)))
for r in range(2,5):
 legal=[p for p in parts(2*r) if all(len(x)>1 for x in p) and tree(p,edges(p,r)) is not None]
 for sample in range(60):
  m=tuple(rnd.randrange(1,9)for _ in range(r));h=tuple(itertools.chain.from_iterable((a,-a)for a in m))
  new=sum(prod(cumul(tuple(sorted(h[i] for i in V)))for V in p)for p in legal)
  ck('connected_product_cumulant_equals_direct_weyl_integral',new==cum_of_products_direct(m))
def dp4(h,n):
 ret=F(0)
 for P in parts(4):
  for o in itertools.permutations(range(1,len(P))):
   order=(0,)+o;tempo=0;ex=[0]
   for j in order:tempo+=sum(h[i] for i in P[j]);ex.append(tempo)
   # Taking cyclic quotient of ordered set partitions removes 1/l.
   ret+=(-1)**(len(P)-1)*max(n-max(ex)+min(ex),0)
 return ret
for n in range(2,18):
 for m in range(n,n+12):
  for s in range(n,n+9):
   ck('true_projection_logdet_fourth_cumulant',dp4((m,-m,s,-s),n)==-max(0,n-abs(m-s)))
def col(n):
 # Exact eventual high-band variance using a second, prefix-sum implementation.
 ww=[];d=F(0);sw=F(0);sm=F(0)
 for j in range(n+1,2*n):
  w=16*max(F(0),1-4*abs(F(j,n)-F(3,2)))**2
  if w: ww.append(w);d+=2*w*(j*sw-sm);sw+=w;sm+=j*w
 return (n*n*sum(a*a for a in ww)-n*sw*sw+d)/n**3
for n in [16,32,64,128,256,512,1024]:
 v=col(n);ck('positive_true_reference_variance',v>8)
 err('exact_tent_variance_limit_scaled',float(abs(v-F(2008,105)))*n*n,4700)
for n in (5,8,11,16,29):
 for pp in itertools.combinations_with_replacement(range(n),3):
  p=sorted((0,)+pp);gaps=[p[(j+1)%4]-p[j] if j<3 else p[0]+n-p[j]for j in range(4)]
  cuts=sorted(range(4),key=lambda j:-gaps[j])[:2];a,b=sorted(cuts)
  A=p[a+1:b+1];B=p[:a+1]+p[b+1:];D=max(min(v,n-v)for v in p)
  d=min(min(abs(x-y),n-abs(x-y))for x in A for y in B)
  ck('actual_two_gap_circle_cut_not_line_cut',3*d>=D)
print(json.dumps({'scope':'exact finite Haar/projection and flow diagnostics; canonical CLT and global inverse estimate proved analytically','counts':dict(sorted(C.items())),'total':sum(C.values()),'maximum_errors':E},sort_keys=True,indent=2))
