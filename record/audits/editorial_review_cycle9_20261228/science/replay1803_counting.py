#!/usr/bin/env python3
# Independent finite label-completion / subgroup-count sanity checks for TRACE1803.
from itertools import product,permutations
from collections import Counter,defaultdict
from math import comb,factorial

def inv(p):return tuple(p.index(i) for i in range(len(p)))
def comp(p,q):return tuple(p[q[i]] for i in range(len(p)))
def defect(a,b):return len(a)-sum((Counter(a)&Counter(b)).values())
def compatible(a,b):
 if Counter(a)!=Counter(b):return
 x,y=defaultdict(list),defaultdict(list)
 for i,c in enumerate(a):x[c].append(i)
 for i,c in enumerate(b):y[c].append(i)
 keys=sorted(x)
 for blocks in product(*(permutations(y[c]) for c in keys)):
  p=[None]*len(a)
  for c,dst in zip(keys,blocks):
   for i,j in zip(x[c],dst):p[i]=j
  yield tuple(p)
def completion(a,b,p,r):
 q=[None]*r;P=[];Q=set(range(r))
 for i in range(r):
  if p[i]<r:q[i]=p[i];Q.remove(p[i]);assert a[i]==b[p[i]]
  else:P.append(i)
 Q=sorted(Q);assert len(P)==len(Q);assert defect(tuple(a[i] for i in P),tuple(b[j] for j in Q))==defect(a[:r],b[:r])
 for c in sorted(set(a[:r])|set(b[:r])):
  I=[i for i in P if a[i]==c];J=[j for j in Q if b[j]==c]
  for i,j in zip(I,J):q[i]=j;P.remove(i);Q.remove(j)
 for i,j in zip(P,Q):assert a[i]!=b[j];q[i]=j
 assert sorted(q)==list(range(r));assert sum(a[i]!=b[q[i]] for i in range(r))==defect(a[:r],b[:r]);return tuple(q)
cases=matches=vanish=0
for r in range(1,4):
 for d in range(1,min(2,r)+1):
  R=r+d
  for alphabet in ([2,3] if R<=4 else [2]):
   tuples=list(product(range(alphabet),repeat=R))
   for a in tuples:
    for b in tuples:
     D=defect(a[:r],b[:r]);seen=Counter();cases+=1
     for p in compatible(a,b):
      assert d>=D;alpha=completion(a,b,p,r);seen[alpha]+=1;matches+=1
      padded=alpha+tuple(range(r,R));assert sum(i!=j for i,j in zip(p,padded))<=2*d
     if D>d:assert not seen;vanish+=1
     assert all(c<=sum(comb(r,j)*factorial(j+d) for j in range(d+1))<=R**(4*d) for c in seen.values())
print('Repetition/mismatch completion:',cases,'tuple pairs;',matches,'compatible cases;',vanish,'forced-zero cases PASS')
# All binary-row/column cell lists through k=5, checking subgroup LEFT-action fibres.
cases=pairs=0
for k in range(1,6):
 for cells in product(tuple(product(range(2),repeat=2)),repeat=k):
  a,b=zip(*cells);A=list(compatible(a,a));B=list(compatible(b,b));H=set(A)&set(B);nH=1
  for n in Counter(cells).values():nH*=factorial(n)
  assert nH==len(H)
  fibres=Counter(comp(inv(p),q) for p in A for q in B);pairs+=len(A)*len(B);cases+=1
  assert fibres[tuple(range(k))]==nH and all(v==nH for v in fibres.values())
print('Positive coordinate subgroup fibres:',cases,'cell lists;',pairs,'row-column pairs PASS')
print('Finite combinatorial tests only; no native analytic/moment or tail-law proof.')
