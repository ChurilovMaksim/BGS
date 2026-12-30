"""Finite exact checks for native force/carry and the proof's ordered-word interfaces; no fit of the asymptotic or Matveev constants."""
from collections import Counter
import itertools,json,math,random
G=Counter();rng=random.Random(413451)
def ck(k,b,n=1):
 if not b: raise AssertionError(k)
 G[k]+=n
def add(u,v):return (u[0]+v[0],u[1]+v[1])
def mulk(k,u):return (k*u[0],k*u[1])
def T(u):return (3*u[0]+2*u[1],4*u[0]+3*u[1])
def apow(x,k):
 out=(1,0);base=x
 while k:
  if k&1:out=am(out,base)
  base=am(base,base);k//=2
 return out
def am(x,y):return (x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def norm(x):return x[0]*x[0]-2*x[1]*x[1]
def U(v):return (2*v[0],v[1])
def lpow(k):return apow((3,2) if k>=0 else (3,-2),abs(k))
def tp(k,v):
 a,b=lpow(k);return (a*v[0]+b*v[1],2*b*v[0]+a*v[1])
def cen(a,q):return (a+q//2)%q-q//2
raw=[(s*x,0) for x in (1,2,5,6,7,8,9) for s in (-1,1)]+[(x,y) for y in (-1,1) for x in (-8,-7,-6,-1,0,1,6,7,8)]
assert len(raw)==32
examples=[];witness_boundary=0
# A genuine realizable nonzero frequency after the true finite grid period, along with deliberately canceling raw subwords.
for n,m,shift,d,extra in [(1,53,4,(1,0),0),(1,55,7,(-1,1),2),(1,61,23,(0,-1),2),(1,67,48,(8,1),0),(2,211,2,(1,-1),2),(2,2107,83,(1,0),0)]:
 N=41**n; delta=5*41**(n-1)
 impulses={shift:[d],(shift+delta)%m:[mulk(-1,d)]}
 if extra:impulses.setdefault((shift+2)%m,[]).extend([(9,0),(-9,0)])
 Dlist=[sum((x[0] for x in impulses.get(j,[])),0) for j in range(m)]
 dlist=[(Dlist[j],sum(x[1] for x in impulses.get(j,[]))) for j in range(m)]
 A=(0,0)
 for x in dlist:A=add(T(A),x)
 z,b=lpow(m);p=1-z;q=-b;w=-2*b;dd=p*p-q*w;den=abs(dd);sg=1 if dd>0 else -1
 Y0=mulk(sg,(p*A[0]-q*A[1],p*A[1]-w*A[0]));Y=Y0
 # Choose the zero carrier just before the first raw letter when no wrap crosses the chosen time seam.
 H0=(0,0)
 if shift+delta>=m:
  raise AssertionError('unexpected cyclic placement in this fixture')
 Z0=tuple(cen(v,N*den) for v in Y0);Z=Z0
 HH=[];EE=[];Zall=[]
 for j in range(m):
  ynew=add(T(Y),mulk(den,dlist[j]));rawzn=T(Z);znew=tuple(cen(v,N*den) for v in rawzn)
  dif=add(znew,mulk(-1,rawzn));e=tuple(z//(N*den) for z in dif)
  h=tuple((a-b)//den for a,b in zip(Z,Y));hn=tuple((a-b)//den for a,b in zip(znew,ynew))
  ck('true-centered-periodic-integer-carrier-and-physical-carry',all(a%(N*den)==0 for a in dif) and all((a-b)%den==0 for a,b in zip(Z,Y)) and hn==add(add(T(h),mulk(N,e)),mulk(-1,dlist[j])) and max(map(abs,e))<=4)
  ck('exact-physical-label-rotation-injective-eigenform',U(T(Z))==am((3,2),U(Z)))
  HH.append(h);EE.append(e);Zall.append(Z);Y,Z=ynew,znew
 ck('true-forced-period-and-both-lift-closures',Y==Y0 and Z==Z0 and Z!= (0,0))
 # Verify unrolled cluster identity at each pair of bounding zero carriers, retaining correct true E digits and raw multiplicity.
 zero=[i for i,x in enumerate(HH) if x==(0,0)];assert zero
 nz=0;bad=0;minsize=10**3
 for a,b in zip(zero,zero[1:]+[zero[0]+m]):
  P=Q=(0,0);terms=[]
  for j in range(a,b):
   P=add(T(P),dlist[j%m]);Q=add(T(Q),EE[j%m])
   for v in impulses.get(j%m,[]):terms.append((U(v),b-1-j,0))
   if EE[j%m]!=(0,0):terms.append((mulk(-1,U(EE[j%m])),b-1-j,1))
  ck('unrolled-whole-cluster-integer-identity',P==mulk(N,Q))
  if P==(0,0):continue
  nz+=1
  if len(terms)>13:continue
  # Enumerate *all* minimal zero subcollections (not all individual zero subcollections are mixed).
  arr=[mulk(N**ep,am(v,lpow(ts))) for v,ts,ep in terms]
  sums=[(0,0)]*(1<<len(arr));zero_masks=[]
  for mask in range(1,len(sums)):
   bit=mask&-mask;i=bit.bit_length()-1;sums[mask]=add(sums[mask^bit],arr[i])
   if sums[mask]==(0,0) and all(mask&x!=x for x in zero_masks):zero_masks.append(mask)
  mixed=0
  for mask in zero_masks:
   sub=[x for i,x in enumerate(terms) if mask>>i&1]
   if len({v[2] for v in sub})<2:continue
   mixed+=1;minsize=min(minsize,len(sub))
   sub.sort(key=lambda p:41**(n*p[2])*(3+2*math.sqrt(2))**p[1],reverse=True)
   for jj in range(1,len(sub)):
    sm=(0,0)
    for v,ts,ep in sub[:jj]:sm=add(sm,mulk(N**ep,am(v,lpow(ts))))
    ck('true-minimal-mixed-block-all-ordered-prefixes-are-nonzero',sm!=(0,0))
   pp=[];tops=[]
   for ep in (0,1):
    ss=[x for x in sub if x[2]==ep];top=max(x[1]for x in ss);p0=(0,0)
    for v,ts,_ in ss:p0=add(p0,am(v,lpow(ts-top)))
    pp.append(p0);tops.append(top)
   ck('positive-integer-norm-square-41-power-closing',abs(norm(pp[0]))==N*N*abs(norm(pp[1])) and pp[1]!=(0,0) and pp[0]==mulk(-N,am(lpow(tops[1]-tops[0]),pp[1])))
  ck('at-least-one-mixed-minimal-subshell-with-nonzero-shores',mixed>=1)
 assert nz>0
 examples.append({'n':n,'m':m,'raw_letters':sum(map(len,impulses.values())),'true_nonzero_carries':sum(x!=(0,0) for x in EE),'nonzero_mixed_events':nz,'small_minimal_size_checked':None if minsize==1000 else minsize})
# Algebraic norm estimates for arbitrary signed normalized single shores, including adverse cancellation under the real embedding.
for i in range(1000):
 t=rng.randrange(1,9);exps=[rng.randrange(10) for _ in range(t)];us=[U(rng.choice(raw)) for _ in range(t)];top=max(exps);w=top-min(exps);P=(0,0)
 for u,z in zip(us,exps):P=add(P,am(u,lpow(z-top)))
 if P==(0,0):continue
 lam=3+2*math.sqrt(2);real=P[0]+math.sqrt(2)*P[1];other=P[0]-math.sqrt(2)*P[1]
 ck('finite-coefficient-single-shore-height-and-norm',abs(real)<=24*t+1e-7 and abs(other)<=24*t*lam**w+1e-7 and abs(norm(P))>=1)
 # Product in integers, not a numerically unstable product of small and large conjugates.
 ck('norm-is-invariant-under-within-shore-exponent-rebasing',norm(am(P,lpow(top)))==norm(P))
# Independent geometric recursion: selected increasing radii/rates, including equality and wrong direction.
for i in range(800):
 l=rng.randrange(1,17);b=rng.randrange(2,12);s=0
 for j in range(rng.randrange(1,16)):
  s=rng.randrange(b*(s+l)-l+1)
  ck('integer-prefix-width-bound-iterates-with-correct-exponent',s+l<=l*b**(j+1))
print(json.dumps({'counts':G,'total':sum(G.values()),'native_fixtures':examples,'scope':'finite exact carrier and mixed-block polynomial/norm interfaces, no asymptotic constants fitted or Matveev claimed tested','seed':413451},sort_keys=True,indent=2))
