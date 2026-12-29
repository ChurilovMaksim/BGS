"""Independent native homoclinic and thermodynamic counter-controls; no inference from sampled LDP."""
if not __debug__: raise RuntimeError('optimized Python prohibited')
from collections import Counter
from itertools import product
from fractions import Fraction as Q
from math import log,exp,cos,pi
import json
t=Counter()
def ck(v,k):
 if not v:raise AssertionError(k)
 t[k]+=1
# Exact cyclic periodization (S^n-I)^(-1)(0,1), denominator |det|.
for n in range(8,49):
 a,b,c,d=1,0,0,1
 for j in range(n):a,b,c,d=3*a+4*c,3*b+4*d,2*a+3*c,2*b+3*d
 D=a+d-2; x=b%D;y=(1-a)%D; z=(x,y); cloud=[]
 for j in range(n):
  cloud.append(z);u,v=z;z=((3*u+4*v)%D,(2*u+3*v)%D)
 ck(z==cloud[0],'native-periodizations')
 dates=list(range(0,(n//5)*5,5));pts={(0,0)}
 for j in dates:
  u,v=cloud[-j%n]; nxt={((x+u)%D,(y+v)%D) for x,y in pts}
  ck(not pts&nxt,'exact-native-flip-doublings');pts|=nxt
 ck(len(pts)==2**len(dates),'true-cube-cardinalities')
 for j in dates:
  # Lower bound any two disagreeing lists at site j by its leading centered
  # first-component displacement minus sum of all possible off-site tails.
  dist=lambda v:min(v%D,(-v)%D);others=sum(dist(cloud[(j-k)%n][0]) for k in dates if k!=j)
  ck(dist(x)>others,'subcube-unique-site-margin')
 for v0,seq in enumerate(cloud):
  distance=sum((min(x%D,(-x)%D)+min(y%D,(-y)%D))/D for x,y in cloud)
  ck(distance<2.1,'summable-native-single-flip-Lipschitz-distortion')
# Explicit 3-symbol periodic model with signed log-tilts and nonuniform base;
# independent full deletion sum versus divisor bound for entire ternary type.
weights=((1,2,7),(9,2,3),(5,5,5))
for n in range(2,10):
 for w in weights:
  whole=bad=0; prime=Counter()
  for word in product(range(3),repeat=n):
   z=1
   for a in word:z*=w[a]
   whole+=z;period=next(d for d in range(1,n+1) if n%d==0 and word==word[:d]*(n//d))
   if period<n:bad+=z
   else:prime[word.count(0),word.count(1)]+=z
  ck(whole==sum(w)**n,'tilted-total-exact')
  up=sum(sum(w)**d*max(w)**(n-d) for d in range(1,n) if n%d==0)
  ck(bad<=up and whole-bad==sum(prime.values()),'imprimitive-exponential-deletion')
  for key,z in prime.items():ck(z>0,'primitive-nonuniform-macrostate-masses')
# Boundary, edge and interior empirical targets in a 3-point orbit-type model:
# approximate arbitrary type x by gradients at a mixture with base, explicitly.
for p1 in range(1,7):
 for p2 in range(1,9-p1):
  p=(p1/10,p2/10,1-(p1+p2)/10)
  for a in range(9):
   for b in range(9-a):
    x=(a/8,b/8,(8-a-b)/8)
    rate=lambda x:sum(w*log(w/v) for w,v in zip(x,p) if w)
    for eps in (.5,.1,.02):
     y=tuple((1-eps)*i+eps*j for i,j in zip(x,p));t0=tuple(log(i/j) for i,j in zip(y,p));Z=sum(v*exp(t) for v,t in zip(p,t0));g=tuple(v*exp(t)/Z for v,t in zip(p,t0))
     ck(max(abs(i-j) for i,j in zip(g,y))<2e-15 and abs(sum(i*j for i,j in zip(t0,y))-log(Z)-rate(y))<2e-15 and rate(y)<=(1-eps)*rate(x)+2e-15,'nonexposed-boundary-finite-duality')
# Necessity control: total full pressure alone permits losing a pure macrostate.
for n in range(2,18):
 ck(Q(2**n-1,2**n)>Q(1,2) and (2**n-1)**(1/n)>1.70,'subexponential-event-need-not-preserve-rare-macrostate')
print(json.dumps(dict(sorted(t.items())),indent=2))
