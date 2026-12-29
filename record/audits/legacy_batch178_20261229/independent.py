"""Exact independent finite guards: composite character image, zero constraints, ordered lamp free reduction."""
from itertools import product
from collections import Counter
from fractions import Fraction as F
from math import gcd,prod
n=0
def ck(x):
 global n
 if not x:raise RuntimeError('guard')
 n+=1
# Composite abelian groups (Z/a)x(Z/b), coefficient distributions.
for a,b in [(2,4),(3,6),(4,6),(5,10),(6,8)]:
 for u,v in product(range(-4,5),repeat=2):
  if u==v==0:continue
  d=gcd(u,v)
  for m in (a,b):
   C=Counter((u*x+v*y)%m for x,y in product(range(m),repeat=2))
   target={d*x%m for x in range(m)}
   ck(set(C)==target and len(set(C.values()))==1)
   ck(len(target)*gcd(m,d)==m)
  # Independent exact coset-class energy from orthogonality; full subgroup index d-torsion <= d^2.
  H=[(i,j) for i,j in product(range(a),range(b)) if d*i%a==d*j%b==0]
  ck(len(H)<=d*d)
  f={(i,j):F(((i+2*j)%5)-2,3) for i,j in product(range(a),range(b))}
  seen=set(); vals=[]
  for x in f:
   if x in seen:continue
   coset={((x[0]+h[0])%a,(x[1]+h[1])%b) for h in H}
   seen|=coset;vals.append(sum(f[y] for y in coset)**2)
  ck(sum(vals)<=len(H)*sum(v*v for v in f.values()))
# Zero block constraints with nonzero block count: direct reconstruction by pivots.
for k in range(3,7):
 # every split into consecutive blocks; coordinate permutations immaterial.
 for cuts in product((0,1),repeat=k-1):
  blocks=[[0]]
  for i,c in enumerate(cuts,1):
   if c:blocks.append([])
   blocks[-1].append(i)
  for zero in product((0,1),repeat=len(blocks)):
   if all(zero):continue
   piv=[b[0] for b,z in zip(blocks,zero) if z];piv.append(next(b[0] for b,z in zip(blocks,zero) if not z))
   other=[i for i in range(k) if i not in piv]
   # sample the retained free variables, reconstruct pivots uniquely.
   for free in product((-1,0,1),repeat=len(other)):
    x=[0]*k
    for i,val in zip(other,free):x[i]=val
    for b,z in zip(blocks,zero):
     if z:x[b[0]]=-sum(x[i] for i in b[1:])
    x[piv[-1]]=-sum(x)
    ck(sum(x)==0 and all(sum(x[i] for i in b)==0 for b,z in zip(blocks,zero) if z))
# Monotone causal heights. In all-zero-lamp words there is no freely nontrivial residue.
def red(word):
 st=[]
 for sym,e in word:
  for _ in range(abs(e)):
   x=(sym,1 if e>0 else -1)
   if st and st[-1]==(sym,-x[1]):st.pop()
   else:st.append(x)
 return st
zero=0
for p,q in product(range(1,5),repeat=2):
 for up in product(range(3),repeat=p-1):
  for down in product(range(-2,1),repeat=q-1):
   for center in range(-3,4):
    w=[('m',0)];h=0; lamp=Counter()
    for i in range(p):
     w.append(('q',1));lamp[h]+=1
     if i<p-1:h+=up[i];w.append(('m',up[i]))
    h+=center;w.append(('m',center))
    for i in range(q):
     w.append(('q',-1));lamp[h]-=1
     if i<q-1:h+=down[i];w.append(('m',down[i]))
    w.append(('m',-h))
    if all(v==0 for v in lamp.values()):
     ck(not red(w));zero+=1
    elif not red(w):raise RuntimeError('free identity with nonzero lamp')
ck(zero>0)
# Nonordered commutator has zero lamp count but nontrivial free word.
w=[('q',1),('m',1),('q',1),('m',-1),('q',-1),('m',1),('q',-1),('m',-1)]
ck(bool(red(w)))
h=0;cc=Counter()
for s,e in w:
 if s=='m':h+=e
 else:cc[h]+=e
ck(h==0 and all(v==0 for v in cc.values()))
# Ward arithmetic from real/imaginary resolvent coordinates.
for v,E,eta in product(range(-8,9),range(-8,9),[F(1,10),F(1,2),F(1),F(5)]):
 den=(v-E)**2+(1+eta)**2
 T2=((v-E)**2+(1-eta)**2)/den
 ck(1-T2==4*eta/den)
 ck(0<=T2<1)
# Diagonal Lorentzian integration lower bound and denominator clearing.
for eta in [F(1,10),F(1,100),F(1,1000)]:
 for j in range(-100,101):
  d=eta*F(j,100);ck(eta**3/(d*d+eta*eta)**2>=1/(4*eta))
# Exact nonprimitive k negative: full dual uniformity fails.
ck(len({2*x%8 for x in range(8)})==4)
print(f'PASS {n} independent exact controls, {zero} all-zero causal-lamp reductions; no native trace limit tested')
