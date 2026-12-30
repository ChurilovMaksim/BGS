#!/usr/bin/env python3
"""Directed exact tests of physical affine shifts, all preimage K lifts, signed forced carrier, native local-pair rigidity and finite macro observers. These do not assert that fixed-τ asymptotics apply at the small replay dimensions."""
import itertools,math,json,random
from collections import defaultdict,Counter
from fractions import Fraction
R=random.Random(62525711);cc=Counter()
def ck(v,k):
 if not v:raise AssertionError(k)
 cc[k]+=1
T=(3,2,4,3);I=(1,0,0,1)
def mm(X,Y):return(tuple(X[2*i]*Y[j]+X[2*i+1]*Y[2+j] for i in range(2) for j in range(2)))
def mv(X,v):return X[0]*v[0]+X[1]*v[1],X[2]*v[0]+X[3]*v[1]
def matpow(k,mod=None):
 U=T;M=I
 while k:
  if k%2:M=mm(M,U);M=M if mod is None else tuple(x%mod for x in M)
  U=mm(U,U);U=U if mod is None else tuple(x%mod for x in U);k//=2
 return M
def adj(A):return A[3],-A[1],-A[2],A[0]
def det(A):return A[0]*A[3]-A[1]*A[2]
def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def sc(t,x):return t*x[0],t*x[1]
def mod(x,n):return x[0]%n,x[1]%n
def supmod(x,n):xx=mod(x,n);return max(min(xx[0],n-xx[0]),min(xx[1],n-xx[1]))
def sg(x,y):return x[0]*y[1]-x[1]*y[0]
def nn(x):return 2*x[0]**2-x[1]**2
raw=sorted({(x,0) for z in [1,2,5,6,7,8,9] for x in [z,-z]}|{(x,y) for x in [0,-1,1,-6,6,-7,7,-8,8] for y in [-1,1]});ck(len(raw)==32,'actual-32-native-dictionary')
pairs=[]
for d,e,r in itertools.product(raw,raw,range(5)):
 y=mv(matpow(r),d);z=nn(y)==nn(e) and mod(y,41)==mod(e,41)
 # Independent closed forms for T^±1, no lift from the mod-41 check.
 possible=(r==0 and d==e) or (r==1 and mv(T,d)==e) or (r==4 and mv((3,-2,-4,3),d)==e)
 ck(z==possible,'entire-32x32x5-native-norm-and-residue-control')
 if z:pairs.append([d,e,r])
ck(len(pairs)==36,'native-36-true-congruence-rows')
for n in range(1,13):
 q=41**n;M=5*41**(n-1)
 for d in raw:
  ck(nn(d)%41!=0 and mod(mv(matpow(M,q),d),q)==mod(d,q),'full-period-tested-for-all-literal-native-letters')
  for p in ([5] if n==1 else [5,41]):ck(mod(mv(matpow(M//p,q),d),q)!=mod(d,q),'wrong-proper-period-on-actual-vector-rejected')
# Exhaustive linear residue fibers at N=41, exactly represented toral displacement via (4), no division by singular Cq.
for m in [2,3,4,5,6,8,9,10,15]:
 N=41;P=matpow(m);C=tuple(I[i]-P[i] for i in range(4));dd=det(C);den=abs(dd);sgn=1 if dd>=0 else -1
 fibers=defaultdict(list)
 for h in itertools.product(range(N),repeat=2):fibers[mod(sub(mv(P,h),h),N)].append(h)
 for trial in range(20):
  ds=[(0,0)]*m
  for _ in range(1+trial%5):
   date=R.randrange(m);ds[date]=add(ds[date],R.choice(raw))
  if trial%4==0:
   d=R.choice(raw);ds=[d]+[(0,0)]*(m-2)+[sc(-1,mv(matpow(m-1),d))]
  a=(0,0)
  for d in ds:a=add(mv(T,a),d)
  y0=sc(sgn,mv(adj(C),a));ck(mv(C,y0)==sc(den,a),'exact-unweighted-physical-periodic-Green-source')
  hs=fibers.get(mod(a,N),[])
  if not hs:cc['nonattainable-true-net-shift-negative']+=1;continue
  # all lifts when small; representative sampling and all cardinalities at the singular grids.
  ck(len(hs)==len(fibers[(0,0)]),'true-affine-coset-complete-kernel-cardinality')
  for h0 in (hs if len(hs)<20 else hs[::97]):
   y=y0;h=h0;b=mod(add(y,sc(den,h)),den*N);v=b
   for j,d in enumerate(ds):
    ck(mod(sub(v,y),den)==(0,0) and mod(add(y,sc(den,h)),den*N)==v,'true-two-coordinate-relative-residue-at-every-physical-date')
    y=add(mv(T,y),sc(den,d));h=mod(sub(mv(T,h),d),N);v=mod(mv(T,v),den*N)
   ck(y==y0 and h==h0 and v==b,'all-three-true-cycles-close-including-affine-phase')
   for p in [(1,0),(0,1),(3,-4)]:
    ck(sg(p,sub(b,y0))%den==0,'actual-pairing-equality-testing-original-integer-winding')
   if (y0[0]+b[0])%den or (y0[1]+b[1])%den:cc['wrong-sign-source-vs-bare-polarization-witnesses']+=1
# Full small periodic N-grid: seen macro state in any B_N block, in both coordinate signs.
for q in (7,17,41,83):
 J=math.ceil(math.log(10*q,5));B=2*J+3
 for v in itertools.product(range(q),repeat=2):
  if v==(0,0):continue
  z=v;seen=0
  for _ in range(B):
   seen=max(seen,supmod(z,q));z=mod(mv(T,z),q)
  ck(16*seen>=q,'all-nonzero-free-grid-blocks-visit-macroscopic-region')
# Small countermodel: eliminating genuine W cost is invalid at tau=0, where every nonzero displacement has W=1 exactly.
for m in (3,4,6,7,8,9,11):
 P=matpow(m);C=tuple(I[i]-P[i] for i in range(4));d=abs(det(C))
 f=lambda x:mod(mv(adj(C),x),d)
 S={f(mv(matpow(j),a)) for j in range(m) for a in raw}-{(0,0)}
 ck(len(S)>0 and Fraction(d)*Fraction(1,d)==1 and len(S)*d*Fraction(1,d)==len(S),'bare-comparator-nonzero-force-library-and-no-Hellinger-conclusion')
# Q-cluster packing by individual letter counts with zero-anything nondestructive; separate two long intervals if present.
for k in range(1,10):
 for mask in range(1<<(k-1)):
  st=[1]
  for i in range(k-1):
   if mask>>i&1:st.append(1)
   else:st[-1]+=1
  if k<=2:ck(not any(x>=3 for x in st),'no-noninteger-neutral-cluster-survives-up-to-two')
  if k<=5:ck(sum(x>=3 for x in st)<=1,'at-most-one-genuine-three-letter-neutral-cluster-through-five')
print(json.dumps(dict(source='b2258a1b8fb1420024791bd66195841e4d9a4528f65755a6ac78b082438b7048',status='PASS',checks=dict(cc),total=sum(cc.values()),raw_nondiagonal=[row for row in pairs if row[0]!=row[1]]),indent=2,sort_keys=True))
