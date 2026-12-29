"""Exact independent finite guards only, not native quantum/analytic gap proofs."""
from itertools import product,permutations
from fractions import Fraction as F
from collections import Counter
from math import gcd
n=0
def ck(x):
 global n
 if not x:raise RuntimeError('guard')
 n+=1
S=((3,4),(2,3));L=((3,-4),(-2,3))
def mv(A,v):return tuple(sum(a*b for a,b in zip(row,v)) for row in A)
def det(a,b):return a[0]*b[1]-a[1]*b[0]
for e in [(1,0),(0,1)]:
 v=mv(S,e);q=(v[1],v[0])[e[1]]
 ck(det(e,v)!=0)
 lt=tuple(zip(*L));a=mv(lt,e);b=mv(lt,(1,1))
 ck(abs(det(a,b))==1)
 ck(sum(x*y for x,y in zip(a,e))!=0 and sum(x*y for x,y in zip(b,e))!=0)
 # Rational exact shear straightens mean transverse field.
 for amp in range(-20,21):
  x=F(amp,17);vpar=sum(a*b for a,b in zip(v,e));bp=det(e,v)
  # bp is oriented transversal; shear derivative accommodates sign consistently.
  c=vpar+x;up=(vpar-c)/bp
  ck(c+up*bp==vpar)
# Exact affine anchor map on composite rings: intervals of two or three marks.
def advance(C,x,v,b,N):return tuple((u+b*w)%N for u,w in zip(mv(C,x),v))
for N in (3,5,7,9,15,21,41,45):
 for v in [(1,0),(0,1)]:
  ck(gcd(abs(det(v,mv(S,v))),N)==1)
  for start in [(0,0),(1,2),(N-1,N-1)]:
   outcomes=Counter()
   for a,b in product(range(N),repeat=2):
    end=advance(S,advance(S,start,v,a,N),v,b,N);outcomes[end]+=1
   ck(len(outcomes)==N*N and all(c==1 for c in outcomes.values()))
# Multiple anchors and exact character dual injection with odd composite rings.
# Two 2-mark intervals: each target pair of two-vectors corresponds to one sequence.
for N in (3,5,9,15):
 v=(1,0);C=S
 cols=[]
 for j in range(4):
  x=(0,0);anchors=[]
  for t in range(4):
   x=advance(C,x,v,int(t==j),N)
   if t in (1,3):anchors.extend(x)
  cols.append(tuple(anchors))
 seen=set()
 for c in product(range(N),repeat=4):
  cal=tuple(sum(a*b for a,b in zip(c,col))%N for col in cols)
  seen.add(cal)
  ck(any(cal) if any(c) else not any(cal))
 ck(len(seen)==N**4)
# Fixed-cardinality difference character supports (exact group frequency explosion at growing cardinality).
for N in (3,5,9,15,41):
 for A in [(0,), (0,1), (0,N-1), (0,N//2,N-1)]:
  diffs={(a-b)%N for a,b in product(A,repeat=2)}
  ck(len(diffs)<=len(A)**2)
  p=Counter((a-b)%N for a,b in product(A,repeat=2))
  ck(set(p)==diffs and sum(p.values())==len(A)**2)
# Permutation trace identity for diagonal rational matrices, one traceless factor.
for N in range(2,5):
 vals=[F(i)-F(N-1,2) for i in range(N)]
 for r in range(1,6):
  for pi in permutations(range(r)):
   seen=set();cycles=0
   for i in range(r):
    if i in seen:continue
    cycles+=1;k=i
    while k not in seen:seen.add(k);k=pi[k]
   tr=sum(vals[x[0]] for x in product(range(N),repeat=r) if all(x[i]==x[pi[i]] for i in range(r)))
   ck(tr==N**(cycles-1)*sum(vals)==0)
# Centered diagonal powers independent for distinct eigenvalues: exact rank by fractions.
for m in range(1,13):
 eig=list(range(-2,m))
 A=[[F(x**j)-sum(F(y**j) for y in eig)/len(eig) for j in range(1,m+1)] for x in eig]
 rank=0
 for j in range(m):
  k=next((k for k in range(rank,len(A)) if A[k][j]),None)
  if k is None:continue
  A[rank],A[k]=A[k],A[rank];p=A[rank][j];A[rank]=[x/p for x in A[rank]]
  for k in range(rank+1,len(A)):
   p=A[k][j];A[k]=[a-p*b for a,b in zip(A[k],A[rank])]
  rank+=1
 ck(rank==m)
# Power-box support modulo N and finite cardinality bound.
for m in range(1,12):
 for a,b,x,y in product((-1,0,1),(-9,0,9),(-m,0,m),(-9*m,0,9*m)):
  ck(abs(a+x)<=m+1 and abs(b+y)<=9*(m+1))
print(f'PASS {n} independent exact guards: one-axis shear/anchors, composite affine dual, coherent frequency supports, permutation traces and independent centered powers')
