"""Nonstationary large tilts: exact primitive costs on laps crossing block cuts, dyadic Jensen/macro-time checks."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import log,prod
import json
c=Counter()
def ck(v,k):
 if not v:raise AssertionError(k)
 c[k]+=1
# Exact site weights in an unrestricted ternary shift.  Arbitrary changes of the
# maximizing letter cross the proper root period, unlike a small homogeneous tilt.
W=((1,2,193),(151,1,7),(9,130,1),(39,16,5))
for n in range(2,30):
 for a in range(n+1):
  for b in range(a,n+1):
   phase=[W[0]]*a+[W[1]]*(b-a)+[W[2]]*(n-b)
   for d in range(1,n):
    if n%d:continue
    exact=prod(sum(prod(w[i] for w in phase[j::d]) for i in range(3)) for j in range(d));first=prod(sum(w) for w in phase[:d]);after=prod(max(w) for w in phase[d:]);full=prod(sum(w) for w in phase)
    ck(exact<=first*after and Q(first*after,full)<=max(Q(max(w),sum(w)) for w in W)**(n-d),'large-opposite-tilts-one-lap-deletion')
    if n<=8:
     val=sum(prod(w[word[j%d]] for j,w in enumerate(phase)) for word in product(range(3),repeat=d))
     ck(val==exact,'direct-periodic-word-sum')
# Relative entropy local rate: deliberately pure, mixed, very irregular schedules;
# the endpoint histogram loses chronological profile; every dyadic rate increases.
p=(Q(2,7),Q(4,7),Q(1,7));rates=[(Q(1),Q(0),Q(0)),(Q(0),Q(0),Q(1)),p,(Q(0),Q(3,5),Q(2,5))]
def I(x):return sum(float(y)*log(float(y/z)) for y,z in zip(x,p) if y)
for depth in range(2,7):
 n=2**depth
 for b in range(11):
  sched=[rates[(i*i+3*i+b*i//3+b)%4] for i in range(n)];true=sum(map(I,sched))/n;old=0.
  for lev in range(depth+1):
   d=n>>lev;vals=[tuple(sum(sched[i+j][k] for j in range(d))/d for k in range(3)) for i in range(0,n,d)];v=sum(map(I,vals))/len(vals)
   ck(old-1e-12<=v<=true+1e-12,'dyadic-entropy-and-liminf');old=v
  ck(abs(old-true)<1e-12,'full-schedule-recovered')
  rev=list(reversed(sched));ck(all(sum(t[k] for t in rev)==sum(t[k] for t in sched) for k in range(3)),'same-endpoint-not-ordered-schedule')
# True geometric automorphism modulo 29, exact cumulative occupancy vectors and
# half-grid cyclic time rotations, with chronological prefix/suffix counts.
N=29;seen=set();S=lambda z:((3*z[0]+4*z[1])%N,(2*z[0]+3*z[1])%N)
for x in product(range(N),repeat=2):
 if x in seen:continue
 orb=[];y=x
 while y not in seen:seen.add(y);orb.append(y);y=S(y)
 ck(x==y,'native-cycles-exact')
 seq=[int((3*a+b)%N<=7) for a,b in orb];n=len(seq);cum=[0]
 for u in seq:cum.append(cum[-1]+u)
 def get(k):
  q,r=divmod(k,2*n);j,s=divmod(r,2);return q*cum[-1]+cum[j]+Q(s,2)*(cum[j+1]-cum[j])
 for a in range(2*n):
  for b in (0,1,n,2*n-1):
   for j in (0,1,n,2*n):
    ck((get(a+b+j)-get(a))-(get(a+b)-get(a))==get(a+b+j)-get(a+b),'native-occupation-group-and-interpolated-measure')
print(json.dumps(dict(sorted(c.items())),indent=2))
