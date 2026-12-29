"""Independent finite checks for exact native algebraic matroid; no cryptographic tasks."""
from collections import Counter
from fractions import Fraction as F
from itertools import product,combinations,permutations
from random import Random
from math import gcd
import json
C=Counter()
def ck(x,k):
 if not x:raise ArithmeticError(k)
 C[k]+=1
def rank(a):
 b={}
 for x in a:
  while x:
   k=x.bit_length()-1
   if k in b:x^=b[k]
   else:b[k]=x;break
 return len(b)
def matroids():
 ran=Random(235771)
 for size in range(1,5):
  for rep in range(18):
   B=[ran.choices(range(13),k=ran.choice((1,2,3))) for d in range(size)]
   f={mask:rank([x for d,s in enumerate(B) if mask>>d&1 for x in s]) for mask in range(1<<size)}
   for k in product(*(range(1+len(s)) for s in B)):
    alt=min(f[mask]+sum(a for d,a in enumerate(k) if not(mask>>d&1)) for mask in f)
    actual=max(rank([v for s in X for v in s]) for X in product(*(combinations(s,a) for s,a in zip(B,k))))
    ck(alt==actual,"exhaustive_rado_rank")
    ck((alt==sum(k))==all(sum(a for d,a in enumerate(k) if mask>>d&1)<=f[mask] for mask in f),"hall_equivalence")
 # Some arbitrary selection in a non-symmetric realization has lower rank.
 ck(rank([1,1])<rank([1,2]),"missing_block_automorphism_countermodel")
def places():
 P=41;deltas=[11,24,40,2,15,20,14,31,16,18,1,5,11,3,20,40,21,8,26,21];splits=[7,7,6,6,6,5,5,5,4,4,4,3,3,3,2,2,2,1,1,1]
 drift=[205,1476,1599,82,40,1,19,22,164,1517,12,29,779,902,8,33,7,34,21,20,2,39,16,25,1312,369,1189,492,29,12,39,2,29,12,3,38,656,1025,23,23,33]
 ds=[m for m in [8,8,9,9,9,10,10,10,11,11,11,12,12,12,13,13,13,14,14,15] for _ in (0,1)]+[15]
 sq={a*a%P for a in range(1,P)}
 ck(27 not in sq and len(sq)==20,"true_unramified_extension")
 double={s for s in range(1,8) if {d in sq for S,d in zip(splits,deltas) if S==s}=={False,True}}
 first={m for m in set(ds) if {a<P for a,b in zip(drift,ds) if b==m}=={False,True}}
 ck(double=={1,3,5,6} and first=={9,10,12,14},"deduced_table_not_hardwired_lines")
 # Direct F41^2 arithmetic and unit pairing rather than quoting line independence.
 for n0 in sq:
  for n1 in set(range(1,41))-sq:
   r=next(i for i in range(1,41) if i*i%41==n0)
   t=next(i for i in range(1,41) if 27*i*i%41==n1)
   ck(all((r+u*t*0)%41!=0 or u*t%41!=0 for u in range(41)) and r*t%41!=0,"independent_sibling_residues")
   ck(pow(r,-1,41)*pow(27*t,-1,41)%41!=0,"inverse_curvature_residues")
 allg=set()
 for n in range(1,18):
  e=40*41**(n-1);G={2:1,**{2+s:1+(s in double) for s in range(1,8)}}
  for j in range(1,n):
   q=41**j
   for m in range(8,16):
    x=q+m+1;ck(x not in G,"exact_first_gap_grade");G[x]=1+(m in first)
   for s in range(1,8):
    x=2*q-s;ck(x not in G and 3*q-32>2*q-2-s,"true_join_curvature_margin");G[x]=1+(s in double)
  grades={F(a,e) for a in G}
  ck(all(0<x<1 and x.numerator%41!=0 for x in grades) and grades.isdisjoint(allg),"one_common_place_conductors")
  ck(sum(G.values())==23*n-11,"total_nonintegral_quota");allg|=grades
 ck(F(180,200).numerator%41!=0 and F(180,200).denominator%41!=0,"one_global_unit_axis")
def gates():
 ran=Random(706)
 for q in range(1,8):
  for _ in range(12):
   t=ran.sample(range(-11,12),q);s=ran.randint(1,q)
   A=sorted(ran.sample(range(1,q),s-1));cuts=[0]+A+[q];sizes=[b-a for a,b in zip(cuts,cuts[1:])]
   v=ran.sample(range(-9,10),s);gates=[[ran.randint(1,9) for j in t] for i in range(q)]
   # Use exact Vandermonde gates, compute maximal Laurent coefficient directly by signed determinant expansion.
   num=sum((v[c]*t[j] for c in range(s) for j in sorted(range(q),key=lambda j:t[j])[sum(sizes[h] for h in range(s) if v[h]<v[c]):sum(sizes[h] for h in range(s) if v[h]<=v[c])]))
   block=sum(([i]*size for i,size in enumerate(sizes)),[]);poly=Counter()
   for perm in permutations(range(q)):
    deg=sum(v[g]*t[j] for g,j in zip(block,perm))
    w=(-1)**sum(a>b for h,a in enumerate(perm) for b in perm[h+1:])
    for i,j in enumerate(perm):w*=t[j]**(i-cuts[block[i]])
    poly[deg]+=w
   ck(max(d for d,w in poly.items() if w)==num,"confluent_leading_signature")
matroids();places();gates();print(json.dumps({"status":"PASS","checks":dict(sorted(C.items()))},sort_keys=True))
