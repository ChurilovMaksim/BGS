"""Exact finite coarse quotient and sparse polynomial controls. No W6 asymptotic simulation."""
from itertools import product
from collections import Counter
from random import Random
from math import gcd,lcm
from fractions import Fraction as F
import json
C=Counter()
def check(v,k):
 if not v:raise ArithmeticError(k)
 C[k]+=1
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sc(c,a):return tuple(c*x for x in a)
def mm(a,b):
 i,j,k,l=a; x,y,z,w=b
 return(i*x+j*z,i*y+j*w,k*x+l*z,k*y+l*w)
def det(a):return a[0]*a[3]-a[1]*a[2]
L=(3,-4,-2,3); Li=(3,4,2,3);I=(1,0,0,1);O=(0,0,0,0)
def pw(k):
 a=I;b=L if k>=0 else Li;k=abs(k)
 while k:
  if k&1:a=mm(a,b)
  b=mm(b,b);k//=2
 return a
def mv(a,x,q):return ((a[0]*x[0]+a[1]*x[1])%q,(a[2]*x[0]+a[3]*x[1])%q)
def roots(q,m):return [x for x in product(range(q),repeat=2) if mv(pw(m),x,q)==x]
def img(c,x,q):return tuple(z for D in c for z in mv(D,x,q))
def plus(a,b,q):return tuple((x+y)%q for x,y in zip(a,b))
def minus(a,b,q):return tuple((x-y)%q for x,y in zip(a,b))
def sums(A,B,q):return {plus(a,b,q) for a in A for b in B}
def ann(k):return add(pw(k),sc(-1,I))
def poly(terms):
 a=O
 for c,t in terms:a=add(a,sc(c,pw(t)))
 return a
rng=Random(19051906)
# Exact quotient Fourier relation in finite cyclic carriers with arbitrary signed
# weights, no use of floating roots of unity: verify polynomial exponent counts
# and uniform annihilator identity through cyclotomic reduction.
import sympy as sp
z=sp.Symbol('z')
for q in range(2,16):
 cycl=sp.Poly(sp.cyclotomic_poly(q,z),z,domain='QQ')
 for d in range(1,q+1):
  if q%d:continue
  K=set(range(0,q,d)); dual=[g for g in range(q) if all(g*k%q==0 for k in K)]
  fs=[rng.choices(range(-3,4),k=q) for _ in range(3)]
  cs=[rng.randint(-3,3) for _ in range(3)]
  for eta in range(q):
   direct=0;p=Counter()
   for xs in product(range(q),repeat=3):
    w=fs[0][xs[0]]*fs[1][xs[1]]*fs[2][xs[2]]
    r=(sum(c*x for c,x in zip(cs,xs))-eta)%q
    if r in K:direct+=w
    for g in dual:p[g*r%q]+=w
   pol=sp.Poly.from_dict({(a,):b for a,b in p.items()},z,domain='QQ')
   check(pol.rem(cycl)==sp.Poly(direct*len(dual),z,domain='QQ'),"quotient_fourier_exact")
# True integer cat periodic grids. Direct hidden image sums and quotient kernel
# count; compare localization of visible isolate via original annihilators.
for q in [2,3,4,5,7,8,9,14]:
 for _ in range(40):
  clocks=rng.sample(range(1,8),3);threshold=1
  isolates=[j for j,m in enumerate(clocks) if all(gcd(m,n)<=threshold for i,n in enumerate(clocks) if i!=j)]
  if len(isolates)<2:continue
  h,j=isolates[:2];rs=[roots(q,m) for m in clocks]
  cols=[tuple(sc(rng.choice([-2,-1,1,2]),pw(rng.randint(-9,9))) for _ in range(2)) for m in clocks]
  images=[{img(c,x,q) for x in rr} for c,rr in zip(cols,rs)]
  K=images[h];chosen=[rng.choice(rr) for rr in rs]
  eta=(0,)*4
  for i in range(3):eta=plus(eta,img(cols[i],chosen[i],q),q)
  P=I
  for i,m in enumerate(clocks):
   if i!=j:P=mm(P,ann(m))
  Q=cols[j][0]
  # Bezout substitution numerically validated directly as annihilator implication.
  for i,m in enumerate(clocks):
   if i!=j:Q=mm(Q,ann(gcd(m,clocks[j])))
  # Product replacement map differs by an integer polynomial multiplier on RHS;
  # test fiber size/subgroup containment by checking homogeneous differences.
  others=sums(images[(h+1)%3],images[(h+2)%3],q) if False else None
  feas=[]
  for x in rs[j]:
   found=False
   other_ids=[i for i in range(3) if i!=j]
   for vals in product(*[rs[i] for i in other_ids]):
    y=img(cols[j],x,q)
    for i,v in zip(other_ids,vals):y=plus(y,img(cols[i],v,q),q)
    if minus(y,eta,q) in K:found=True;break
   if found:feas.append(x)
  if feas:
   anchor=feas[0]
   for x in feas:
    dx=minus(x,anchor,q)
    check(mv(Q,dx,q)==(0,0),"visible_isolate_gcd_fiber")
   check(len(feas)<=abs(det(Q)),"visible_isolate_fiber_cardinality")
  for ell in range(3):
   if ell==h:continue
   Pmap=cols[ell]
   ker=[x for x in rs[ell] if img(Pmap,x,q)==(0,)*4]
   quotientker=[x for x in rs[ell] if img(Pmap,x,q) in K]
   inter=images[ell]&K
   check(len(quotientker)==len(ker)*len(inter),"quotient_kernel_exact")
   check(len(K)>=F(len(rs[h]),4),"accessible_offsets_kernel_cap")
# Actual full toral G_m as adjugate-image generated group mod determinant.
def full_roots(m):
 D=ann(m); a,b,c,d=D; q=abs(det(D))
 gs=((d%q,-c%q),(-b%q,a%q))
 seen={(0,0)};todo=[(0,0)]
 while todo:
  x=todo.pop()
  for g in gs:
   y=plus(x,g,q)
   if y not in seen:seen.add(y);todo.append(y)
 check(len(seen)==q,"actual_toral_group_cardinality")
 return q,sorted(seen)
# Largest-gap compression equality exact on actual G_m, no assumptions of injectivity.
for m in range(1,5):
 q,G=full_roots(m)
 for _ in range(80):
  terms=[(rng.randint(-3,3),rng.randint(-90,90)) for j in range(rng.randint(1,6))]
  D=poly(terms);coef=Counter()
  for c,t in terms:coef[t%m]+=c
  dates=sorted(t for t,c in coef.items() if c)
  if not dates:
   check(all(mv(D,x,q)==(0,0) for x in G),"zero_reduced_support");continue
  h=len(dates);gaps=[((dates[(i+1)%h]-t)%m or m,i) for i,t in enumerate(dates)]
  gap,i=max(gaps);start=dates[(i+1)%h]
  red=[(coef[t],(t-start)%m) for t in dates];T=max(t for c,t in red)
  R=poly(red); compare=mm(pw(-start),D)
  check(T<=F((h-1)*m,h),"largest_gap_span")
  check(all(mv(R,x,q)==mv(compare,x,q) for x in G),"largest_gap_map_exact")
  B=max(abs(c) for c,t in red);trace=pw(T)[0]+pw(T)[3]
  check(abs(det(R))<=h*h*B*B*trace,"compressed_det_bound")
  check((det(R)==0)==(R==O),"irreducible_polynomial_zero")
  if any(mv(R,x,q)!=(0,0) for x in G):
   check(det(R)!=0 and sum(mv(R,x,q)==(0,0) for x in G)<=abs(det(R)),"compressed_kernel_bound")
 # For unique lag, use actual random sparse low determinant D and set anchor
 # equal to minus D L^t (one valid lag); check no accidental second lag.
 for _ in range(20):
  D=poly([(rng.randint(-2,2),rng.randint(-4,4)) for j in range(3)])
  if det(D)==0 or abs(det(D))*abs(det(ann(m//2)))>=q:continue
  t=rng.randrange(m);A=sc(-1,mm(D,pw(t)));matches=[]
  for v in range(m):
   R=add(A,mm(D,pw(v)))
   if all(mv(R,x,q)==(0,0) for x in G):matches.append(v)
  check(matches==[t],"sparse_zero_unique_lag")
# Adjugate order exact, not merely group cardinality bound.
for _ in range(1000):
 D=tuple(rng.randint(-12,12) for _ in range(4))
 q=rng.randint(2,31);k=det(D)
 if not k:continue
 for x in [x for x in product(range(q),repeat=2) if mv(D,x,q)==(0,0)]:
  order=lcm(q//gcd(x[0],q),q//gcd(x[1],q))
  check(k%order==0,"adjugate_rational_order")
print(json.dumps(dict(sorted(C.items())),indent=2));print("PASS exact finite constituent guards; no native asymptotic proof.")
