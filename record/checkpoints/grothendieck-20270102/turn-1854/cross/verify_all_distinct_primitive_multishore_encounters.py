from fractions import Fraction as F
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product, permutations
from math import factorial
import json
counts={'matching_probability':0,'partition_indicator':0,'signed_primitive_partition':0,'cyclic_witness':0,'positive_low_block':0,'good_hist_lower_bound':0}
def req(c,s):
 if not c:raise RuntimeError(s)
def hist(a,M=2):return tuple(a.count(i) for i in range(M+1))
def parts(q):
 if q==0:yield ()
 else:
  for p in parts(q-1):
   yield p+((q-1,),)
   for i in range(len(p)):
    yield p[:i]+(p[i]+(q-1,),)+p[i+1:]
def mu(p):
 s=1
 for b in p:s*=(-1)**(len(b)-1)*factorial(len(b)-1)
 return s
@lru_cache(None)
def Q(hs,k):
 if k==0:return F(1)
 ans=F(0);M=len(hs[0])
 for colors in product(range(M),repeat=len(hs)):
  if colors[0]!=0 and len(set(colors))==1:continue
  p=F(1);out=[]
  for h,j in zip(hs,colors):
   p*=F(h[j],sum(h))
   if p==0:break
   v=list(h);v[j]-=1;out.append(tuple(v))
  if p:ans+=p*Q(tuple(out),k-1)
 return ans
def direct(arr,k):
 n=0;ok=0
 for dates in product(*(permutations(range(len(a)),k) for a in arr)):
  n+=1
  if all(not(vals[0]!=0 and len(set(vals))==1) for vals in zip(*[[a[t] for t in ds] for a,ds in zip(arr,dates)])):ok+=1
 return F(ok,n)
for q in (2,3,4):
 arrays=[(0,1,1),(1,2,2),(2,1,0),(1,1,2)]
 for idxs in product(range(4),repeat=q):
  aa=tuple(arrays[i] for i in idxs);hs=tuple(hist(a) for a in aa)
  for k in (1,2):
   req(direct(aa,k)==Q(hs,k),('matching',q,idxs,k));counts['matching_probability']+=1
 # Exact equality-partition indicator.
 ps=tuple(parts(q))
 for tup in product(range(q),repeat=q):
  z=sum(mu(p) for p in ps if all(len({tup[i] for i in b})==1 for b in p))
  req(z==int(len(set(tup))==q),('Möbius',q,tup,z));counts['partition_indicator']+=1
# Exact categorical probability distributions for small soft orbits.
orbits={
 0:((F(1,2),F(1,2),0),(0,F(1,3),F(2,3))),
 1:((F(2,3),0,F(1,3)),(F(1,4),F(1,4),F(1,2))),
 2:((0,F(1,2),F(1,2)),(F(1,2),0,F(1,2))),
 3:((F(1,3),F(2,3),0),(0,0,F(1))),
}
amp=[F(1,2),F(-2,3),F(3,5),F(-4,7)]
def hd(o):
 ans=defaultdict(F)
 for labels in product(range(3),repeat=2):
  p=orbits[o][0][labels[0]]*orbits[o][1][labels[1]]
  if p:ans[hist(labels)]+=p
 return ans
H={o:hd(o) for o in orbits}
def Qsoft(ids,k):
 ans=F(0)
 for seq in product(*(H[o].items() for o in ids)):
  p=F(1);hs=[]
  for h,v in seq:p*=v;hs.append(h)
  ans+=p*Q(tuple(hs),k)
 return ans
for q in (2,3,4):
 ps=tuple(parts(q))
 for k in (1,2):
  directsum=F(0);partitionvals={p:F(0) for p in ps}
  for ids in product(range(4),repeat=q):
   term=Qsoft(ids,k)
   for o in ids:term*=2*amp[o] # independent rooted multiplicity, same histogram under cyclic shift.
   if len(set(ids))==q:directsum+=term
   for p in ps:
    if all(len({ids[i] for i in b})==1 for b in p):partitionvals[p]+=term
  req(directsum==sum(mu(p)*v for p,v in partitionvals.items()),('partition sum',q,k))
  # Independent block factor calculation on each histogram tuple, q <=3 to keep exact check compact.
  if q<=3:
   histset=sorted(set(h for dist in H.values() for h in dist))
   actual=F(0)
   for hs in product(histset,repeat=q):
    for p in ps:
     z=F(mu(p))
     for b in p:
      v=F(0)
      for o in orbits:
       x=(2*amp[o])**len(b)
       for i in b:x*=H[o].get(hs[i],F(0))
       v+=x
      z*=v
     actual+=z*Q(hs,k)
   req(actual==directsum,('block hist signed',q,k))
  counts['signed_primitive_partition']+=1
# Literal reroot witness formula: deterministic labels, q=3 mixed periods.
cycles={0:(0,1,2),1:(1,1,2),2:(1,2,1,2),3:(2,1,0,1)}
def chi(vals):return int(vals[0]!=0 and len(set(vals))==1)
for ids in ((0,1,2),(1,0,3),(0,1,3)):
 a=[cycles[o] for o in ids];m=[len(t) for t in a];roots=list(product(*(range(n) for n in m)))
 for k in (1,2,3):
  dd=[tuple(permutations(range(n),k)) for n in m]
  denom=1
  for x in dd:denom*=len(x)
  lhs=0
  for rt in roots:
   for ds in product(*dd):
    ok=1
    for z in range(k):
     val=chi([a[i][(rt[i]+ds[i][z])%m[i]] for i in range(3)])
     ok*=1-val
    lhs+=1-ok
  rhs=F(0)
  for z in range(k):
   lists=[tuple(permutations(range(1,n),z)) for n in m];dn=1
   for x in lists:dn*=len(x)
   acc=0
   for rt in roots:
    w=chi([a[i][rt[i]] for i in range(3)])
    if not w:continue
    for ds in product(*lists):
     ok=w
     for r in range(z):
      val=chi([a[i][(rt[i]+ds[i][r])%m[i]] for i in range(3)])
      ok*=1-val
     acc+=ok
   rhs+=F(acc,dn)
  req(F(lhs,denom)==rhs,('reroot',ids,k));counts['cyclic_witness']+=1
# Exact formal Laplace and block low-count implication on every finite array.
for arr in product(range(3),repeat=7):
 total=arr.count(1)
 if total<=2:
  blocks=[arr[:3],arr[3:]]
  req(any(F(b.count(1),len(b))<=F(total,len(arr)) for b in blocks),'weighted block')
  counts['positive_low_block']+=1
# Residual good histogram contact lower after removing any prefix counts.
for q in (2,3,4):
 for k in (0,1,2):
  hs=tuple((3,4,5) for i in range(q))
  for rem in product(*[[(j,k-j,0) for j in range(k+1)]]*q):
   rr=[tuple(a-b for a,b in zip(h,r)) for h,r in zip(hs,rem)]
   p=sum(prod for c in (1,2) for prod in [__import__('functools').reduce(lambda u,v:u*v,[F(h[c],sum(h)) for h in rr],F(1))])
   bound=2*F(4-k,12)**q
   req(p>=bound,'good histogram bound');counts['good_hist_lower_bound']+=1
print(json.dumps({'counts':counts},sort_keys=True))
