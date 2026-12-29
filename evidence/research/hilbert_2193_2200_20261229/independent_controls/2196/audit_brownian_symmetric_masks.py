#!/usr/bin/env python3
"""Independent exact calculations directly on *unordered* Wiener tensor-size models.
A discrete torus may have genuine higher-order endpoint atoms, unlike Lebesgue.
"""
if not __debug__:raise RuntimeError('optimized Python prohibited')
from itertools import combinations_with_replacement,combinations,product
from fractions import Fraction as Q
from collections import defaultdict,Counter
from math import comb
import json

def need(c,s):
 if not c:raise AssertionError(s)
def calc():
 orbs=mat=zero=sym=shape=atom=0
 for n in range(3,10):
  masks={tuple(range(a)) for a in range(1,n)}|{tuple(range(0,n,2)),tuple(range(0,n,3))}
  for E0,j in product(sorted(masks),range(1,5)):
   E=set(E0);d=Q(len(E),n);group=defaultdict(list)
   def rot(z,r):return tuple(sorted(((a+r)%n) for a in z))
   for z in combinations_with_replacement(sorted(E),j):group[min(rot(z,r) for r in range(n))].append(z)
   for z,rows in group.items():
    orb={rot(z,r) for r in range(n)};q=Q(len(rows),len(orb));v=rows[0];w=Q(sum(all((u+r)%n in E for u in v) for r in range(n)),n);need(q==w and 0<q<=d,'actual symmetric norm');orbs+=1
    for a in rows:
     vec=Counter(rot(a,r) for r in range(n));cs=[Q(vec[b],n) for b in rows];need(sum(cs)==w and len(set(cs))==1,'symmetric indicator is exact eigenvector');sym+=1
     need(sum(z*z for z in cs)==w*cs[0],'symmetric orbit rank-one squared');mat+=1
     if len(rows)>1:need(cs[0]-cs[-1]==0,'explicit symmetric null difference');zero+=1
    # Finite shape stabilizers need not be null: all-equal unordered tuple achieves top in every order.
    if len(set(v))==1:need(q==d,'finite diagonal endpoint');atom+=1
    if E0==tuple(range(len(E))):
     # Parse the cyclic gaps directly even with repeated locations, independent of the fiber computation.
     vs=tuple(sorted(v));g=[(vs[z+1]-vs[z]) for z in range(j-1)]+[n-vs[-1]+vs[0]];need(sum(max(0,x-(n-len(E))) for x in g)==w*n,'broken-stick exact intersection');shape+=1
 return dict(symmetry_orbits=orbs,unordered_matrix_rows=mat,symmetric_indicators=sym,explicit_null_columns=zero,discrete_top_atoms=atom,broken_stick_shapes=shape)

def integrate():
 count=0
 for den in range(2,27):
  for num in range(1,den+1):
   s=Q(num,den);cuts=sorted({Q(0),s,1-s,Q(1)});r=lambda t:(max(0,s-t)+max(0,s+t-1))/s
   for j in range(1,10):
    mass=0
    for l,h in zip(cuts,cuts[1:]):
     a=r(l);b=r(h);mass+=(h-l)*(a**j if a==b else (b**(j+1)-a**(j+1))/((j+1)*(b-a)))
    v=max(Q(0),(2*s-1)/s);formula=2*s*(1-v**(j+1))/(j+1)+max(0,2*s-1)*v**j;need(mass==formula,'exact double-overlap integration, including s=1');count+=1
 return count

def shared():
 n=0
 for m in range(1,12):
  for p in list(product((-1,1),repeat=m))[:200]:
   val=lambda q:sum(q)**2+11*sum(q[:m//2]);A=[val(p[t:]+p[:t]) for t in range(m)];avg=Q(sum(A),m);# orbit-root law and common random path are distinct from iid samples
   need(sum(Q(a*b,m*m) for a,b in product(A,repeat=2))==avg**2,'two independent roots conditionally on the SAME path');h=lambda t:(sum(p[t:]+p[:t]));need(all(h(t)==sum(p) for t in range(m)),'additive endpoint remains arbitrary');n+=1
 return n
print(json.dumps(dict(**calc(),piecewise_Hermite_integrals=integrate(),common_orbit_pairs=shared(),status='PASS'),sort_keys=True))
