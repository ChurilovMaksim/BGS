#!/usr/bin/env python3
from fractions import Fraction as Q
from itertools import product,combinations
from collections import Counter
from math import gcd,isqrt
import random,json
R=random.Random(19071908);C=Counter()
def ck(ok,k):
 if not ok:raise ArithmeticError(k)
 C[k]+=1
def z(a,b=0):return Q(a),Q(b)
def mul(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def con(x):return x[0],-x[1]
def ns(x):return x[0]**2+x[1]**2
def power(x,b):
 r=z(1)
 for _ in range(b):r=mul(r,x)
 return r
def scale(x,a):return x[0]*a,x[1]*a
def circle(t):return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def sym(x,y):return x[0]*y[1]-x[1]*y[0]
def transform(a,b,k):
 return (3*a-4*b,-2*a+3*b) if k==1 else (17*a-24*b,-12*a+17*b)
w=(-4,3);w2=(-24,17)
labels=list(product(range(-1,2),range(-9,10)))
for b in (1,2,7):
 s=-4*b
 ck([x for x in labels if transform(*x,1)[0]==s]==[(0,b)],'literal backward position selector')
 ck(not [x for x in labels if transform(*x,2)[0]==s],'literal backward double stripe exclusion')
 ck(sym(w2,(-4*b,3*b))==-4*b,'literal position multiplier')
ck([x for x in labels if transform(*x,1)[0]==7]==[(1,-1)],'mixed selector first')
ck([x for x in labels if transform(*x,2)[0]==7]==[(-1,-1)],'mixed selector second')
k=(7,-5);ck(transform(1,-1,1)==k and transform(-1,-1,2)==k,'mixed common backward hop')
ck(sym(w,k)==-1 and sym(w2,k)==1,'mixed multipliers')
ck(tuple(5*w[j]+3*k[j] for j in range(2))==(1,0) and tuple(7*w[j]+4*k[j] for j in range(2))==(0,1),'short primitive word')
z0=z(Q(99,101),Q(-20,101));r={1:con(z0),2:z(-1),7:z(1)}
ck(power(z0,7)==z(Q(18712692999099,107213535210701),Q(-105567879836140,107213535210701)),'exact seventh phase')
ck(2*power(z0,7)[0]<1,'seventh phase positive separation')
ck(4*(Q(11,4)**4+Q(11,4)**20)<3*10**9,'uniform weighted kick strip')
ck(2*Q(22,7)*398*500*3*10**9<10**17,'nested derivative bound')
C0=10**17;t=Q(1,10**24)
ck(2*C0*C0*t*t<Q(1,10**13) and 4*C0+100*C0*C0*t<10**19,'uniform divided inverse budget')
# Exact sampled rational unit-circle position tests including near-degenerate case.
for _ in range(4000):
 x,y,u=[circle(Q(R.randint(-40,40),R.randint(1,41))) for i in range(3)];xp=mul(x,u);yp=mul(mul(x,y),con(xp))
 H=[ns(sub(add(power(x,b),mul(r[b],power(y,b))),add(power(xp,b),mul(r[b],power(yp,b))))) for b in (1,2,7)]
 ck(ns(sub(x,xp))<=10000*max(H),'matched position separation')
 yy=circle(Q(R.randint(-30,30),R.randint(1,31)))
 H2=[ns(sub(add(power(x,b),mul(r[b],power(y,b))),add(power(xp,b),mul(r[b],power(yy,b))))) for b in (1,2,7)]
 dd=ns(sub(mul(x,y),mul(xp,yy)))
 # Sum of squares lower bounds the square of 100 sqrt(Hmax)+701 sqrt(dd).
 ck(max(ns(sub(x,xp)),ns(sub(y,yy)))<=10000*max(H2)+701**2*dd,'robust unmatched position guard')
# Exact primitive Fourier support: each nonzero label produces a nontrivial commutator.
for N in (3,5,7,9,11):
 for v in product(range(N),repeat=4):
  if any(v):ck(any(x%N for x in (v[1],-v[0],v[3],-v[2])),'primitive Poincare detects every nonzero tensor label')
ck(Q(1,10**182)/16>Q(1,10**200),'two-step norm loss conservative constant')
# Z4^2 quotient inversion and conditional extension fibres, exact Gaussian arithmetic
G=list(product(range(4),repeat=2));zero=(0,0)
def ga(x,y):return tuple((u+v)%4 for u,v in zip(x,y))
def gs(x,k):return tuple(u*k%4 for u in x)
def dot(x,y):return sum(u*v for u,v in zip(x,y))%4
def span(gens):
 a={zero}
 for g in gens:a={ga(x,gs(g,k)) for x in a for k in range(4)}
 return a
def ann(S):return [g for g in G if all(dot(g,x)==0 for x in S)]
def sm(xs):
 v=z(0)
 for x in xs:v=add(v,x)
 return v
root=[z(1),z(0,1),z(-1),z(0,-1)]
for _ in range(250):
 K0=span([gs(R.choice(G),2) for _ in range(2)]);cols=[R.choice(G) for i in range(3)]
 hidden=R.randrange(3);K=span([*K0,cols[hidden]])
 eta=R.choice(G);offset={ga(eta,k) for k in K}
 f=[[z(R.randint(-2,2),R.randint(-2,2)) for x in range(4)] for j in range(3)]
 direct=z(0)
 for xs in product(range(4),repeat=3):
  v=zero;w=z(1)
  for col,x,row in zip(cols,xs,f):v=ga(v,gs(col,x));w=mul(w,row[x])
  if v in offset:direct=add(direct,w)
 dual=z(0);H=ann(K)
 for chi in H:
  w=root[dot(chi,eta)]
  for col,row in zip(cols,f):w=mul(w,sm(mul(y,root[-x*dot(chi,col)%4]) for x,y in enumerate(row)))
  dual=add(dual,w)
 ck(direct==scale(dual,Q(1,len(H))),'exact quotient probability inversion')
 # Quotient kernel identity and exponent-torsion bound.
 for col in cols:
  im=span([col]);ker=sum(gs(col,x)==zero for x in range(4));qker=sum(gs(col,x) in K for x in range(4))
  ck(qker==ker*len(K&im),'quotient fibre kernel identity')
 ck(len(K0)<=2**2,'R-torsion cardinal')
 # Uniform conditional extension onto actual pullback subgroup.
 B=span([cols[0],*K0])
 H0=ann(K0);groups={}
 for chi in H0:
  key=tuple(dot(chi,b) for b in sorted(B))
  groups.setdefault(key,[]).append(chi)
 col=cols[2];Kj=[x for x in range(4) if gs(col,x) in B]
 for k,vs in groups.items():
  freq=Counter(dot(chi,col) for chi in vs);a=next(iter(freq))
  support={i for i in range(4) if all((i-a)*x%4==0 for x in Kj)}
  ck(set(freq)==support and len(set(freq.values()))==1,'actual quotient conditional pullback full uniform fibre')
 # Coset intersection with residual carrier, subgroup exponent preserved.
 Hs=span([cols[0]])
 inter=offset&Hs
 if inter:
  p=next(iter(inter));ck(inter=={ga(p,x) for x in K&Hs},'residual coset intersection')
 # Hidden image accessibility exact, conditional on feasible visible assignment.
 v=zero
 for col,x in zip(cols,[R.randrange(4) for _ in cols]):v=ga(v,gs(col,x))
 ck(all(ga(v,gs(cols[hidden],t)) in {ga(v,k) for k in K} for t in range(4)),'hidden image feasible coset')
# Fine gcd spanning forest encoding, one integer clock and reduced ratio per edge.
for s in range(2,6):
 enc=set()
 for v in product(range(3,10),repeat=s):
  edges=[(i,j) for i,j in combinations(range(s),2) if gcd(v[i],v[j])>=3]
  if any(not any(i in e for e in edges) for i in range(s)):continue
  rem=set(range(s));forest=[]
  while rem:
   a=min(rem);rem.remove(a);known={a};part=[(a,v[a])]
   while True:
    cand=next(((i,j) if i in known else (j,i) for i,j in edges if (i in known)!=(j in known)),None)
    if cand is None:break
    i,j=cand;known.add(j);rem.remove(j);g=gcd(v[i],v[j]);part.append((i,j,v[j]//g,v[i]//g))
   forest.append(tuple(part))
  key=tuple(forest);ck(key not in enc,'fine gcd forest injective tuple encoding');enc.add(key)
print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':dict(C),'scope':'finite exact selector/quotient/normalization and norm constants, not native long-time proof'},sort_keys=True))
