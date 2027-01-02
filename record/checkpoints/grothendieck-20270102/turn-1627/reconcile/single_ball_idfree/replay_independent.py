"""Finite constituent/adverse controls only; no analytic FUP or native limit is certified."""
from fractions import Fraction as Q
from itertools import product
from math import prod
import json, random
rng=random.Random(277420270102)

def check(x,msg):
    if not x: raise RuntimeError(msg)

def cadd(x,y): return (x[0]+y[0],x[1]+y[1])
def cprod(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def conj(x):return (x[0],-x[1])
def scale(x,s):return (x[0]*s,x[1]*s)
def csum(xs):
    z=(Q(0),Q(0))
    for x in xs:z=cadd(z,x)
    return z

def weights(g,ell):
    d=len(g)
    A=[1-prod(1-g[(x+i)%d] for i in range(ell)) for x in range(d)]
    L=[g[x]*sum(prod(1-g[(x-i)%d] for i in range(1,a+1)) for a in range(ell)) for x in range(d)]
    return A,L

cnt=dict(complex_pairs=0,diag_bounds=0,geometric_blocks=0,patch_bounds=0,noninvariant_counterexamples=0,pointwise_counterexamples=0)
# Multiple distinct geometric names with primitive periods dividing common m; complex signed amplitudes.
for m in (6,12,24):
 for _ in range(45):
    ds=[d for d in range(1,m+1) if m%d==0]; names=[rng.choice(ds) for j in range(4)]
    ell=rng.randrange(1,m); e=Q(1,10**6)
    vals=[[rng.choice([Q(0),e,1-e,Q(1,5),Q(4,5),Q(1)]) for i in range(d)] for d in names]
    beta=[(Q(rng.randrange(-4,5),7),Q(rng.randrange(-4,5),11)) for d in names]
    roots=[(j,x) for j,d in enumerate(names) for x in range(d)]
    w=[weights(g,ell) for g in vals]
    A={(j,x):w[j][0][x] for j,x in roots};L={(j,x):w[j][1][x] for j,x in roots}
    check(all(0<=A[x]<=1 and 0<=L[x]<=ell for x in roots),'weight bounds')
    check(csum(scale(beta[j],A[(j,x)]) for j,x in roots)==csum(scale(beta[j],L[(j,x)]) for j,x in roots),'complex one shore')
    for same in (True,False):
      evalw=lambda W:csum(scale(cprod(beta[x[0]],conj(beta[y[0]])),W[x]*W[y]) for x in roots for y in roots if (x[0]==y[0])==same)
      check(evalw(A)==evalw(L),'same/distinct invariant restriction');cnt['complex_pairs']+=1
    bad={x:not any(vals[x[0]][(x[1]+i)%names[x[0]]]>=1-e for i in range(ell)) for x in roots}
    norm={x:sum(v*v for v in beta[x[0]]) for x in roots}
    for x in roots:
     for y in roots:
      if x[0]==y[0]:check(1-A[x]*A[y]<=2*e+int(bad[x])+int(bad[y]),'positive union')
    left=sum(norm[x]*(1-A[x]*A[y]) for x in roots for y in roots if x[0]==y[0])
    right=2*e*sum(norm[x]*names[x[0]] for x in roots)+2*sum(norm[x]*names[x[0]] for x in roots if bad[x]);check(left<=right,'weighted diagonal union');cnt['diag_bounds']+=1
    # Hard patch on exterior: pointwise L <= ell*e when current gate is <=e.
    for x in roots:
      if vals[x[0]][x[1]]<=e:check(L[x]<=ell*e,'exterior L')
    for x,y in product(roots,repeat=2):
      if vals[x[0]][x[1]]<=e or vals[y[0]][y[1]]<=e:check(L[x]*L[y]<=ell*ell*e,'pair patch');cnt['patch_bounds']+=1
    if any(A[x]!=L[x] for x in roots):cnt['pointwise_counterexamples']+=1
# Exact rational finite geometric-block estimate; h is proxy, not a physical rate.
for J in range(1,14):
 for r in (Q(1,3),Q(1,2),Q(9,10)):
  for n in range(1,9):
   t=sum(r**(k//J) for k in range(n*J));check(t<=J/(1-r),'block geometric sum');cnt['geometric_blocks']+=1
# A non-invariant raw label cutoff is deliberately incompatible with independent reroot.
g=[Q(1),Q(0),Q(0)];A,L=weights(g,2);mask=lambda x,y:(x-y)%3==0
check(sum(A[x]*A[y] for x,y in product(range(3),repeat=2) if mask(x,y))!=sum(L[x]*L[y] for x,y in product(range(3),repeat=2) if mask(x,y)),'noninvariant adverse');cnt['noninvariant_counterexamples']+=1
check(cnt['pointwise_counterexamples']>0,'nonpointwise adverse')
print(json.dumps(cnt,sort_keys=True))
