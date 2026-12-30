#!/usr/bin/env python3
"""Independent executable instances of the finite mechanical interfaces of 6a5f4bbe, not an extrapolation in the literal extremely small physical coupling."""
import itertools, math, json, random
from fractions import Fraction
from collections import Counter
cc=Counter(); rng=random.Random(995631)
def ck(x,key):
 if not x: raise AssertionError(key)
 cc[key]+=1
T=(3,2,4,3);I=(1,0,0,1)
def mm(X,Y):return(tuple(X[2*i]*Y[j]+X[2*i+1]*Y[2+j] for i in range(2) for j in range(2)))
def mv(A,u):return A[0]*u[0]+A[1]*u[1],A[2]*u[0]+A[3]*u[1]
def plus(u,v):return u[0]+v[0],u[1]+v[1]
def scale(k,u):return k*u[0],k*u[1]
def md(u,q):return u[0]%q,u[1]%q
def ms(u,q):x,y=md(u,q);return max(min(x,q-x),min(y,q-y))
def pwr(k):
 A=T;P=I
 while k:
  if k&1:P=mm(A,P)
  k//=2
  if k:A=mm(A,A)
 return P
def adj(A):return A[3],-A[1],-A[2],A[0]
def det(A):return A[0]*A[3]-A[1]*A[2]
def triple(letters):
 v=(0,0)
 for e,d in letters:v=plus(v,mv(pwr(e),d))
 return v
def check_period(N,m,bursts,h0):
 # One to three individual, possibly coincident dates per burst.
 ds=[(0,0)]*m
 for dates in bursts:
  for t,d in dates:ds[t]=plus(ds[t],d)
 dmax=max(max(abs(x),abs(y)) for x,y in ds)
 # Remove exactly zero-net bursts first, as the proof prescribes. Compare full net by a common cut before position 0.
 def net(dl):
  a=(0,0)
  for d in dl:a=plus(mv(T,a),d)
  return a
 kept=[]
 for dates in bursts:
  z=max(t for t,d in dates)
  a=triple([(z-t,d) for t,d in dates])
  if a!=(0,0):kept.append(dates)
  else:cc['integral-zero-multi-letter-burst-removed']+=1
 ds2=[(0,0)]*m
 for dates in kept:
  for t,d in dates:ds2[t]=plus(ds2[t],d)
 a=net(ds)
 ck(net(ds2)==a,'discarding-exact-zero-bursts-preserves-unchanged-full-affine-character')
 ds=ds2
 P=pwr(m);A=tuple(I[i]-P[i] for i in range(4));t=det(A);D=abs(t);s=1 if t>0 else -1
 y=scale(s,mv(adj(A),a));ystart=y;v=md(plus(y,scale(D,h0)),N*D);vstart=v;h=h0
 H=[];M=[];dmax=max(1,dmax)
 for d in ds:
  ck(max(abs(t) for t in y)<=5*D*dmax,'uniform-two-sided-real-Green-budget-independent-of-count')
  ck(v==md(plus(y,scale(D,h)),N*D),'exact-physical-bare-map-carrier-for-this-uncut-date')
  H.append(h);M.append(ms(v,N*D)*32>=N*D)
  y=plus(mv(T,y),scale(D,d));v=md(mv(T,v),N*D);h=md(plus(mv(T,h),scale(-1,d)),N)
 ck(v==vstart and h==h0 and y==ystart,'actual-all-three-cyclic-periodic-lifts')
 if not kept:return
 kept.sort(key=lambda xs:min(t for t,d in xs))
 q=len(kept); live=0;good=0;bcount=0;B=2*math.ceil(math.log(10*N,5))+3
 for i,x in enumerate(kept):
  maxdate=max(t for t,d in x);mindate=min(t for t,d in kept[(i+1)%q]);n=(mindate-maxdate-1)%m+1
  states=[j%m for j in range(maxdate+1,maxdate+1+n)]
  values=[H[j]!=(0,0) for j in states]
  ck(len(set(values))==1,'one-free-interval-has-a-single-zero-status-including-terminal')
  if values[0]:
   live+=1
   for off in range(0,n-B+1,B):
    idx=states[off:off+B];ck(max(ms(H[j],N) for j in idx)*16>=N,'a-macro-grid-observation-in-every-complete-disjoint-live-block')
    if 5*dmax*32<N:
     ck(any(M[j] for j in idx),'original-torus-orbit-is-macroscopic-not-only-auxiliary-carrier')
     good+=1
    bcount+=1
 ck(live*2>=q,'genuine-physical-nonzero-gap-cover-lower-bound')
 if live*2==q:cc['sharp-half-live-witness-against-all-intervals-active']+=1
 if bcount and good:cc['true-physical-aggregate-over-disjoint-blocks']+=good
# Genuine literal clocks, true raw alternating impulses with both exact empty carriers and complement visits.
for N,m,per in ((41,60,5),(41,70,5),(1681,2460,205),(1681,2870,205)):
 for q in (2,4,6,8,10,12):
  if q*per>m:continue
  dirs=[(1,0),(0,1),(1,1)]
  gaps=[per]*(q-1)+[m-(q-1)*per];ts=[0]
  for g in gaps[:-1]:ts.append(ts[-1]+g)
  raw=[[(t,scale((-1)**i,dirs[(i//2)%3]))] for i,t in enumerate(ts)]
  for h in [(0,0),(1,2)]:
   check_period(N,m,raw,h)
  # Internally neutral pair on coincident dates, removed before occupation.
  if per>=5:
   extra=sorted(raw+[[(2,(1,0)),(2,(-1,0))]],key=lambda k:k[0][0])
   check_period(N,m,extra,(0,0))
# Independent exhaustive cycle incidence proof, including singleton and odd cycles.
for q in range(1,17):
 for mask in range(1<<q):
  allc=all((mask>>i)&1 or (mask>>((i+1)%q))&1 for i in range(q))
  if allc:ck(q<=2*mask.bit_count(),'full-adverse-cyclic-vertex-cover-table')
  elif 2*mask.bit_count()<q:
   ck(any(not(mask>>i&1) and not(mask>>((i+1)%q)&1) for i in range(q)),'underpriced-mask-has-a-genuine-double-blank')
# Unbounded-height symbols in the two-eigenform identity. Explicit BOTH-unit, one-nonunit, and two-nonunit coordinates.
vec=[(1,0),(0,1),(1,-17),(1,17),(17,2),(17,-2),(41,0),(0,-41),(41,41),(-82,41)]
def rt(n):
 r=17;p=41
 for _ in range(1,n):r+=(-((r*r-2)//p)*pow(2*r,-1,41)%41)*p;p*=41
 return r
for n in (1,2,3,7):
 N=41**n;r=rt(n);g=(3+2*r)%N;ir=pow(r,-1,N)
 def ph(d,sgn=1):return (d[0]+sgn*ir*d[1])%N
 for u,v,w in itertools.product(vec,repeat=3):
  a=rng.randrange(9);b=rng.randrange(13);z=pow(g,a,N);q=pow(g,b,N);v0=triple([(0,u),(a,v),(b,w)])
  A=ph(u,-1)*ph(v);B=ph(u)*ph(u,-1)+ph(v)*ph(v,-1)-ph(w)*ph(w,-1);C=ph(u)*ph(v,-1)
  ck((A*z*z+B*z+C)%N==z*((ph(u)+z*ph(v))*(ph(u,-1)+pow(z,-1,N)*ph(v,-1))-ph(w)*ph(w,-1))%N,'true-moving-letter-quadratic-even-with-nonunit-extreme-coefficients')
  ck((ph(v0),ph(v0,-1))==((ph(u)+z*ph(v)+q*ph(w))%N,(ph(u,-1)+pow(z,-1,N)*ph(v,-1)+pow(q,-1,N)*ph(w,-1))%N),'direct-two-coordinate-integer-mechanics-compared-to-both-embeddings')
  if md(v0,N)==(0,0):ck((A*z*z+B*z+C)%N==0,'actual-modular-vanishing-even-with-mixed-41-orders')
  if A%41==0 or C%41==0:cc['reject-assumption-all-effective-letters-are-units']+=1
# True group high-order separated-library cardinal; integer adjugate congruence, not label counts.
for m,starts in ((751,[10,108,205]),(911,[5,106,210]),(1009,[3,107,208])):
 C=tuple(pwr(m)[i]-I[i] for i in range(4));D=abs(det(C));J=adj(C);S=set();count=0
 for offsets in itertools.product((-1,0,1,2,3,4),repeat=len(starts)):
  dates=[t+e for t,e in zip(starts,offsets) if e>=0]
  y=triple([(t,(1,0)) for t in dates]);v=md(mv(J,y),D)
  ck(v not in S,'independent-separated-calendars-yield-different-actual-characters')
  S.add(v)
  if dates:
   k=D//math.gcd(D,v[0],v[1]);norm=abs(2*y[0]**2-y[1]**2)
   ck(k*k*norm>=D,'actual-order-from-mixed-quadratic-norm-not-only-a-calendar-count')
   ck(k>(5**(m//3))//m,'genuine-exponential-order-in-original-large-quotient')
  count+=1
 ck(len(S)==6**len(starts) and m%5,'native-coprime-clock-cardinality-and-unique-displacement')
print(json.dumps(dict(source='6a5f4bbeb7a336edd565e5e4a8be27e51cfc864856644b74932965646ba31eff',status='PASS',checks=dict(cc),total=sum(cc.values()),scope='exact finite mechanics, coverage and quotient order; asymptotic affinity is from the analytic paper, not these clocks'),indent=2,sort_keys=True))
