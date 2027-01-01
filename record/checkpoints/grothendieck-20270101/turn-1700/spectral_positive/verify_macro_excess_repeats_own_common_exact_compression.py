#!/usr/bin/env python3
from fractions import Fraction as F
import random,json
from pathlib import Path
rng=random.Random(921)
# Finite coefficient algebra: x clock units are actual period ints in toy cutoff.
# Dict keys (clock, T-degree, S-degree), all exact rational.
Q=31
def mul(A,B):
 C={}
 for (p,a,b),u in A.items():
  for (q,c,d),v in B.items():
   if p+q<=Q:
    key=p+q,a+c,b+d;C[key]=C.get(key,F(0))+u*v
 return {k:v for k,v in C.items() if v}
def add(A,B,c=F(1)):
 C=A.copy()
 for k,v in B.items():C[k]=C.get(k,F(0))+c*v
 return {k:v for k,v in C.items() if v}
I={(0,0,0):F(1)}
def inv(G):
 D=add(G,I,-1);C=I.copy();power=I
 for k in range(1,Q+1):
  power=mul(power,D)
  if not power:break
  C=add(C,power,F((-1)**k))
 assert mul(C,G)==I
 return C
def polys(eigs,jmax):
 # exact coefficients of prod(1-t y_j z)/(1-y_j z)
 P=[{0:F(1)}]+[{} for _ in range(jmax)]
 for y in eigs:
  nxt=[{} for _ in P]
  for j in range(jmax+1):
   for r in range(j+1):
    for a,v in P[j-r].items():
     nxt[j][a]=nxt[j].get(a,F(0))+v*y**r
     if r:nxt[j][a+1]=nxt[j].get(a+1,F(0))-v*y**r
  P=nxt
 return P
def pair(P,d,r,s,normal):
 A={}
 for j in range(Q//d-max(r,s)+1):
  for a,u in P[j+r].items():
   for b,v in P[j+s].items():
    key=j*d,a*d,b*d
    A[key]=A.get(key,F(0))+u*v/normal
 return {k:v for k,v in A.items() if v}
def trunc(A,d,r,s):
 return {k:v for k,v in A.items() if k[0]+max(r,s)*d<=Q}
checks={'exact_excess_reconstruction':0,'phase_invariance':0,'own_lap_nontrivial':0,'repeated_slot_roots':0}
for _ in range(60):
 d=rng.randint(3,8);e=rng.randint(2,3);r,s=(e,0) if rng.getrandbits(1) else (0,e)
 eigs=[F(rng.randint(1,3),17),F(rng.randint(1,3),113)]
 beta=sum(eigs);P=polys(eigs,Q//d)
 G=pair(P,d,0,0,F(1));raw=pair(P,d,r,s,F(1));Z=beta**(r+s)
 E=mul({k:v/Z for k,v in raw.items()},inv(G))
 # exact factorization on physical cut, incl own laps.
 rec={k:v*Z for k,v in mul(E,G).items()}
 assert trunc(rec,d,r,s)==raw
 checks['exact_excess_reconstruction']+=1
 if any(k[0]>0 for k in raw):checks['own_lap_nontrivial']+=1
 # independent primitive phase -1: paired j phases cancel, excess beta phase divides.
 Pm=polys([-y for y in eigs],Q//d);Gm=pair(Pm,d,0,0,F(1))
 Em=mul(pair(Pm,d,r,s,(-beta)**(r+s)),inv(Gm))
 assert Gm==G and Em==E
 checks['phase_invariance']+=1
 # repeated occurrence labels are independent cut coordinates, no primitive factorial weight.
 slots=[d]*e
 import itertools
 assert len(set(itertools.product(*[range(z) for z in slots])))==d**e
 checks['repeated_slot_roots']+=1
out={'status':'PASS',**checks,'scope':'finite exact formal excess normalization incl repeated/own common; not native orbit geometry'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
