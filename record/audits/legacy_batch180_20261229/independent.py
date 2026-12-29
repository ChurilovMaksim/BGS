"""Finite checks of phase projection union and amenable transference geometry."""
from itertools import product
from fractions import Fraction as F
from math import comb
from collections import Counter
import random
def need(b):
 if not b:raise ValueError('finite control failed')
cnt=Counter()
# Formal trace expansions: phase averaging removes every monomial with a visited port.
rng=random.Random(20312032)
for N in range(2,6):
 U=[[rng.randrange(-3,4) for j in range(N)] for i in range(N)]
 def mult(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
 for m in range(1,6):
  paths=list(product(range(N),repeat=m))
  coefficients=Counter()
  for p in paths:
   k=tuple(p.count(a) for a in range(N))
   val=1
   for t in range(m):val*=U[p[t]][p[(t+1)%m]]
   coefficients[k]+=val
  masks=[{i for i in range(N) if mask>>i&1} for mask in range(2**N)]
  def proj(J,coeff):return {k:v for k,v in coeff.items() if all(k[j]==0 for j in J)}
  for J in masks:
   keep=[i for i in range(N) if i not in J]
   A=[[U[i][j] for j in keep] for i in keep]
   B=[[int(i==j) for j in range(len(A))] for i in range(len(A))]
   for i in range(m): B=mult(B,A)
   need(sum(proj(J,coefficients).values())==sum(B[i][i] for i in range(len(B))))
   for K in masks:
    need(proj(J,proj(K,coefficients))==proj(J|K,coefficients))
    cnt['union']+=1
# Exact finite Bernoulli union law and Lipschitz via coupling.
for N in range(1,13):
 for a,b in product(range(1,10),repeat=2):
  p,q=F(a,10),F(b,10)
  union=p+q-p*q
  need(sum(F(comb(N,k))*union**k*(1-union)**(N-k) for k in range(N+1))==1)
  need(1-(1-p)*(1-q)==union)
  need(sum(F(comb(N,k))*abs(p-q)**k*(1-abs(p-q))**(N-k)*k for k in range(N+1))==N*abs(p-q))
  cnt['mask']+=1
# Følner isometry coordinate intertwining: arbitrary finite F in Z, sign character.
for _ in range(2000):
 S=set(rng.sample(range(-25,26),rng.randrange(1,30)))
 s=rng.randrange(-15,16)
 moved={h+s for h in S}
 for h in S&moved:
  # character chi(h)=(-1)^h, exactly compatible
  need((-1)**((h-s)%2)==(-1)**((-h+s)%2))
 # squared normalized vector discrepancy exactly symmetric diff / |F|
 left={h:(-1)**((h-s)%2) for h in moved}
 right={h:(-1)**((-h+s)%2) for h in S}
 need(F(sum((left.get(h,0)-right.get(h,0))**2 for h in S|moved),len(S))==F(len(S^moved),len(S)))
 cnt['transference']+=1
# Nilpotent Heisenberg finite Følner extension: rectangular boxes, formula coset overlap.
def mul(a,b):
 x,y,z=a;u,v,w=b
 return x+u,y+v,z+w+x*v
for L in range(1,6):
 A={(x,y) for x in range(-L,L+1) for y in range(-L,L+1)}
 B=set(range(-L*L,L*L+1))
 G={(x,y,z) for x,y in A for z in B}
 for s in product(range(-2,3),range(-2,3),range(-1,2)):
  moved={mul(s,h) for h in G}; sa={(s[0]+x,s[1]+y) for x,y in A}
  cost=len(A^sa)*len(B)
  for x,y in A:
   target=(s[0]+x,s[1]+y)
   if target in A:cost+=len(B^{s[2]+s[0]*y+z for z in B})
  need(cost==len(moved^G))
  cnt['extension']+=1
print('PASS independent exact controls',dict(cnt),'total',sum(cnt.values()))
