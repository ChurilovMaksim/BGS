#!/usr/bin/env python3
"""Independent exact finite controls of the leading-word and unsigned shadow arguments."""
import sys
if not __debug__ or sys.flags.optimize: raise SystemExit('refuses optimized verifier')
import itertools as I, math, json, random
from fractions import Fraction as F
from collections import Counter
R=random.Random(80101234);C=Counter()
def req(v,name):
 if not v: raise ArithmeticError(name)
 C[name]+=1
def parity(p): return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
def det(A):
 k=len(A)
 return sum(parity(p)*math.prod(A[i][p[i]] for i in range(k)) for p in I.permutations(range(k)))
def indep(rows,k):
 r=len(rows)
 return r<=k and any(det([[x[j] for j in col] for x in rows]) for col in I.combinations(range(k),r))
def greedy(rows,order,k):
 out=[]
 for i in order:
  if indep([rows[j] for j in out+[i]],k): out.append(i)
  if len(out)==k:return out
 return out
def coeff_mul(f,g):
 out=Counter()
 for a,x in f.items():
  for b,y in g.items():out[a+b]+=x*y
 return {a:x for a,x in out.items() if x}
for n in [3,4,5]:
 base=[0,1,4,10,18][:n]
 for k in range(1,min(n,4)):
  for sample in range(13):
   slopes=R.sample(base,n)
   dates=sorted(R.sample([1,2,3,4,7,9,11],k+1))
   m=len(dates)
   while True:
    B=[[R.choice([-1,0,0,1,2]) for _ in range(k)] for i in range(n)]
    edges=[(i,j) for i in range(n) for j in range(n) if i!=j]
    L=[[B[i][h]-B[j][h] for h in range(k)] for i,j in edges]
    ws=[slopes[i]-slopes[j] for i,j in edges]
    eg=greedy(L,sorted(range(len(L)),key=lambda i:-ws[i]),k)
    if len(eg)==k: break
   while True:
    D=[[R.choice([-2,-1,0,0,1,2]) for _ in range(m)] for j in range(k)]
    cols=list(zip(*D)); hg=greedy(cols,range(m-1,-1,-1),k)
    if len(hg)==k: break
   req(all(ws[j]>0 for j in eg),'greedy_positive_edge_basis')
   A=[[Counter() for v in range(k)] for u in range(k)]
   for u,v in I.product(range(k),repeat=2):
    for t,dt in enumerate(dates):
     for e in range(len(edges)):
      A[u][v][dt*ws[e]]+=D[u][t]*dt*L[e][v]
    A[u][v]={d:c for d,c in A[u][v].items() if c}
   # Direct determinant in Laurent-polynomial ring, independent of edge/date Cauchy--Binet summation.
   polynomial=Counter()
   for perm in I.permutations(range(k)):
    term={0:parity(perm)}
    for u,v in enumerate(perm): term=coeff_mul(term,A[u][v])
    polynomial.update(term)
   terms={d:v for d,v in polynomial.items() if v}
   exp=sum(dates[h]*ws[e] for h,e in zip(hg,eg))
   expected=det([[D[r][h] for h in hg] for r in range(k)])*det([L[e] for e in eg])*math.prod(dates[h] for h in hg)
   req(max(terms)==exp and terms[exp]==expected!=0,'direct_Laurent_determinant_top_coefficient')
   for rb in I.combinations(range(len(edges)),k):
    if not det([L[e] for e in rb]):continue
    sd=sorted([ws[e] for e in rb],reverse=True)
    req(all(a>=b for a,b in zip([ws[e] for e in eg],sd)),'alternative_edge_basis_prefix_dominance')

# Exact rational unit circle, complex arithmetic as (real,imag); includes negative phases.
def zmul(z,v):return z[0]*v[0]-z[1]*v[1],z[0]*v[1]+z[1]*v[0]
def zpow(z,k):
 out=(F(1),F(0))
 for _ in range(k):out=zmul(out,z)
 return out
def zst(t):return (1-t*t)/(1+t*t),2*t/(1+t*t)
def complete(g,n):
 a=[F(1)]+[F(0)]*n
 for x in g:
  for j in range(1,n+1):a[j]+=x*a[j-1]
 return a
def polycoef(roots):
 a=[F(1)]
 for x in roots:a=[a[0]]+[a[j]-x*a[j-1] for j in range(1,len(a))]+[-x*a[-1]]
 return a
def solve(a,y):
 n=len(a);mat=[x[:]+[c] for x,c in zip(a,y)]
 for i in range(n):
  j=next(j for j in range(i,n) if mat[j][i]);mat[i],mat[j]=mat[j],mat[i]
  d=mat[i][i];mat[i]=[x/d for x in mat[i]]
  for j in range(n):
   if j!=i:
    t=mat[j][i];mat[j]=[x-t*z for x,z in zip(mat[j],mat[i])]
 return [x[-1] for x in mat]
for n in [3,4,5]:
 for case in range(6):
  params=R.sample([F(j,11) for j in range(-9,12)],n)
  for m in [1,2,3,5]:
   z=[zpow(zst(t),m) for t in params]; p=(sum(x[0] for x in z),sum(x[1] for x in z))
   ray=[zmul(x,(p[0],-p[1])) for x in z];co=[x[0] for x in ray];g=[-2*m*x[1] for x in ray]
   if 0 in g or len(set(map(abs,g)))<n or any(sum(g[i] for i in ids)==0 for j in range(1,n) for ids in I.combinations(range(n),j)) or any(sum(co[i] for i in ids)==0 for j in range(1,n+1) for ids in I.combinations(range(n),j)): C['excluded_nonnative_degeneracies']+=1; continue
   d=n//2;hs=complete(g,2*(n+d));even=hs[::2];den=polycoef([x*x for x in g]);num=polycoef(g)[::2]
   # Pade recovery from exactly the stated number and no additional observations.
   A=[[even[l-i] if l>=i else F(0) for i in range(1,n+1)] for l in range(d+1,d+n+1)]
   out=[F(1)]+solve(A,[-even[l] for l in range(d+1,d+n+1)])
   req(out==den,'recover_full_even_shadow_denominator')
   req(all(sum(den[i]*even[l-i] for i in range(min(l,n)+1))==(num[l] if l<=d else 0) for l in range(n+d+1)),'even_shadow_complete_moment_identity')
   signs=list(I.product([-1,1],repeat=n)); good=[s for s in signs if sum(t*abs(x) for t,x in zip(s,g))==0]; real=[s for s in signs if sum(t*abs(x) for t,x in zip(s,co))==p[0]**2+p[1]**2]
   req(len(good)==2 and len(real)==1,'two_separate_true_sign_completions')
# Cancelled poles guard: exact opposite paired knots collapse to fewer than N factors.
g=[-3,3,-7,7];d=polycoef(g)[::2];q=polycoef([x*x for x in g]);req(len(set(map(abs,g)))<4 and d[0]==q[0]==1,'opposite_pair_negative_guard')
# Global scalar ambiguity check and finite root matching, not using logarithms.
def canon(z,L):
 z=tuple(z)
 return min(tuple(sorted((s*(v-base))%L for v in z)) for s in [-1,1] for base in z)
def norots(z,L):
 y=tuple(sorted(z));same=[]
 for s in [-1,1]:
  for h in range(L):
   if tuple(sorted((s*v+h)%L for v in z))==y:same.append((s,h))
 return same==[(1,0)]
for L,m,h in [(385,5,7),(385,7,5),(132,6,4),(420,4,6),(385,10,5)]:
 for n in [3,4]:
  ncase=0
  for _ in range(80):
   z=sorted(R.sample(range(L),n)); at=[(v*m*h)%L for v in z]
   if len(set(at))<n or not norots(at,L):continue
   ncase+=1; d=math.gcd(m,h);expected=canon([v*d%L for v in z],L); base2=canon([v*h%L for v in z],L)
   for sign in [-1,1]:
    for ref in z:
     # Normalize candidate labels so a chosen true-root child is at zero.
     other=[v for v in z if v!=ref]; sub=[[t for t in range(L) if m*t%L==sign*m*(v-ref)%L] for v in other]
     for choice in I.product(*sub):
      zz=[0,*choice];C['all_primary_lifts_tested']+=1
      if canon([v*h%L for v in zz],L)!=base2:continue
      req(canon([v*d%L for v in zz],L)==expected,'surviving_two_clock_global_lifts')
   if ncase==2:break
  req(ncase>=1,'cyclic_gcd_model_covered')
print(json.dumps({'status':'PASS','arithmetic':'exact Laurent integer coefficients, rational unit circle, cyclic finite torsion controls','counts':dict(sorted(C.items()))},indent=2,sort_keys=True))
