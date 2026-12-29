#!/usr/bin/env python3
if not __debug__: raise RuntimeError('optimized Python disables verification')
import math,itertools,random,json
from fractions import Fraction as Q
import sympy as sp
import numpy as np
import scipy.optimize as so
rng=random.Random(30195)
# Q(i) first nontrivial torus examples; two primitive rational Pythagorean units have disjoint Gaussian-prime divisors.
def pair(a,b=0):return (Q(a),Q(b))
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def power(z,m):
 if m<0:return power((z[0],-z[1]),-m)
 if not m:return pair(1)
 y=power(z,m//2);y=mul(y,y);return mul(y,z) if m%2 else y
A=(Q(3,5),Q(4,5)); B=(Q(5,13),Q(12,13)); C=(Q(7,25),Q(24,25));assert mul(A,(A[0],-A[1]))==pair(1)
Dsets=0;earliest=100;support=0;minors=0;shifts=0
for U in ((A,), (A,B,mul(A,(B[0],-B[1]))), (A,B)):
 d=1+2*len(U)
 for L in (0,5,19,33):
  times=list(range(L+1,L+48));cols=[[Q(1)]+[v for z in U for v in power(z,t)] for t in times];ar=np.array(cols,dtype=float).T
  sol=so.linprog(np.zeros(len(times)),A_eq=ar,b_eq=[1]+[0]*(d-1),bounds=(0,None),method='highs');assert sol.success
  supp=np.flatnonzero(sol.x>1e-10).tolist();assert len(supp)==d;M=sp.Matrix([cols[j] for j in supp]).T;v=M.inv()*sp.Matrix([1]+[0]*(d-1));assert all(t>0 for t in v) and sum(v)==1 and M*v==sp.Matrix([1]+[0]*(d-1));support+=len(v);Dsets+=1;earliest=min(earliest,min(times[j]-L for j in supp));assert all(times[j]>L for j in supp)
  for _ in range(5):
   # Nonstationary rows only, exact true Q(i) alternating determinants for q≤3. A finite test for these models, not a generic theorem for them.
   H0=list(U)+[(z[0],-z[1]) for z in U];q=rng.randrange(1,min(3,len(H0))+1);R=rng.sample(H0,q);T=rng.sample(range(-8,10),q);D=sp.Matrix([[a+sp.I*b for m in T for a,b in [power(z,m)]] for z in R]);assert D.det().simplify()!=0;minors+=1
  # Terms on the primitive two-level lists need the single stationary column, never one per normalized matrix.
  assert all(len(set([pair(1)]+list(U)+[(z[0],-z[1]) for z in U]))==d for _ in [0]);shifts+=1
# Valuation tags: arbitrary nonzero integer multipliers cannot equalize distinct block conductors.
v=0
for n in range(1,8):
 for m in range(1,n):
  for a in range(2,10):
   for b in (2,7,9):
    for k,j in itertools.product(range(-3,4),repeat=2):
     assert n+k+Q(a,40*41**(n-1))!=m+j+Q(b,40*41**(m-1));v+=1
# Distinct fundamental slopes, and even distinct single-block ordered edges, do not imply arbitrary two-level tensor adjoint distinction.
# Write T1=41^(1/40), T2=41^(1/1640), T2^41=T1. For c>1 choose (0,Tc,2Tc+41): all individual gaps have valuation v(Tc),
# yet each equally spaced second difference is identically 41; hence those gap-of-gaps match across the two blocks exactly.
t=sp.symbols('t');L=[(0,t**41,2*t**41+41),(0,t,2*t+41)];assert all(sp.expand(x[2]-2*x[1]+x[0])==41 for x in L);assert all(len({sp.expand(x-y) for x,y in itertools.permutations(block,2)})==6 for block in L)
for h,k in itertools.product((-2,-1,1,3),repeat=2):assert len({sp.expand(h*x+k*y) for x in L[0] for y in L[1]})==9
print(json.dumps(dict(status='PASS',exact_positive_late_dictionaries=Dsets,total_exact_positive_weights=support,exact_generalized_minors=minors,strict_tail_clock_checks=shifts,distinct_conductor_integer_shift_checks=v,complete_two_level_tensor_profiles=16,tensor_adjoint_false_extension_countermodel=1),sort_keys=True))
