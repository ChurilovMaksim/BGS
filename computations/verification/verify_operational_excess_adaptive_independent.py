#!/usr/bin/env python3
"""Independent exact adaptive-deletion tree controls and fixed-R, M/N→1 Schur convergence.
Finite tests do not establish an infinite Paley–Wiener excess assertion.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import prod
import numpy as np
import json

def need(ok,why):
 if not ok: raise ArithmeticError(why)

def coeff(t,inds,root):
 return [prod((t[root]-t[l])/(t[j]-t[l]) for l in inds if l!=j) for j in inds]

def exact_deletion():
 ctr=checks=tars=zeros=0
 for d in (2,3,4,5):
  for k in (1,2,3,4):
   n=d+k;t=[Q(3*j*j+2*j-7,3*j+5) for j in range(n)];need(len(set(t))==n,'distinct exact moment curve')
   for root in range(n):
    pool=set(range(n))-{root}; tree={}
    def visit(exclude):
      nonlocal ctr,checks
      if exclude in tree:return
      inds=tuple(sorted(pool-exclude)[:d]);need(len(inds)==d,'outside exemption leaves complete basis');a=coeff(t,inds,root);tree[exclude]=inds;ctr+=1
      for s in range(d):
       need(sum(c*t[j]**s for c,j in zip(a,inds))==t[root]**s,'exact local interpolation for branch');checks+=1
      if len(exclude)<k-1:
       for j in inds: visit(exclude|frozenset([j]))
    visit(frozenset())
    for omission in combinations(pool,k-1):
     omit=set(omission);e=frozenset()
     while True:
      inds=tree[e];hit=sorted(omit.intersection(inds))
      if not hit:break
      e=e|frozenset([hit[0]])
     need(omit.isdisjoint(inds),'every adaptive exemption covered by finite tree');checks+=1
    for marked in combinations(pool,k):
     keep={root}|set(marked);outside=sorted(set(range(n))-keep);need(len(outside)==d-1,'positive threshold complement')
     def f(s):return prod((s-t[j])/(t[root]-t[j]) for j in outside)
     val=[f(x) for x in t];need(val[root]==1,'target exactly one');need(set(j for j,v in enumerate(val) if v)!=set(),'nontrivial')
     need(set(j for j,v in enumerate(val) if v)==keep,'all and only k prescribed extra labels remain');tars+=1;zeros+=len(outside)
 return ctr,checks,tars,zeros

def continuumGram(x):
 d=x[None,:]-x[:,None];return np.exp(1j*np.pi*d)*np.sinc(d)

def schurgram(G,q):
 if G.shape[0]<=q:return G.copy()
 T=G[:q,:q];C=G[q:,:q];O=G[q:,q:];return T-C.conj().T@np.linalg.solve(O,C)

def curves():
 x=np.arange(-13,15,dtype=float);x+=.18*np.sin(1.7*x)*np.cos(.2*x);x-=x[13];tested=0;worst=0.;aux=0
 for q in (1,2,4):
  targ=np.arange(13,13+q)
  for R in (1.3,3.8,6.1):
   outside=[j for j in range(len(x)) if abs(x[j])<R and j not in targ];xx=x[np.r_[targ,outside].astype(int)];C=schurgram(continuumGram(xx),q)
   for sign in (-1,1):
    errors=[]
    for N in (81,324,1296,5184):
     M=N+sign*int(np.sqrt(N));A=np.exp(2j*np.pi*np.outer(np.arange(M),xx)/N)/np.sqrt(M);T=A[:,:q];B=A[:,q:]
     if B.shape[1]:Z=np.linalg.qr(B)[0];D=T-Z@(Z.conj().T@T)
     else:D=T
     Cn=D.conj().T@D;err=np.linalg.norm(Cn-C,ord=2);errors.append(err);tested+=1
     need(np.linalg.norm(Cn-schurgram(A.conj().T@A,q),ord=2)<3e-13,'actual discrete projection vs Schur complement')
     resid=D[:,0]/Cn[0,0];need(abs(resid.conj()@T[:,0]-1)<2e-12,'unit root filter normalization')
     if B.shape[1]:need(np.max(abs(resid.conj()@B))<2e-12,'actual exact-outside-root filter')
     aux+=1
    need(errors[-1]<max(1e-10,errors[0]*.37),'both undersampled/oversampled paths converge to fixed-R sinc Gram')
    worst=max(worst,errors[-1]);
 return tested,worst,aux
if __name__=='__main__':
 a,b,c,d=exact_deletion();e,f,h=curves();print(json.dumps(dict(rational_adaptive_tree_nodes=a,exact_branch_representations_and_exemptions=b,exact_critical_threshold_filters=c,exact_vanishing_responses=d,complex_over_and_undersampling_Gram_fixtures=e,true_finite_zero_sidelobe_filters=h,max_final_fixed_window_Gram_error=f,scope='finite only'),sort_keys=True))
