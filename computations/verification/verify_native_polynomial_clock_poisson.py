#!/usr/bin/env python3
"""Finite controls for coset censoring and many-channel binomial/Poisson likelihood.
Not a finite-clock certification for the native dynamics, nor a proof of the CLT.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import itertools as I, math, json, statistics
from collections import Counter
from fractions import Fraction as F
import numpy as np
import sympy as sp

def tv(a,b):
 return sum(abs(a.get(k,0)-b.get(k,0)) for k in a.keys()|b.keys())/2

def normalized(counter):
 z=sum(counter.values()); return {k:F(v,z) for k,v in counter.items()}

coset_checks=marginal_checks=proper_detections=0
for mod,n in ((2,4),(2,6),(3,3),(3,5),(4,4),(5,3),(7,4)):
 allpts=list(I.product(range(mod),repeat=n)); subsets=[{0},{mod-1},{i for i in range(mod) if i%2==0},set(range(mod-1)),set()]
 for D in range(mod):
  cospts=[x for x in allpts if sum(x)%mod==D]
  for omit in range(n):
   c=Counter(x[:omit]+x[omit+1:] for x in cospts)
   assert len(c)==mod**(n-1) and set(c.values())=={1}; marginal_checks+=1
  for W in subsets:
   p=F(len(W),mod); cap=lambda x:tuple(v if v in W else -1 for v in x)
   creal=normalized(Counter(map(cap,cospts))); ciid=normalized(Counter(map(cap,allpts)))
   d=tv(creal,ciid); assert d<=(2**n)*(p**(n-1)+p**n)
   # Independent exact basis-event check of the boolean cancellation, including lower marginals.
   trial=next(iter(creal))
   def full_diff(y):
    if -1 in y: return 0
    return sum((-1)**(n-mask.bit_count())*int(tuple(y[j] if mask>>j&1 else -1 for j in range(n))==trial) for mask in range(2**n))
   lhs=creal.get(trial,0)-ciid.get(trial,0)
   assert lhs==sum((creal.get(y,0)-ciid.get(y,0))*full_diff(y) for y in creal.keys()|ciid.keys())
   coset_checks+=1; proper_detections+=int(d>0)
assert proper_detections>20
# Dependent determinants but independent proper projected labels in different channels.
mod=5;n=3; marginal_pairs=0
for omitA,omitB in I.product(range(n),repeat=2):
 co=Counter()
 for d in range(mod):
  for u in I.product(range(mod),repeat=2):
   x=(*u,(d-sum(u))%mod)
   for v in I.product(range(mod),repeat=2):
    y=(*v,(2*d-sum(v))%mod)
    co[x[:omitA]+x[omitA+1:]+y[:omitB]+y[omitB+1:]]+=1
 assert len(co)==mod**4 and set(co.values())=={mod}; marginal_pairs+=1
# Polynomial free vs aliased clocks with differing labels and genuinely negative coefficients.
matchecks=0
for s in range(1,5):
 M=sp.Matrix([[int(i==j)*(i+1)+int(i<j)*(2+i-3*j) for j in range(s)] for i in range(s)])
 assert M.det()!=0
 for row in I.product((-1,0,1),repeat=s):
  a=sp.Matrix([row]); assert (a*M==sp.zeros(1,s))==(not any(row));matchecks+=1
assert sp.Matrix([[2,-1]])*sp.Matrix([[1],[2]])==sp.zeros(1,1)
# Moment computation by independent Poisson cumulant/Bell recursion, not a sampled claim.
k,t=sp.symbols('k t'); A=-k*(k-1)/2+t*k-t**2/2; B=-k*(k-1)*(2*k-1)/12+k*t**2/2-t**3/3
T=[sp.Integer(1)]
for j in range(1,6): T.append(sp.expand(t*(T[-1]+sp.diff(T[-1],t))))
def EP(poly): return sp.expand(sum(c*T[e[0]] for e,c in sp.Poly(poly,k).terms()))
assert EP(A)==0 and EP(A*A)==t**2/2 and EP(B)==-t**2/4
# Exact Taylor coefficients for the true likelihood, independent recurrence in log power series.
expansion_checks=0
for lam in (F(1,5),F(2,3),F(1),F(9,4),F(7)):
 for j in range(33):
  c1=-sum(range(j))+lam*j-lam**2/2
  c2=-sum(F(i*i,2) for i in range(j))+j*lam**2/2-lam**3/3
  assert F(A.subs({k:j,t:lam}))==c1 and F(B.subs({k:j,t:lam}))==c2; expansion_checks+=1
# A seeded Monte Carlo *illustration*: exact product likelihood under Poisson via its histogram.
# Intentionally varies N and positive critical intensity. No simulated threshold used as proof.
rng=np.random.default_rng(2026122902); mc=[]
for N,ell,alpha in ((40,1.0,.25),(80,1.0,.25),(40,1.0,1.0),(80,1.0,1.0),(80,2.0,1.0),(120,1.0,4.0)):
 s=round(alpha*N*N);ks=np.arange(0,25);po=np.array([math.exp(-ell)*ell**int(j)/math.factorial(int(j)) for j in ks]); tail=max(0.,1.-float(po.sum())); probs=np.r_[po,tail];probs/=probs.sum(); tally=rng.multinomial(s,probs,12000)
 ratios=np.array([sum(math.log1p(-i/N) for i in range(int(j)))+(N-int(j))*math.log1p(-ell/N)+ell for j in ks]);assert not np.any(tally[:,-1]);logs=tally[:,:-1]@ratios; values=-np.expm1(np.minimum(logs,0.)); est=float(np.mean(values)); approx=2*statistics.NormalDist().cdf(ell*math.sqrt(alpha/8))-1
 assert abs(est-approx)<.035;mc.append({'N':N,'ell':ell,'s':s,'empirical_tv':round(est,6),'asymptotic':round(approx,6)})
print(json.dumps({'status':'PASS','cyclic_coset_window_cases':coset_checks,'nonidentical_censored_laws':proper_detections,'absolute_omitted_marginals':marginal_checks,'mixed_omitted_pairs_correlated_determinants':marginal_pairs,'polynomial_row_tests':matchecks,'dependent_clock_negative_control':True,'exact_Poisson_score_moments':3,'exact_log_expansions':expansion_checks,'seeded_product_likelihood_illustrations':mc},sort_keys=True,indent=2))
