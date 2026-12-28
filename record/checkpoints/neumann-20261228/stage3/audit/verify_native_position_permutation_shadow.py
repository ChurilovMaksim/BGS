#!/usr/bin/env python3
"""Bounded-permutation survival, exact finite cyclic expansion and signed force tests."""
from itertools import product
import numpy as np
import scipy.linalg as la
from fractions import Fraction as F

def need(ok,msg):
 if not ok: raise ArithmeticError(msg)
def close(a,b,t,m):need(np.max(np.abs(np.asarray(a)-np.asarray(b)))<t,m)

def mat(n,stress=False):
 if stress:return np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n)/np.sqrt(n)
 inv=pow(8,-1,n);xs=np.arange(n);M=np.exp(2j*np.pi*((-inv*(3*xs[:,None]**2-2*xs[:,None]*xs[None,:]+3*xs[None,:]**2))%n)/n)/np.sqrt(n)
 # Stress a nonflat unitary with nontrivial local phases; not represented as the literal kick.
 Fm=np.exp(2j*np.pi*np.outer(xs,xs)/n)/np.sqrt(n);d=np.exp(1j*.77*np.sin(2*np.pi*xs/n));return (Fm.conj().T*d)@Fm@M

def temporal(U,pp,v):
 n=len(U);m=len(pp);z=np.exp(2j*np.pi/n);ii=np.arange(n);u=[(6*v[t]-v[t-1]-v[(t+1)%m])%n for t in range(m)];d=[(p!=ii) for p in pp];e=[(~h).astype(float)/np.sqrt(np.count_nonzero(~h)) for h in d];Pr=[np.outer(a,a) for a in e];Jr=[np.eye(n)-p for p in Pr];T=[];A=[];ss=[];p=np.array([h.mean() for h in d]);C=n*(abs(U)**2).max()
 for t in range(m):
  k=(t+1)%m;Tt=(U*U[np.ix_(pp[k],pp[t])].conjugate())*z**(u[t]*(pp[t]-ii))[None,:];At=(abs(U)**2)*(~d[k])[:,None]*(~d[t])[None,:];T.append(Tt);A.append(At);a=e[k]@Tt@e[t];w=(abs(U[np.ix_(d[k],d[t])])**2).sum()/n;den=np.sqrt((1-p[k])*(1-p[t]));close(a,(1-p[k]-p[t]+w)/den,1e-12,'slow scalar');ss.append(a)
  for Q in (Tt,At):
   # first-power bound with coarse constants valid even at empty moved sets
   need(np.linalg.norm(Jr[k]@Q@e[t])<=5*C*p[t]/np.sqrt(1-p[t])+1e-13,'first-power row leg');need(np.linalg.norm(e[k]@Q@Jr[t])<=5*C*p[k]/np.sqrt(1-p[k])+1e-13,'first-power column leg')
 def tr(xs):
  r=np.eye(n)
  for q in xs:r=q@r
  return np.trace(r)
 P=np.prod(ss);g=tr(T);aa=tr(A)
 if m<=6:
  # enumerate exact sum with slow/fast projections in every pattern, then
  # compare each proper fast-run with its independent norm product.
  pat=[]
  for choice in product((False,True),repeat=m):
   ops=[(Jr[t] if choice[t] else Pr[t]) for t in range(m)];ops2=[ops[(t+1)%m]@T[t]@ops[t] for t in range(m)];val=tr(ops2);pat.append(val);ub=np.prod([la.svdvals(q)[0] for q in ops2]);need(abs(val)<=ub*(n if all(choice) else 1)+1e-10,'cyclic runs bound')
  close(sum(pat),g,5e-12,'missing configuration')
 return g,aa,P

def main():
 rng=np.random.default_rng(9987);short=critical=0
 for n in (5,9,15):
  U=mat(n)
  for m in (3,5,6):
   pp=[]
   for t in range(m):
    p=np.arange(n);a,b=rng.choice(n,2,replace=False)
    if t%3:p[a],p[b]=p[b],p[a]
    pp.append(p)
   for _ in range(3):temporal(U,pp,rng.integers(n,size=m));short+=1
 # For an exactly flat unitary, all-unmoved survival is the exact elementary
 # product. Time-dependent position swaps on every date test critical Poisson.
 for n in (17,31,43):
  U=mat(n,True)
  for m in [n//2,n,2*n]:
   pp=[]
   for t in range(m):
    p=np.arange(n);a,b=rng.choice(n,2,replace=False);p[a],p[b]=p[b],p[a];pp.append(p)
   g,a,base=temporal(U,pp,rng.integers(n,size=m));pr=(1-2/n)**m;close(a,pr,1e-11,'flat diagonal avoid survival');close(base,pr,1e-12,'flat relative slow normalization');need(abs(g-a)<=20*pr*m*(2/n)**2,'critical finite numerical stress');critical+=1
 print(f'PASS {short} non-flat finite signed character/calendar comparisons with all slow/fast patterns, {critical} all-date moving-transposition critical survival fixtures at dimensions 17,31,43. Exact chain tests; no asymptotic native claim.')
if __name__=='__main__':main()
