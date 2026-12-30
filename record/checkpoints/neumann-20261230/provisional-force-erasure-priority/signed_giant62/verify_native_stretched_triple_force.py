#!/usr/bin/env python3
"""Native physical raw table: finite exact norm elimination, direct congruences vs integer equality at fixed short calendars, both split coordinates and singular/nontrivial aliases. The asymptotic three-letter separation uses Yu's theorem in the manuscript, not finite enumeration."""
from collections import Counter
import itertools,json
cc=Counter()
def ck(v,q):
 if not v:raise AssertionError(q)
 cc[q]+=1
raw=sorted({(x,0) for z in (1,2,5,6,7,8,9) for x in (z,-z)}|{(x,y) for x in (0,-1,1,-6,6,-7,7,-8,8) for y in (-1,1)})
def T(v):x,y=v;return 3*x+2*y,4*x+3*y
def nn(x):return 2*x[0]**2-x[1]**2
def uv(x,rt,q):return (x[0]+x[1]*pow(2,-1,q)*rt)%q,(x[0]-x[1]*pow(2,-1,q)*rt)%q
def root(n):
 rt=17;m=41
 for _ in range(1,n):rt+=((-((rt**2-2)//m)*pow(2*rt,-1,41))%41)*m;m*=41
 return rt
for n in (1,2,3,7):
 q=41**n;rt=root(n);lam=(3+2*rt)%q
 ck(rt**2%q==2 and (lam*pow(lam,-1,q))%q==1,'actual-41-adic-two-split-embeddings')
 for u,v,w in itertools.product(raw,repeat=3):
  a,b=((3*u[0]-v[1])%9,(2*w[1]+u[1])%11);U,ub=uv(u,rt,q);V,vb=uv(v,rt,q);W,wb=uv(w,rt,q);Z=pow(lam,a,q);Y=pow(lam,b,q);iz=pow(Z,-1,q);iy=pow(Y,-1,q)
  p=((ub*V)*Z**2+(U*ub+V*vb-W*wb)*Z+U*vb)%q
  ck(p==(Z*((U+Z*V)*(ub+iz*vb)-W*wb))%q,'true-triple-fixed-quadratic-norm-elimination-all-32768-raw-triples')
  ck((ub*V)%41!=0 and (U*vb)%41!=0,'both-unit-quadratic-coefficients-include-repeated-roots')
  if (U+Z*V+Y*W)%q==0 and (ub+iz*vb+iy*wb)%q==0:ck(p==0,'native-both-coordinate-congruence-necessarily-polynomial-root')
  if p and not ((U+Z*V+Y*W)%q):cc['one-split-coordinate-alone-is-not-enough']+=1
# Direct brute chronological calendar samples, complete exact integer comparison for all 32 target-type pairs and 20x20 lags, then selected longer lags.
for n in (1,2,3,4,6):
 q=41**n;pows={}
 for d in raw:
  a=[d]
  for j in range(64):a.append(T(a[-1]))
  pows[d]=a
 targets={((x%q,y%q)): (x,y) for x,y in raw}
 for v,w in itertools.product(raw,repeat=2):
  for a,b in itertools.product([0,1,2,3,4,5,7,10,13,16,19,24,32,41,52,63],repeat=2):
   x=-(pows[v][a][0]+pows[w][b][0]);y=-(pows[v][a][1]+pows[w][b][1]);d=targets.get((x%q,y%q))
   if (x,y) in raw:ck(d==(x,y),'real-integer-neutral-triple-keeps-exact-bare-source')
   elif d is not None:cc['finite-congruence-without-global-equality-negative']+=1;ck(n<3,'wrong-small-n-uniformity-detected-not-used')
   else:cc['finite-real-and-residue-both-nonneutral']+=1
# Negative to extending local calendar rigidity across all times, using a true integral pair plus a complete grid orbit.
for n in range(1,7):
 q=41**n;M=5*41**(n-1);d=(1,0);u=(5,0);v=(-6,0)
 def prod(A,B):return tuple((A[2*i]*B[j]+A[2*i+1]*B[2+j])%q for i in range(2) for j in range(2))
 k=M;Z=(3,2,4,3);P=(1,0,0,1)
 while k:
  if k%2:P=prod(P,Z)
  Z=prod(Z,Z);k//=2
 ck((P[0]*d[0]+u[0]+v[0])%q==0 and (P[2]*d[0]+u[1]+v[1])%q==0 and M>=5,'genuine-long-full-period-triple-is-modular-not-integral')
for k in range(1,10):
 for mask in range(1<<(k-1)):
  l=[1]
  for j in range(k-1):
   if mask>>j&1:l.append(1)
   else:l[-1]+=1
  if k<=7:ck(sum(t>=4 for t in l)<=1,'no-two-genuine-neutral-clusters-through-seven')
  if k==8 and l==[4,4]:cc['first-uncontrolled-four-plus-four-structural-negative']+=1
print(json.dumps(dict(source='c3d923eb442629725ad49094da9ce88e7a1cc93530fb21d65faefdb79f3316c4',status='PASS',checks=dict(cc),total=sum(cc.values())),indent=2,sort_keys=True))
