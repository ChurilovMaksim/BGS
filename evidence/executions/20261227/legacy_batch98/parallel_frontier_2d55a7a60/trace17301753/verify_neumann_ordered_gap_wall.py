#!/usr/bin/env python3
"""Finite exact tests of pair orbit action for dependent wall characters,
charge difference criterion, and homometric star rigidity. Not a numeric
validation of the inherited actual analytic wall geometry."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product, permutations, combinations

def invol(h,cols,N):
 return tuple(i^1 if i//2<len(cols) and (h&cols[i//2]).bit_count()%2 else i for i in range(N))
def pair_wall():
 checked=0
 # Maximal dependent codes: all nonzero characters of F2^r, plus unpaired branch.
 for r in range(1,5):
  cols=tuple(range(1,2**r));N=2*len(cols)+1
  perms=[invol(h,cols,N) for h in range(2**r)]
  for x,y in permutations(range(N),2):
   orbit={(p[x],p[y]) for p in perms}
   for e in range(len(cols)):
    xx=x^1 if x//2==e else x; yy=y^1 if y//2==e else y
    assert (xx,yy) in orbit
    checked+=1
 # F2^2 characters x,y,x+y have no isolated pair flip; 3-tuples fail.
 perms=[invol(h,(1,2,3),6) for h in range(4)]
 assert (1,0,2,3,4,5) not in perms
 assert (1,2,4) not in {(p[0],p[2],p[4]) for p in perms}
 return checked

def charge_guard():
 tested=0;stars=0
 for N in range(3,10):
  edges=list(permutations(range(N),2))
  charges={e:tuple((int(i==e[0])-int(i==e[1])) for i in range(N)) for e in edges}
  root=set(charges.values())
  adj={e:set() for e in edges}
  for e,f in combinations(edges,2):
   d=tuple(a-b for a,b in zip(charges[e],charges[f]))
   compat=d in root
   assert compat==(e[0]==f[0] or e[1]==f[1]);tested+=1
   if compat:adj[e].add(f);adj[f].add(e)
  # enumerate maximal cliques; all are full inbound/outbound stars.
  def walk(R,P,X):
   nonlocal stars
   if not P and not X:
    assert len(R)==N-1
    assert len({e[0] for e in R})==1 or len({e[1] for e in R})==1
    stars+=1
   else:
    for e in list(P):
     walk(R|{e},P&adj[e],X&adj[e]);P.remove(e);X.add(e)
  walk(set(),set(edges),set())
 return tested,stars

def signed_support_guard():
 E=(1,2,71,72,97,98,127,128)
 assert len({sg*j%41 for j in E for sg in (-1,1)})==16
 # Distinct signed coefficient arrays for all Galois/half shifts for n1.
 seen=set()
 for g,e,h in product(range(1,41),(-1,1),(-1,1)):
  ds=(6*(1-e)*h,100*e,3*h,-50,6*e*h,900*e,3*h,-50)
  v=[0]*41
  for j,d in zip(E,ds): v[g*j%41]+=d;v[-g*j%41]-=d
  assert tuple(v) not in seen;seen.add(tuple(v))
 return len(seen)
if __name__=='__main__':
 print('dependent-character pair orbit checks (triple isolation fails as expected):',pair_wall())
 print('integer-charge pairs, complete star cliques:',charge_guard())
 print('distinct combined Galois/dyadic signed arrays at N=41:',signed_support_guard())

