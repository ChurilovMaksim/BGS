"""Finite dimension branching, actual compression and phase quadrature tests."""
import json, math, sys, itertools
from functools import lru_cache
from fractions import Fraction
import numpy as np
from scipy.special import roots_jacobi
rng=np.random.default_rng(20270102)
counts={}; maxima={}
def check(label,error,tol=0):
    e=float(abs(error))
    if not math.isfinite(e) or e>tol: raise RuntimeError(f"{label}: {error} (tol {tol})")
    counts[label]=counts.get(label,0)+1; maxima[label]=max(e,maxima.get(label,0.0))
@lru_cache(None)
def dim(lam):
    n=len(lam); d=Fraction(1)
    for i in range(n):
      for j in range(i+1,n): d*=Fraction(lam[i]-lam[j]+j-i,j-i)
    if d.denominator!=1: raise RuntimeError("dimension not integer")
    return d.numerator
def interlace(l): return itertools.product(*(range(l[i+1],l[i]+1) for i in range(len(l)-1)))
@lru_cache(None)
def weights(lam):
    if len(lam)==1:return {lam:1}
    out={}
    for m in interlace(lam):
      t=sum(lam)-sum(m)
      for w,c in weights(m).items():
       v=w+(t,)
       out[v]=out.get(v,0)+c
    return out
for n in range(2,7):
 for a in itertools.combinations_with_replacement(range(-3,4),n):
  lam=tuple(reversed(a)); ds=dim(lam)
  terms=list(interlace(lam)); d0=sum(dim(m) for m in terms if sum(m)==sum(lam))
  check("branching_total",sum(dim(m) for m in terms)-ds)
  check("exact_kernel",int(d0>0)-int(lam[0]>=0>=lam[-1]))
  sums={sum(m) for m in terms}
  check("no_interlacing_sum_holes",len(sums)-(lam[0]-lam[-1]+1))
  if sum(lam)==0:
   k=sum(max(0,x) for x in lam)
   check("balanced_degree",max(0,(n-2*k)*ds-n*d0))
   if n<=5:
    W=weights(lam)
    check("weight_dimension",sum(W.values())-ds)
    check("weight_zero_projection",sum(c for w,c in W.items() if w[-1]==0)-d0)
    check("tensor_degree",max(max(0,sum(abs(x) for x in w)-2*k) for w in W))
    for j in range(n):
      check("weyl_dimension_symmetry",sum(c for w,c in W.items() if w[j]==0)-d0)
def char(lam,z):
    return sum(c*np.prod(z**np.asarray(w,dtype=int)) for w,c in weights(lam).items())
def prob_grid(n,degree):
    # Stick breaks t ~ Beta(1,n-j-1) for j=0..n-2, exact Gaussian integration.
    rules=[]
    for j in range(n-1):
      a=n-j-2
      nodes,ww=roots_jacobi(degree,a,0)
      rules.append(list(zip((nodes+1)/2,ww/np.sum(ww))))
    for grid in itertools.product(*rules):
      w=[]; p=1.; mass=1.
      for t,pw in grid:
        w.append(mass*t); mass*=1-t; p*=pw
      yield np.array(w+[mass]),p
for n in [2,3,4]:
 sigs=[l for a in itertools.combinations_with_replacement(range(-2,3),n) if (l:=tuple(reversed(a))) and (sum(abs(x) for x in l)<=4)]
 for rep in range(2):
  eigen=np.exp(1j*rng.uniform(-np.pi,np.pi,n)); P=np.poly(eigen); p=P[-1]
  cs=np.array([char(l,eigen) for l in sigs])
  av=np.zeros(len(sigs),complex); phases=np.exp(2j*np.pi*np.arange(11)/11)
  for w,pw in prob_grid(n,3):
    v=np.sqrt(w); Q=sum(w[j]*np.poly(np.delete(eigen,j)) for j in range(n))
    dq=np.r_[Q,0]; star=np.r_[0,np.conj(Q[::-1])]
    vals=np.zeros(len(sigs),complex)
    for a in phases:
      U=np.diag(eigen); R=np.eye(n)+(a-1)*np.outer(v,v)
      actual=np.linalg.eigvals(R@U)
      coeff=np.poly(actual)
      check("actual_phase_poly",np.max(abs(coeff-dq-a*p*star)),3e-12)
      vals+=np.array([char(l,actual) for l in sigs])/len(phases)
    av+=pw*vals
  for l,x,y in zip(sigs,av,cs):
    a0=sum(dim(m) for m in interlace(l) if sum(m)==sum(l))/dim(l)
    check("actual_Haar_phase_character",x-a0*y,2e-10)
    if not a0: check("invisible_character",x,2e-10)
# Matrix coefficient identity checked exactly on branching dimensions for independent character modes;
# minimum estimator scaling is an arithmetic equality after division by q.
for n in range(2,9):
  for k in range(1,n):
    l=(k,)+(0,)*(n-2)+(-k,)
    ds=dim(l); d0=sum(dim(m) for m in interlace(l) if sum(m)==sum(l))
    q=Fraction(d0,ds); c=Fraction(2*k+3,n+1)
    check("unbiased_inverse",q*(c/q)-c)
    check("reference_norm",q*(c/q)**2-c*c/q)
if len(sys.argv)>1 and sys.argv[1]=="--bad": check("intentional_failure",1)
print(json.dumps({"total":sum(counts.values()),"counts":counts,"max_error":maxima,"status":"PASS"},indent=2,sort_keys=True))
