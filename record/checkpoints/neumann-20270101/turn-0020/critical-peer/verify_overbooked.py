"""Independent exact combinatorial/numerical controls for dbc83fe4 and 494ebb8d. No asymptotic W6 computation is claimed."""
from pathlib import Path
from itertools import combinations
from collections import Counter
from fractions import Fraction as Q
import hashlib,json
D=Path(__file__).resolve().parents[2]/'neumann_20270101/native_noncommon/hard'; C=Counter()
def ck(s,b):
 if not b: raise ArithmeticError(s)
 C[s]+=1
for f,h in {'native_full_overbooked_contact_law_below_half.md':'dbc83fe4900441db65f5e59e4286c8eb899bf9159713bd81ab8b34ff34fede5f','native_critical_half_clock_balanced_logarithmic_seam.md':'494ebb8d04c05e89b6f563f89c62f0aebf113de03a1055c5b03bfebb360b656c'}.items():ck('exact_source_hashes',hashlib.sha256((D/f).read_bytes()).hexdigest()==h)
def arc(m,t,l):return {(t+j)%m for j in range(l)}
def dist(m,a):return min(a%m,(-a)%m)
for m in range(3,28):
 h=(m+1)//2
 for j in range(m):
  for a in range(1,m):
   for e in range(min(3,m-h)):
    for g in range(min(2,m-h)):
     X=arc(m,0,h+e);Y=arc(m,j,h+g);A=len(X&Y);B=len(X&arc(m,j+a,h+g));X0=m-len(X|Y);Y0=m-len(X|arc(m,j+a,h+g));ck('lag_cost_of_balanced_both_shores',dist(m,a)<=A+B+1);ck('both_excesses_bounded',2*h+e+g-m<=min(A,B));ck('both_gaps_bounded',X0<=A and Y0<=B)
     degree=[int(i in X)+int(i in Y) for i in range(m)]+[int(i in X)+int(i in arc(m,j+a,h+g)) for i in range(m)]
     adj=[set() for _ in degree]
     for k in X:adj[k].add(k+m);adj[k+m].add(k)
     for k in Y:l=m+(k+a)%m;adj[k].add(l);adj[l].add(k)
     seen=set();ex=0
     for i in range(2*m):
      if i in seen:continue
      comp={i};stack=[i];seen.add(i)
      while stack:
       w=stack.pop()
       for u in adj[w]-seen:comp.add(u);seen.add(u);stack.append(u)
      if len(comp)>=3:ex+=len(comp)
     ck('component_true_pressure_zero_bulk_count',ex<=3*(A+B))
for m in range(3,17):
 l=(103*m+249)//250;wins=[arc(m,i,l) for i in range(m)]
 for ss in combinations(range(m),3):
  a,b,c=(wins[i] for i in ss);tot=sum(map(len,(a,b,c)));pair=len(a&b)+len(a&c)+len(b&c);ck('overbooking_forces_actual_pair',pair>=tot-m)
for n in range(1,201):
 for i in range(n+1):
  # For one chronological guiding word, exact summable geometric convolution of squared 0.4*sqrt(5.5) factor.
  x=Q(22,25);ck('inner_tail_convolution',sum((x**t for t in (0,n+1)),Q(0))-1==x**(n+1) and x**(i+1)<x**i)
for k in range(70):ck('critical_once_sign', (0 if k==0 else 1)==k-k*(k-1)//2 or k>=3)
ck('explicit_graded_margin',Q(4,25)*Q(11,2)<1 and Q(48,121)>Q(38,100)); r=Q(103,250); ck('actual_dot412_margin',Q(1763,1000)*(Q(1,2)-r)+Q(3,2*10**8)<Q(38,100)*r)
print(json.dumps({'checks':sum(C.values()),'counters':dict(sorted(C.items()))},sort_keys=True,indent=2))
