#!/usr/bin/env python3
'''Finite discrete slide/atlas/path controls only, not actual trajectory matching or physical W6 proof.''' 
import json, random, math
from fractions import Fraction as Q
from itertools import product
R=random.Random(31011);checks={}
def ck(k,p):
 if not p:raise ArithmeticError(k)
 checks[k]=checks.get(k,0)+1
# Exact cyclic slide group for arbitrary sigma and pi derangement, target tau=sigma pi.
for _ in range(1200):
 k=R.randrange(2,30);sig=list(range(k));R.shuffle(sig)
 while True:
  pi=list(range(k));R.shuffle(pi)
  if all(pi[i]!=i for i in range(k)):break
 tau=[sig[pi[i]] for i in range(k)]
 e=[None]*k
 for i in range(k):
  if e[i] is None:
   v=R.randrange(-8,9);j=i
   while e[j] is None:e[j]=v;j=pi[j]
 s=[None]*k
 for i in range(k):s[sig[i]]=e[i]
 d=[R.randrange(100,300) for i in range(k)];dp=[d[i]+e[i]-s[i] for i in range(k)]
 ck('synchronized_cycle_start_end',all(e[i]==s[sig[i]]==s[tau[i]] for i in range(k)))
 ck('clock_conservation',sum(dp)==sum(d) and min(dp)>0)
 j=R.randrange(k);ee=e.copy();ee[j]+=1;ss=[None]*k
 for i in range(k):ss[sig[i]]=ee[i]
 ck('non_synchronized_adverse',not all(ee[i]==ss[tau[i]] for i in range(k)))
# Bare summed edge exact covariance and intermediate anchor span bound.
for _ in range(500):
 q=R.randrange(2,80);m=R.randrange(1,12);lam=Q(5);delta=Q(1,1000)
 pts=[(Q(R.randrange(-100,101),100)*delta*lam**(-m),Q(R.randrange(-100,101),100)*delta) for i in range(q)]
 edges=[(pts[(i+1)%q][0]-pts[i][0],pts[(i+1)%q][1]-pts[i][1]) for i in range(q)]
 k=R.randrange(1,q);p=(sum(z[0] for z in edges[:k]),sum(z[1] for z in edges[:k]))
 ck('exact_bare_path_lift',p==(pts[k][0]-pts[0][0],pts[k][1]-pts[0][1]))
 for r in range(m+1):
  z=(sum(e[0]*lam**r for e in edges[:k]),sum(e[1]*lam**(-r) for e in edges[:k]))
  ck('exact_bare_summed_covariance',z==(p[0]*lam**r,p[1]*lam**(-r)))
  ck('all_intermediate_anchor_spans_bounded',abs(z[0])<=abs(p[0]*lam**m) and abs(z[1])<=abs(p[1]))
# Radial pulse and chart partition bounds under actual varying multipliers (rational toy).
def K(x):return Q(0) if x<=1 else Q(1) if x>=2 else x-1
for _ in range(600):
 x=Q(1,10**6);pulse=[];full=[]
 while x<10:
  y=x*Q(R.randrange(500,601),100);v=K(y)-K(x);pulse.append(v)
  # chart sum <=1, exact on safe cases
  cs=[Q(R.randrange(0,5),10) for n in range(2)];full.append(v*sum(cs)); x=y
 ck('pulse_telescope_exact',sum(pulse)==1 and min(pulse)>=0)
 ck('chart_weight_at_most_one',0<=sum(full)<=1)
# Discrete path union bound tested by exact exhaustive short cycles, same forced-edge strategy.
for grid in [5,7,9]:
 pts=[Q(i,grid-1) for i in range(grid)]
 for K0 in [2,8,32]:
  for q in [2,3,4]:
   # rational decay toy gamma=1/2 upper/lower not used, use exact rational (1+Kdistance)^-1
   g=lambda a,b:1/(1+K0*abs(a-b));L1=max(sum(g(a,b) for b in pts)/grid for a in pts)
   lhs=Q(0)
   for xs in product(pts,repeat=q):
    if max(xs)-min(xs)<Q(1,2):continue
    z=Q(1)
    for i in range(q):z*=g(xs[i],xs[(i+1)%q])
    lhs+=z/grid**q
   force=1/(1+Q(K0,2*q));rhs=q*force*L1**(q-1)
   ck('forced_edge_path_union_bound',lhs<=rhs)
# Exponent and tiny-gap cost finite arithmetic controls.
ck('graph_C_1_7_contraction',5.829**1.7<25)
ck('loop_exponent_below_one',abs((2-2*.7+.1*(4*.7-2))-.68)<1e-14)
for q in range(2,300):
 ck('tiny_gap_strip_exponent_uniform',.8*.7*q-4*q+.1<0)
 ck('small_clock_all_type_pressure_exponent',.2+(.8*(1-.7)-.5)*q<0)
print(json.dumps({'status':'PASS','checks':checks,'total':sum(checks.values()),'scope':'finite exact slide clock, local-bare path arithmetic, partition and graph path bound; no physical trajectory transfer certification'},sort_keys=True))
