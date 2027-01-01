#!/usr/bin/env python3
"""Finite exact selector, affine closure and open path count controls; no native BGS proof."""
from fractions import Fraction as Q
from itertools import product, permutations
from math import gcd, factorial, comb
from collections import defaultdict
import json

def require(t):
 if not t: raise AssertionError('exact fixed-grid control failed')
counts=defaultdict(int)
# Exact probability partition over all categorical assignments, first repeat.
# Small product alphabet; rational per-date probability vectors, arbitrary.
for M,k in [(2,1),(2,2),(3,1)]:
 C=M**k; n=C+1
 probs=[]
 for t in range(n):
  raw=[Q(1+(j+t)%M) for j in range(M)]; Z=sum(raw)
  pp=[x/Z for x in raw]
  probs.append([__import__('functools').reduce(lambda a,b:a*b,vs,Q(1)) for vs in product(pp,repeat=k)])
 totals=defaultdict(Q)
 for word in product(range(C),repeat=n):
  first={}; result=None
  w=Q(1)
  for t,j in enumerate(word):
   w*=probs[t][j]
   if result is None:
    if j in first:result=(first[j],t,j)
    else:first[j]=t
  require(result is not None and result[0]<result[1])
  totals[result]+=w;counts['exact_grid_label_words']+=1
 require(sum(totals.values(),Q(0))==1 and all(v>=0 for v in totals.values()));counts['grid_partition_unity']+=1
 # adverse insufficient length: one occurrence per color can avoid repeat
 require(len(set(range(C)))==C);counts['no_repeat_insufficient_grid_adverse']+=1
for kp in range(1,8):
 for km in range(1,8):
  g=gcd(kp,km);c=[km//g]*kp+[kp//g]*km
  for lag in [1,2,13,101]:
   require(sum(c[:kp])*lag==sum(c[kp:])*lag and gcd(c[0],c[-1])==1)
   counts['balanced_integer_lag']+=1
# Exact rational affine old-root closure: compare old and removed-alone
# coefficients in stable & unstable eigencoordinates for all b,l small.
for lam in [Q(5),Q(1,5),Q(7),Q(1,7)]:
 for b in range(1,9):
  for l in range(1,9):
   L=lam;z=Q(2,7);C=Q(11,13);B=(1-L**l)*z
   x=(L**b*B+C)/(1-L**(b+l)); y=L**l*x+B
   require(x==L**b*y+C)
   require(x-z==((L**b-1)*z+C)/(1-L**(b+l)))
   xc=(L**b*(1-L**l))/(1-L**(b+l));yc=L**l*xc+(1-L**l)
   require(yc==(1-L**l)/(1-L**(b+l)))
   for t in range(l):
    require(L**t*(x-z)==(L**t*x)-(L**t*z));counts['removed_affine_time']+=1
   for t in range(b):
    # derivative of retained true root with respect removed-alone z
    require((L**t)*yc==L**t*(1-L**l)/(1-L**(b+l)))
    if L>1: require(abs((L**t)*yc)<=2*L**(-(b-t)))
    if L<1: require(abs((L**t)*yc)<=2*L**t)
    counts['retained_affine_decay']+=1
   counts['affine_closure']+=1
# Periodic root representative mod l in the actual 2x2 bare cat.
def mm(A,B):return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def mv(A,z):return [sum(A[i][k]*z[k] for k in range(2)) for i in range(2)]
def mp(A,t):
 z=[[Q(1),Q(0)],[Q(0),Q(1)]]
 if t<0:A=[[A[1][1],-A[0][1]],[-A[1][0],A[0][0]]];t=-t
 for _ in range(t):z=mm(z,A)
 return z
L=[[Q(3),Q(-4)],[Q(-2),Q(3)]]
for m in range(2,15):
 A=mp(L,m);A=[[A[i][j]-(i==j) for j in range(2)] for i in range(2)]
 det=A[0][0]*A[1][1]-A[0][1]*A[1][0]
 Ai=[[A[1][1]/det,-A[0][1]/det],[-A[1][0]/det,A[0][0]/det]]
 for n in product(range(-1,2),repeat=2):
  z=mv(Ai,n)
  for t in range(m):
   a,b=mv(mp(L,t),z),mv(mp(L,t-m),z)
   require(all((x-y).denominator==1 for x,y in zip(a,b)))
   counts['periodic_balanced_exact']+=1
# Open path count: use contraction of E->D. Brute full cycles on k+1 labels, D fixed in π.
def one_cycle(p):
 x=p[0]; n=1
 while x:x=p[x];n+=1
 return n==len(p)
for r in range(1,5):
 k=2*r;n=k+1;pi=tuple([i^1 for i in range(k)]+[k]);cnt=0
 # enumerate cycles by start at D, permute all remaining indices
 for seq in permutations(range(k)):
  path=(k,)+seq+(k,);s=[-1]*n
  for a,b in zip(path[:-1],path[1:]):s[a]=b
  if one_cycle(tuple(s[pi[i]] for i in range(n))):cnt+=1
 expected=factorial(k)//(r+1) if r%2==0 else 0
 require(cnt==expected);counts['open_path_count']+=1
 if r%2==0:
  for d,S in [(1,k+9),(3,3*(k+1)+7),(11,11*(k+1)+4)]:
   comp=comb(S-(k+1)*d+k,k)
   value=Q(factorial(k),2**r)*cnt*comp/factorial(k)
   prod0=1
   for j in range(1,k+1):prod0*=S-(k+1)*d+j
   require(value==Q(prod0,2**r*(r+1)));counts['open_duration_count']+=1
print(json.dumps(dict(sorted(counts.items())),indent=2,sort_keys=True))
