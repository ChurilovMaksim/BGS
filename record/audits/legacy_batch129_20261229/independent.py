"""Independent exact finite scattering/partition, folded bit and rank checks. No native gap proof."""
from fractions import Fraction as F
from itertools import product,combinations
from collections import Counter
from random import Random
import json
C=Counter()
def check(v,k):
 if not v:raise ArithmeticError(k)
 C[k]+=1
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mm(a,b):return [[dot(x,y) for y in zip(*b)]for x in a]
def tr(a):return list(map(list,zip(*a)))
def eye(n):return [[F(i==j)for j in range(n)]for i in range(n)]
def add(a,b):return [[x+y for x,y in zip(r,s)]for r,s in zip(a,b)]
def sub(a,b):return [[x-y for x,y in zip(r,s)]for r,s in zip(a,b)]
def inv(a):
 n=len(a);z=[list(row)+e for row,e in zip(a,eye(n))]
 for i in range(n):
  j=next(j for j in range(i,n) if z[j][i])
  z[i],z[j]=z[j],z[i];d=z[i][i];z[i]=[x/d for x in z[i]]
  for j in range(n):
   if j==i:continue
   d=z[j][i];z[j]=[x-d*y for x,y in zip(z[j],z[i])]
 return [row[n:]for row in z]
def refl(v):
 d=dot(v,v);n=len(v)
 return [[F(i==j)-2*F(v[i]*v[j],d)for j in range(n)]for i in range(n)]
def kron(a,b):return [[a[i][j]*b[k][l] for j,l in product(range(len(a[0])),range(len(b[0])))]for i,k in product(range(len(a)),range(len(b)))]
def powers(A,k):
 R=eye(len(A))
 for _ in range(k):R=mm(A,R)
 return R
def seqpart(seq):
 d={}
 for i,x in enumerate(seq):d.setdefault(x,[]).append(i)
 return tuple(tuple(v)for v in d.values())
def relink(A,B):
 return any(set(a)&set(b) and a!=b for a in A for b in B if len(a)>1 and len(b)>1)
def parts(n):
 if n==0:yield ();return
 for p in parts(n-1):
  for c in range(max(p,default=-1)+2):yield p+(c,)
rng=Random(19251926)
# Independent exact rational scattering with non-flat U. Full diagonal inverse
# with centered P-J/N, no irrational Helmert basis.
for n in [3,4,5]:
 U=mm(refl([rng.randrange(1,8) for i in range(n)]),refl([rng.randrange(1,8) for i in range(n)]))
 P=[[x*x for x in row]for row in U]
 R=[(i,j)for i,j in product(range(n),repeat=2)if i!=j]
 D=[[U[i][k]*U[j][l]for k,l in R]for i,j in R]
 B=[[U[a][k]*U[a][l]for k,l in R]for a in range(n)]
 A=[[P[i][j]-F(1,n)for j in range(n)]for i in range(n)]
 C0=[[U[i][a]*U[j][a]for a in range(n)]for i,j in R]
 Delta=mm(mm(C0,inv(sub(eye(n),A))),B)
 S=add(D,Delta)
 check(mm(S,tr(S))==eye(len(R)),"nonflat_static_unitary")
 p=max(x for row in P for x in row)
 for a,k in product(range(2),range(n)):
  idx=[i for i,x in enumerate(R)if x[a]==k]
  # exact diagonal gram for full endpoint slice before excluding own collision.
  for i,j in product(range(n),repeat=2):
   g=sum(U[k][i]*U[k][j]*U[l][i]*U[l][j]for l in range(n))
   check(g==(P[k][i]if i==j else 0),"endpoint_slice_gram")
  rowbound=max(sum(x*x for x in row)for row in Delta)
  colbound=max(sum(x*x for x in row)for row in tr(Delta))
  for i in range(len(R)):
   check(sum(S[i][j]**2 for j in idx)<=2*p+2*rowbound,"static_row_endpoint_cap")
   check(sum(S[j][i]**2 for j in idx)<=2*p+2*colbound,"static_col_endpoint_cap")
 if n>=4:
  V=kron(S,S); labels=[x+y for x,y in product(R,repeat=2)];E=[i for i,x in enumerate(labels)if len(set(x))==4];bad=set(range(len(labels)))-set(E)
  # Use exact 3-coordinate projection subsets to verify 2-forward birth-death
  # identity via both matrix product and trace defects, no commutativity needed.
  for _ in range(7):
   G=rng.sample(range(len(labels)),3)
   A0=[[V[i][j]for j in E]for i in G];B0=[[V[i][j]for j in G]for i in E]
   AA=mm(A0,tr(A0));BB=mm(tr(B0),B0)
   d1=sub(eye(len(G)),AA);d2=sub(eye(len(G)),BB)
   product_hs=sum(x*x for row in mm(B0,A0)for x in row)
   def T(x):return sum(x[i][i]for i in range(len(x)))
   check(product_hs==len(G)-T(d1)-T(d2)+T(mm(d1,d2)),"birth_death_hs_exact")
   check(T(mm(d1,d2))>=0,"positive_defect_trace")
# Hard-overlap classification independently all partitions 4 and 6 endpoints.
for n in [4,6]:
 ps=[seqpart(p)for p in parts(n)]
 for A,B in product(ps,repeat=2):
  if relink(A,B):
   f=any(len(a)>1 and set(b)&set(a) and set(b)-set(a)for a in A for b in B)
   r=any(len(b)>1 and set(a)&set(b) and set(a)-set(b)for a in A for b in B)
   check(f or r,"hard_switch_forward_or_adjoint")
  else:
   check(all(not(set(a)&set(b))or a==b for a in A for b in B if len(a)>1 and len(b)>1),"benign_disjoint_or_equal")
# Exact coherent bit path identity with arbitrary signed rational fixture
# (not native S) and unequal free seam lengths; trace fold orientation r=2,3.
labels=[(0,1),(1,2),(2,0)];dR=len(labels)
for r,d,seams in [(2,3,[0,2]),(2,3,[1,0]),(3,2,[0,1,2])]:
 S=[[F(rng.randrange(-3,4),4)for j in range(dR)]for i in range(dR)]
 # tensor transition matrix between folded ordered output coordinates
 xs=list(product(range(dR),repeat=r));n=len(xs)
 V=[[__import__('math').prod(S[x[a]][y[a]]for a in range(r))for y in xs]for x in xs]
 patterns=[seqpart(sum((labels[a]for a in x),()))for x in xs]
 B=[[V[i][j]if relink(patterns[j],patterns[i])else F(0)for j in range(n)]for i in range(n)]
 C0=sub(V,B)
 FF=[[__import__('math').prod(powers(S,seams[a])[x[a]][y[a]]for a in range(r))for y in xs]for x in xs]
 # R cyclic outputs rotate one step right -> next original block input.
 Rperm=[[F(x==(y[-1],)+y[:-1])for y in xs]for x in xs]
 m=r*d+sum(seams);direct=Counter()
 starts=[];k=0
 for j in range(r):starts.append(k);k+=d+seams[j]
 for word in product(range(dR),repeat=m):
  # vertices after each step; chronological output/input around cycle
  value=__import__('math').prod(S[word[t]][word[t-1]]for t in range(m))
  ps=[seqpart(sum((labels[word[t+h]]for t in starts),()))for h in range(d)]
  bits=tuple(int(relink(ps[h],ps[h+1]))for h in range(d-1))
  direct[bits]+=value
 for bits in product([0,1],repeat=d-1):
  A=V
  for b in bits:A=mm(B if b else C0,A)
  Z=mm(mm(Rperm,FF),A)
  check(sum(Z[i][i]for i in range(n))==direct[bits],"folded_bit_union_with_free_seams")
# Coordinate probability collision codimension bound exact for all distinct.
from math import prod
for n in range(4,51):
 for r in range(2,min(6,n//2)+1):
  D=(n*(n-1))**r;rank=prod(range(n-2*r+1,n+1));c=D-rank
  check(c*n<=2*r*(r-1)*D,"all_distinct_codim_exact")
  for d in range(0,max(1,n//(2*r*(r-1)))):
   if d+1<F(n,2*r*(r-1)):check(D-(d+1)*c>0,"survivor_dimension")
# Explicit nonnative countercontrol of projection insertion monotonicity:
# G rotations quarter-turn: G²=-I has full norm, but choose nilpotent G
# mapping e2->e1 and e1->0; an intermediate tilted projection boosts GPG vs G².
G=[[F(0),F(1)],[F(0),F(0)]];Q=[[F(1,2),F(1,2)],[F(1,2),F(1,2)]]
check(mm(G,G)==[[0,0],[0,0]] and mm(mm(G,Q),G)!=[[0,0],[0,0]],"inserted_projection_can_raise_product")
print(json.dumps(dict(sorted(C.items())),indent=2));print("PASS independent exact finite ingredients; no actual unmarked trace bound.")
