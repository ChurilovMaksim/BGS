#!/usr/bin/env python3
"""Finite exact modular weighted witnesses, masked trace polynomials,
Parseval/Cauchy coefficient budgets and near-unit-radius scaling tests.
No claim to verify the native semiclassical gap or unrestricted BGS."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from fractions import Fraction as F
from random import Random
from collections import defaultdict
import json
rng=Random(809)

def dot(a,h,N):return sum(x*y for x,y in zip(a,h))%N

witness_cases=weighted_assignments=accepted_assignments=nonunit_witness_cases=atom_compatibility_cases=0
for N in (3,5,9,15,21):
 for r in range(1,5):
  for rep in range(20):
   eps=tuple(rng.choice((-1,0,1)) for _ in range(r))
   if not any(eps): eps=(1,)+(0,)*(r-1)
   q=rng.randrange(1,5); A=[tuple(rng.randrange(N) for _ in range(r)) for _ in range(q-1)]
   lam=[rng.randrange(N) for _ in A]+[1]
   A.append(tuple((eps[i]-sum(lam[j]*A[j][i] for j in range(q-1)))%N for i in range(r)))
   if N==15 or N==21:
    # Two nonunits can together derive a unit signed row, no individual division.
    v=5 if N==15 else 7; u=3
    k,l=next((k,l) for k in range(N) for l in range(N) if (u*k+v*l)%N==1)
    w=tuple(rng.randrange(N) for _ in eps)
    A=[tuple((k*x+v*y)%N for x,y in zip(eps,w)),tuple((l*x-u*y)%N for x,y in zip(eps,w))]; lam=[u,v]
    nonunit_witness_cases+=1
   assert tuple(sum(lam[j]*A[j][i] for j in range(len(A)))%N for i in range(r))==tuple(x%N for x in eps)
   root=tuple(rng.randrange(N) for _ in eps)
   b=tuple(dot(row,root,N) for row in A)
   if rep%3==0: b=tuple(rng.randrange(N) for _ in b)
   target=dot(lam,b,N)
   # For larger N and r sample, and include the actual generated root.
   hs=product(range(N),repeat=r) if N**r<=3000 else [root]+[tuple(rng.randrange(N) for _ in eps) for _ in range(200)]
   for h in hs:
    accepted=all(dot(row,h,N)==a for row,a in zip(A,b))
    if accepted: assert dot(eps,h,N)==target
    accepted_assignments+=accepted; weighted_assignments+=1
   witness_cases+=1
   # Atom-compatible row constant per positive/negative/zero support.
   values={s:rng.randrange(N) for s in (-1,0,1)}
   row=tuple(values[s] for s in eps)
   for _ in range(5):
    h=[rng.randrange(N) for _ in eps]
    for s in (-1,0,1):
     ids=[i for i,x in enumerate(eps) if x==s]
     if ids: h[ids[-1]]= -sum(h[i] for i in ids[:-1])%N
    assert dot(row,h,N)==0
    atom_compatibility_cases+=1

# Actual signed raw trace polynomial in a finite rational abstract unitary
# with arbitrary local E,F masks, comparing direct cyclic path enumeration
# to matrix polynomial multiplication coefficient by coefficient.
def orthogonal(n):
 v=list(range(1,n+1)); den=sum(x*x for x in v)
 return [[F(int(i==j))-F(2*v[i]*v[j],den) for j in range(n)] for i in range(n)]
def mm(A,B):
 n=len(A); return [[sum(A[i][k]*B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
def addm(A,B):return [[a+b for a,b in zip(x,y)] for x,y in zip(A,B)]
path_cases=paths=coefficient_cases=parseval_cases=radius_cases=0
for n in (2,3,4):
 U=orthogonal(n)
 assert mm(U,[list(x) for x in zip(*U)])==[[F(int(i==j)) for j in range(n)] for i in range(n)]
 for d in (1,2,3,4,5):
  for rep in range(8):
   E=[{i for i in range(n) if rng.randrange(2)} for _ in range(d)]
   FF=[{i for i in range(n) if rng.randrange(3)} for _ in range(d)]
   poly=[[[F(int(i==j)) for j in range(n)] for i in range(n)]]
   for t in range(d):
    M0=[[U[i][j] if i in E[t]&FF[t] else F(0) for j in range(n)] for i in range(n)]
    M1=[[U[i][j] if i in FF[t]-E[t] else F(0) for j in range(n)] for i in range(n)]
    new=[[[F(0) for _ in range(n)] for _ in range(n)] for _ in range(len(poly)+1)]
    for k,A in enumerate(poly): new[k]=addm(new[k],mm(M0,A)); new[k+1]=addm(new[k+1],mm(M1,A))
    poly=new
   c=[sum(M[i][i] for i in range(n)) for M in poly]; direct=[F(0)]*(d+1)
   for path in product(range(n),repeat=d):
    if all(path[t] in FF[t] for t in range(d)):
     j=sum(path[t] not in E[t] for t in range(d)); w=F(1)
     for t in range(d): w*=U[path[t]][path[t-1]]
     direct[j]+=w
   assert direct==c
   path_cases+=1;paths+=n**d; coefficient_cases+=d+1
   rho=F(rng.randrange(5,20),20); M=2*d+1
   # Exact finite character orthogonality using nonaliased difference labels.
   conv=defaultdict(F)
   for j,a in enumerate(c):
    for k,b in enumerate(c): conv[(j-k)%M]+=a*b*rho**(j+k)
   energy=sum(x*x*rho**(2*j) for j,x in enumerate(c))
   assert conv[0]==energy
   for J in range(d+1):
    low=sum(abs(x) for x in c[:J+1])
    assert low**2<=(J+1)*rho**(-2*J)*energy
    parseval_cases+=1

# Rational near-unit circle scaling with dyadic proxy for N: choose J=eta G,
# eta=1/(16 A), k multiple of 4 and rho=1-A k/G. Then rho^-J<=2^(k/4).
for A in (3,7,13,31):
 for k in (8,12,16,20,24,32):
  for mult in (3,5,9,20):
   G=A*k*mult; rho=1-F(A*k,G); J=G//(16*A)
   assert rho>=F(1,2)
   assert (1-rho*rho)*G>=A*k
   assert rho**(-J)<=2**(k//4)
   radius_cases+=1
print(json.dumps(dict(weighted_witness_cases=witness_cases,weighted_assignments=weighted_assignments,accepted_assignments=accepted_assignments,wholly_nonunit_multiplier_witness_cases=nonunit_witness_cases,atom_compatible_assignments=atom_compatibility_cases,exact_masked_trace_polynomial_cases=path_cases,exact_cyclic_paths=paths,exact_raw_coefficients=coefficient_cases,exact_parseval_cauchy_cases=parseval_cases,near_unit_circle_rational_scaling_cases=radius_cases),sort_keys=True))
