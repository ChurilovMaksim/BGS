#!/usr/bin/env python3
"""Independent exact combinatorial and rational torus slide controls, no physical proof."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
import random,json
R=random.Random(277431); counts=Counter(); adverse=Counter()
def req(v,label):
 if not v:raise RuntimeError(label)

def cyc(p):
 seen=set();ans=[]
 for i in range(len(p)):
  if i in seen:continue
  q=[];j=i
  while j not in seen:seen.add(j);q.append(j);j=p[j]
  ans.append(q)
 return ans

def timeline(p,d):
 reg={};cycles=[]
 for c in cyc(p):
  z=[];idx=len(cycles)
  for i in c:
   reg[i]=(idx,len(z));z.extend((i,t) for t in range(d[i]))
  cycles.append(z)
 return reg,cycles

def runs(seq):
 z=[];i=0
 while i<len(seq):
  j=i+1
  while j<len(seq) and seq[j]==seq[i]:j+=1
  z.append((seq[i],j-i));i=j
 return z

# Actual cyclic time arrays on each shore, including different numbers of shore cycles.
# Goodness is the abstract logical condition that a wrong reference label/offset
# cannot compare for J0 dates. Here we test the finite overlay identities only.
for _ in range(250):
 k=R.randrange(2,25);p=list(range(k));R.shuffle(p)
 while True:
  pi=list(range(k));R.shuffle(pi)
  if all(pi[i]!=i for i in range(k)):break
 tau=[p[pi[i]] for i in range(k)]; d=[R.randrange(31,56) for i in range(k)];J=8
 e=[0]*k
 for c in cyc(pi):
  val=R.randrange(-J+1,J)
  for i in c:e[i]=val
 s=[0]*k
 for i in range(k):s[p[i]]=e[i];req(e[i]==e[pi[i]],'cycle shift')
 req(all(e[i]==s[tau[i]] for i in range(k)),'both shores compatibility')
 du=[d[i]+e[i]-s[i] for i in range(k)];req(sum(du)==sum(d) and min(du)>2*J,'shifted total clock and length')
 U,Ut=timeline(p,d);V,Vt=timeline(tau,d)
 for i in range(k):
  c,u=U[i];f,v=V[i]; seq=[]
  for t in range(du[i]):
   a=Ut[c][(u+s[i]+t)%len(Ut[c])];b=Vt[f][(v+s[i]+t)%len(Vt[f])];seq.append(a[0] if a==b else -1)
  good=[j for j,n in runs(seq) if n>=J and j>=0]
  req(good==[i],'intrinsic matching label and offset')
  req(all(n<J for j,n in runs(seq) if j<0),'wrong matches near shifts shorter than J')
  counts['valid_cyclic_overlay']+=1
  # Deliberately wrong exact offset of second lower interval by +1.
  bad=[]
  for t in range(du[i]):
   a=Ut[c][(u+s[i]+t)%len(Ut[c])];b=Vt[f][(v+s[i]+t+1)%len(Vt[f])];bad.append(a==b)
  req(any(not b and n>=J for b,n in runs(bad)),'wrong offset long-run excluded');adverse['wrong_offset_not_same_label_only']+=1
 # A wrong shift on one member of a derangement cycle cannot satisfy both shores.
 j=R.randrange(k);ee=e[:];ee[j]+=1;ss=[0]*k
 for i in range(k):ss[p[i]]=ee[i]
 req(any(ee[i]!=ss[tau[i]] for i in range(k)),'wrong synchronized shift');adverse['one_label_shift_forbidden']+=1
 counts['clock_and_multicycle_shift']+=1

# Actual integer bare L on rational torus. All marks and chosen anchor may
# cross the coordinate fundamental-domain cut; local edge lifts are exact.
def L(z):return (3*z[0]-4*z[1],-2*z[0]+3*z[1])
def tor(z):return (z[0]%1,z[1]%1)
def lift(z):return ((z[0]+F(1,2))%1-F(1,2),(z[1]+F(1,2))%1-F(1,2))
def sub(x,y):return (x[0]-y[0],x[1]-y[1])
def add(x,y):return (x[0]+y[0],x[1]+y[1])
for _ in range(120):
 q=R.randrange(2,130);m=R.randrange(1,8);base=(F(R.randrange(0,100),100),F(R.randrange(0,100),100)); safe=F(1,10**5*7**m)
 offsets=[(safe*R.randrange(-70,71),safe*R.randrange(-70,71)) for i in range(q)]
 pts=[tor(add(base,z)) for z in offsets]; prev=None
 for t in range(m+1):
  edge=[lift(sub(pts[(i+1)%q],pts[i])) for i in range(q)]
  if prev is not None:req(all(L(a)==b for a,b in zip(prev,edge)),'exact local lift L covariance');counts['edge_lift_covariance']+=q
  acc=(F(0),F(0))
  for i in range(q-1):
   acc=add(acc,edge[i]);req(acc==lift(sub(pts[i+1],pts[0])),'no q dependent winding on localized cluster');counts['path_sum_anchor_lift']+=1
  req(add(acc,edge[-1])==(0,0),'closed cycle zero deck in endpoint cluster');counts['cycle_no_deck']+=1
  prev=edge;pts=[tor(L(x)) for x in pts]
# Adverse: small adjacent edges by themselves allow a path with nonzero deck.
for q in (17,49,101):
 pts=[(F(i,q),F(0)) for i in range(q)];edges=[lift(sub(pts[(i+1)%q],pts[i])) for i in range(q)]
 req(max(abs(a[0]) for a in edges)<=F(1,q),'small edge adverse'); req(sum(a[0] for a in edges)==1,'nonzero closed deck without endpoint cluster');adverse['small_edges_without_cluster_winding']+=1

# Exact rational monotone path-kernel analogue with anchor max conditions,
# including duplicated unstable grid marks (after gap removal).
for grid in (4,5):
 pts=[F(j,grid-1) for j in range(grid)]
 for q in (2,3,4,5):
  for K in (3,17,51):
   g=lambda a,b:F(1)/(1+K*abs(a-b)); path_l1=max(sum(g(a,b) for b in pts)/grid for a in pts)
   acc=F(0); dup=0
   for z in product(pts,repeat=q):
    if max(abs(x-z[0]) for x in z)<F(1,2):continue
    edges=[abs(z[i]-z[(i+1)%q]) for i in range(q)];req(max(edges)>=F(1,2*(q-1)),'forced adjacent edge along anchor path')
    term=F(1)
    for i in range(q):term*=g(z[i],z[(i+1)%q])
    acc+=term/grid**q
    if min(edges)==0:dup+=1
   force=F(1)/(1+F(K,2*q));req(acc<=q*force*path_l1**(q-1),'all q path union integration check');counts['anchor_forced_path_exact']+=1
   adverse['zero_edge_others_not_uniformly_large']+=dup
print(json.dumps({'status':'PASS','counts':dict(counts),'adverse':dict(adverse),'scope':'exact abstract cyclic-overlay and bare rational lift, anchored forced-edge path kernel, physical trajectory and oscillatory analysis separate'},sort_keys=True))
