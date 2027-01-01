import itertools, math,json
from fractions import Fraction as F
import mpmath as mp
from collections import defaultdict

def comps(n,h):
 if h==1:
    if n>=1:yield (n,)
 elif n>=h:
    for a in range(1,n-h+2):
        for b in comps(n-a,h-1):yield (a,)+b

def cvector(k,b):
 h=len(b); diff=[0]*(k+1)
 for ns in comps(k,h):
    weight=math.prod(n**p for n,p in zip(ns,b))
    for mask in range((1<<h)-1):
      ss=sum(ns[i] for i in range(h) if mask>>i&1)
      diff[ss]+=(-1)**mask.bit_count()*weight
 out=[];v=0
 for d in diff[:-1]:v+=d;out.append(v)
 return out
# Exact composition factorial moments (9).
dur=[]
for k in (3,4,5):
 for n in list(comps(k,2))+list(comps(k,3)):
  for a in [(1,)*len(n),tuple([2]+[1]*(len(n)-1))]:
   for s in (0,2,4):
    L=2; group=np=[];q=0
    for ni in n:group.append(list(range(q,q+ni)));q+=ni
    rr=[tuple(v-1 for v in x) for x in comps(s+k,k)]
    exact=F(sum(math.prod(math.comb(L*ni+sum(r[i] for i in g),ai) for ni,g,ai in zip(n,group,a)) for r in rr),len(rr))
    formula=F(0)
    for b in itertools.product(*[range(ai+1) for ai in a]):
      B=sum(b);fall=math.prod(range(s-B+1,s+1)) if B<=s else 0
      if B==0:fall=1
      rise=math.prod(range(k,k+B))
      val=F(fall,rise)
      for ni,ai,bi in zip(n,a,b):val*=F(math.comb(L*ni,ai-bi)*math.prod(range(ni,ni+bi)),math.factorial(bi))
      formula+=val
    assert exact==formula
    dur.append([k,list(n),list(a),s,str(exact)])
# Exact all-order coefficient identity.
for j in range(1,14):
 total=sum(F((-1)**(h-1),math.factorial(h))*sum(F(1,math.prod(a)) for a in comps(j,h)) for h in range(1,j+1))
 assert total==(1 if j==1 else 0)
# Numeric signed polynomial endpoint rule in actual flat connector analytic determinant model.
mp.mp.dps=150
endpoint=[];K=175
bsets=[(0,0),(1,0),(1,1),(0,0,0),(1,0,0)]
cv={b:[None]+[cvector(k,b) for k in range(1,K+1)] for b in bsets}
for D in (100,450,1100):
 h=[mp.mpf(1)];e=[mp.mpf(1)]
 Z=[0,0]+[D*(3*(i%3==0)-1) for i in range(2,K+1)]
 for n in range(1,K+1):
  h.append(sum(Z[l]*h[n-l] for l in range(1,n+1))/n)
  e.append(sum((-1)**(l-1)*Z[l]*e[n-l] for l in range(1,n+1))/n)
 z=mp.mpf('.2');G=mp.mpf(0); weighted={b:mp.mpf(0) for b in bsets}
 for k in range(1,K+1):
  # hook s(k-r,1^r) recurrence using next hook and h/e,
  # s_r+s_{r-1}=h[k-r]*e[r] (Pieri).
  prev=mp.mpf(0);weights=[]
  for r in range(k):
   val=h[k-r]*e[r]-prev;prev=val
   weights.append(val/(k*math.comb(k-1,r)))
  G+=z**k*sum(weights)
  for b in bsets:
   q=sum(b)+len(b)-1
   weighted[b]+=z**k*sum(c*w for c,w in zip(cv[b][k],weights))/k**q
 actualG=mp.quad(lambda u:mp.exp(D*(z+mp.log(1-z*u+z*z*u*u)-mp.log(1+z*(1-u)+z*z*(1-u)**2)))-1,[0,1])
 assert abs(G/actualG-1)<mp.mpf('1e-8'),(D,G,actualG)
 for b in bsets:
  target=F((-1)**(len(b)-1)*math.prod(math.factorial(x) for x in b),math.factorial(sum(b)+len(b)-1))
  val=float(weighted[b]/G);rel=abs(val-float(target))/abs(float(target))
  if D==1100:assert rel<.28,(D,b,val,target,rel)
  endpoint.append(dict(D=D,b=b,ratio=val,target=float(target),relative_error=rel))
with open('verify_all_order_one_sided_Haar_split.json','w') as f:json.dump({'status':'PASS','duration_cases':dur,'fixed_order_identity_checks':13,'signed_endpoint_controls':endpoint},f,indent=2)
