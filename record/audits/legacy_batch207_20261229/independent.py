"""Independent exact native Ward-action and geometric-count controls."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import comb
import random
def need(x):
 if not x:raise ValueError('finite identity failed')
cnt=Counter();rng=random.Random(20992100)
def force(d,N):
 m=len(d);return [(6*d[i]-d[(i-1)%m]-d[(i+1)%m])%N for i in range(m)]
def phase(x,N):
 return (-pow(8,-1,N)*sum(3*x[i]**2-2*x[i]*x[(i+1)%len(x)]+3*x[(i+1)%len(x)]**2 for i in range(len(x))))%N
for N,m in product([9,15,25,41,81,121],range(3,15)):
 for _ in range(200):
  x=[rng.randrange(N) for i in range(m)];y=[rng.randrange(N) for i in range(m)]
  d=[(b-a)%N for a,b in zip(x,y)];r=force(d,N);i=rng.randrange(m);v=rng.randrange(N);k=rng.randrange(N)
  D=(phase(x,N)-phase(y,N))%N
  xx=x[:];yy=y[:];xx[i]=(xx[i]+4*v)%N;yy[i]=(yy[i]+4*v)%N
  DD=(phase(xx,N)-phase(yy,N))%N
  need((DD-D)%N==v*r[i]%N)
  need((DD-D-4*k*v)%N==v*(r[i]-4*k)%N)
  cnt['ward']+=1
# Exact occupation separation on one common edit.
for N in [9,15,25,41]:
 for a,b,z in product(range(N),repeat=3):
  if a==b or z==0:continue
  v=Counter({(a+z)%N:1,b:1});w=Counter({(b+z)%N:1,a:1})
  # Counters formed with repeated labels via lists instead of dictionary.
  need(Counter([(a+z)%N,b])!=Counter([(b+z)%N,a]))
  cnt['occupation']+=1
# Isolated ±4 sites within short arc, net zero, clean forced five residues and full period.
for m in range(21,90):
 N=81
 for _ in range(90):
  possible=list(range(3,m//3,3))
  if len(possible)<2:continue
  i,j=rng.sample(possible,2);d=[0]*m;d[i]=4;d[j]=-4
  r=force(d,N);lift=[v if v<=N//2 else v-N for v in r]
  need(set(lift)<={0,-4,4,-24,24} and sum(lift)==0 and any(lift))
  need(not any(m%q==0 and all(r[j]==r[(j+q)%m] for j in range(m)) for q in range(1,m)))
  cnt['primitive']+=1
# Exact lazy random walk, support ±L and probability one; characteristic at N=4.
for L in range(0,70):
 dist={0:F(1)}
 for j in range(L):
  out=Counter()
  for u,p in dist.items():
   for h,q in [(-1,F(1,4)),(0,F(1,2)),(1,F(1,4))]:out[u+h]+=p*q
  dist=out
 need(sum(dist.values())==1 and all(abs(u)<=L for u in dist))
 need(sum(p*[1,0,-1,0][u%4] for u,p in dist.items())==F(1,2)**L)
 cnt['blur']+=1
# exact parameter constants in badge and high-force threshold
tau=F(1,10**80);delta=F(1,10**75);t=800*tau;B=7/delta
need(50*(t/6)*B==F(7,15)<F(1,2))
need(t/36>4*3*F(79,50)*tau)
need(2*40000**2*F(1,10**11)==F(32,1000)<F(1,16))
need(2*40000**2*41**30*F(1,10**65)<F(1,16))
cnt['thresholds']+=4
print('PASS independent finite identities',dict(cnt),'total',sum(cnt.values()))
