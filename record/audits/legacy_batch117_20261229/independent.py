#!/usr/bin/env python3
"""Exact independent finite network, gcd, orbit fusion and support checks."""
from fractions import Fraction as Q
from itertools import product,combinations
from collections import Counter,deque
from math import gcd, factorial
import random,json
R=random.Random(18971898);C=Counter()
def ck(t,k):
 if not t:raise ArithmeticError(k)
 C[k]+=1
def z(a,b=0):return (Q(a),Q(b))
def a(x,y):return (x[0]+y[0],x[1]+y[1])
def m(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def sm(xs):
 v=z(0)
 for x in xs:v=a(v,x)
 return v
def norm(x):return x[0]**2+x[1]**2
def scale(x,c):return (x[0]*c,x[1]*c)
roots=[z(1),z(0,1),z(-1),z(0,-1)]
def ft(f,c):return sm(m(v,roots[-c*k%4]) for k,v in f.items())
def prodv(xs):
 v=z(1)
 for x in xs:v=m(v,x)
 return v
# Four-element carrier, genuinely different subgroups per slot; exact two-basis/star transform.
sub=[[0],[0,2],[0,1,2,3]]
matrices=[[(1,0),(1,0),(0,1),(0,1),(-1,-1),(-1,-1)],
          [(1,0),(0,1),(1,1),(1,0),(0,-1),(-1,-1)]]
for _ in range(70):
 mat=R.choice(matrices);fs=[{x:z(R.randint(-3,3),R.randint(-3,3)) for x in R.choice(sub)} for j in range(6)]
 eta=(R.randrange(4),R.randrange(4));direct=z(0)
 for xs in product(*[list(f) for f in fs]):
  if tuple(sum(c[q]*x for c,x in zip(mat,xs))%4 for q in range(2))==eta:
   direct=a(direct,prodv(f[x] for f,x in zip(fs,xs)))
 dual=z(0)
 for g in product(range(4),repeat=2):
  phase=roots[sum(g[i]*eta[i] for i in range(2))%4]
  dual=a(dual,m(phase,prodv(ft(f,sum(g[i]*c[i] for i in range(2))%4) for f,c in zip(fs,mat))))
 ck(direct==scale(dual,Q(1,16)),'heterogeneous toral two-basis raw identity')
 # Compare all available disjoint 2-column unimodular bases.
 Bs=[set(b) for b in combinations(range(6),2) if abs(mat[b[0]][0]*mat[b[1]][1]-mat[b[0]][1]*mat[b[1]][0])==1]
 for B in Bs:
  for D in Bs:
   if B&D:continue
   # L2 energies for basis factors (not square roots); squared sup for others.
   p=Q(1)
   for j,f in enumerate(fs):
    p*=sum(norm(v) for v in f.values()) if j in B|D else max(norm(ft(f,c)) for c in range(4))
   ck(norm(direct)<=p,'exact squared two-basis bound')
# Finite image index cannot grow under projection.
for p in (3,5,7):
 for _ in range(100):
  mat=[[R.randrange(p) for _ in range(3)] for j in range(2)]
  image={tuple(sum(mat[j][i]*x[j] for j in range(2))%p for i in range(3)) for x in product(range(p),repeat=2)}
  idx=p**3//len(image)
  for subset in [(0,),(1,2),(0,2),(0,1,2)]:
   pr={tuple(x[j] for j in subset) for x in image}
   ck(p**len(subset)//len(pr)<=idx,'partial image index')
# Star omitted-coordinate map explicit bijection, including last effective character.
for r in range(2,6):
 for omitted in range(r):
  seen=set()
  for chi in product(range(4),repeat=r-1):
   g=(*chi,(-sum(chi))%4)
   seen.add(tuple(g[j] for j in range(r) if j!=omitted))
  ck(len(seen)==4**(r-1),'any omitted effective star coordinate bijective')
# Exact 2x2 matrix arithmetic and native finite toral kernels via adjugate lattice generators.
I=((1,0),(0,1));L=((3,-4),(-2,3));Li=((3,4),(2,3))
def mm(A,B):return tuple(tuple(sum(A[i][j]*B[j][k] for j in range(2)) for k in range(2)) for i in range(2))
def ma(A,B):return tuple(tuple(A[i][j]+B[i][j] for j in range(2)) for i in range(2))
def mc(A,c):return tuple(tuple(c*x for x in row) for row in A)
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def mv(A,x,d):return tuple(sum(A[i][j]*x[j] for j in range(2))%d for i in range(2))
def powL(n):
 A=I;B=L if n>=0 else Li
 for _ in range(abs(n)):A=mm(A,B)
 return A
def tor(m):
 A=ma(powL(m),mc(I,-1));d=abs(det(A));assert d>0
 # inverse columns modulo denominator (overall determinant sign irrelevant for subgroup)
 g=[(A[1][1]%d,-A[1][0]%d),(-A[0][1]%d,A[0][0]%d)]
 seen={(0,0)};q=deque(seen)
 while q:
  x=q.popleft()
  for v in g:
   y=((x[0]+v[0])%d,(x[1]+v[1])%d)
   if y not in seen:seen.add(y);q.append(y)
 ck(len(seen)==d and all(mv(A,x,d)==(0,0) for x in seen),'actual native toral kernel generation')
 return d,sorted(seen)
Gs={m:tor(m) for m in range(1,6)}
for m,(d,rootsm) in Gs.items():
 for t in range(1,m):
  ds=t if t<=m//2 else t-m
  for aa,bb in product(range(-3,4),repeat=2):
   if aa==bb==0:continue
   T=ma(mc(I,aa),mc(powL(ds),bb));raw=ma(mc(I,aa),mc(powL(t),bb))
   ck(det(T)!=0,'nonzero shortest-lag pair determinant')
   # Actual periodic carrier detects equality of the two representatives.
   ker=0
   for x in rootsm:
    ck(mv(T,x,d)==mv(raw,x,d),'shortest-lag map equality')
    if mv(T,x,d)==(0,0):ker+=1
   ck(ker<=abs(det(T)),'fused pair kernel determinant bound')
 for _ in range(25):
  h=R.randint(1,min(m,5))
  dates=sorted(R.sample(range(m),h));coef=[R.choice([-3,-2,-1,1,2,3]) for _ in dates]
  gaps=[(dates[(j+1)%h]-dates[j])%m if h>1 else m for j in range(h)]
  j=max(range(h),key=gaps.__getitem__);start=dates[(j+1)%h];red=[(x-start)%m for x in dates]
  T=((0,0),(0,0));Raw=((0,0),(0,0))
  for k,c in zip(dates,coef):Raw=ma(Raw,mc(powL(k),c))
  for k,c in zip(red,coef):T=ma(T,mc(powL(k),c))
  ck(max(red)<=Q(h-1,h)*m,'largest gap interval')
  ck(det(T)!=0 or T==((0,0),(0,0)),'quadratic irreducible polynomial zero matrix')
  ker=0
  for x in rootsm:
   ck(mv(T,x,d)==mv(mm(powL(-start),Raw),x,d),'compressed map agreement')
   if mv(T,x,d)==(0,0):ker+=1
  if det(T)!=0:ck(ker<=abs(det(T)),'compressed kernel determinant upper')
# Finite Möbius partitions: verify all coincidence equality patterns on small true cycles.
def parts(seq):
 if not seq:yield [];return
 a0,*tail=seq
 for p in parts(tail):
  yield [[a0]]+[b[:] for b in p]
  for i in range(len(p)):
   q=[b[:] for b in p];q[i].append(a0);yield q
P=list(parts(list(range(4))))
for v in product(range(4),repeat=4):
 total=0
 for p in P:
  if all(len({v[j] for j in B})==1 for B in p):
   mu=1
   for B in p:mu*=(-1)**(len(B)-1)*factorial(len(B)-1)
   total+=mu
 ck(total==int(len(set(v))==4),'full partition Mobius distinct indicator')
# Actual low-order root minimum periods and unique reroot; nonprimitive negative.
for m,(d,rootsm) in Gs.items():
 for x in rootsm:
  orb={mv(powL(t),x,d) for t in range(m)}
  if len(orb)==m:
   ck(all(sum(mv(powL(t),x,d)==y for t in range(m))==1 for y in orb),'primitive exact unique reroot lag')
  elif m>1:ck(len(orb)<m,'nonprimitive reroot not unique negative')
# integer normalization exponents for every partial-basis/paired case.
for s in range(2,31):
 for r in range(1,s//2+1):
  for p in range(s//2+1):
   u=s-2*p;g=max(0,2*r-2*p)
   ck(u>=g and u//2-p-g<=s//2-2*r,'collapsed diagonal exponent')
print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':dict(C),'scope':'exact finite network and native toral kernels, not full unmarked asymptotic proof'},sort_keys=True))
