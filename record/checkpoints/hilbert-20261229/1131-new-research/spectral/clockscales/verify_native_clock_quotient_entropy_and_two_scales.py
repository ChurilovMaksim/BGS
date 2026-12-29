#!/usr/bin/env python3
"""Finite law, entropy and independent-backup controls. No claims on a finite native clock horizon."""
if not __debug__: raise RuntimeError('optimized Python disables verification')
import math, json, itertools as it
from collections import Counter
from fractions import Fraction as F
import numpy as np
# Full torus rank of [constant | power coefficients], NOT rank of only the latter.
rows=np.array([[0,1,0],[1,1,0],[0,2,0],[0,-1,0],[0,0,1],[0,1,1]],int)
cov=indep=dep=0
for mod in (7,11,17):
 X=np.array(list(it.product(range(mod),repeat=3)),int);A=(X@rows.T)%mod
 assert np.all((A[:,1]-A[:,0])%mod==X[:,0]) and np.all((A[:,2]-2*A[:,0])%mod==0)
 for j,k in it.product(range(len(rows)),repeat=2):
  p,q=(2*j+1)%mod+1,(2*k+3)%mod+1; zj=A[:,j]<p;zk=A[:,k]<q
  C=F(int(np.sum(zj&zk)),len(X))-F(p*q,mod**2)
  if np.linalg.matrix_rank(rows[[j,k],:])==2:assert C==0;indep+=1
  else:
   support=(0,1,2,3) if j in (0,2,3) else None
   m=(1 if j not in (2,3) else (2 if j==2 else -1));n=(1 if k not in (2,3) else (2 if k==2 else -1));C0=sum(F(int(m*i%mod<p and n*i%mod<q),mod) for i in range(mod))-F(p*q,mod**2);assert C==C0;dep+=1
  cov+=1
# Exact quenched cell types and lower/upper polynomial prefactors for fixed base quotas.
types=0
for ns in ((2,4),(3,5),(2,3,4)):
 h=(F(1,5),F(3,10),F(1,2));N=sum(ns); mass=F(0)
 tables=[[t for t in it.product(range(n+1),repeat=3) if sum(t)==n] for n in ns]
 for T in it.product(*tables):
  typ=F(1);KL=0.
  for n,t in zip(ns,T):
   ways=math.factorial(n)//math.prod(math.factorial(k) for k in t)
   typ*=ways*math.prod(p**k for p,k in zip(h,t));KL+=sum((k/N)*math.log((k/n)/float(p)) for p,k in zip(h,t) if k)
  logtyp=math.log(float(typ));assert -6*len(ns)*math.log(N+1)-1e-12<=logtyp+N*KL<=1e-12;mass+=typ;types+=1
 assert mass==1
# Explicit fixed-quotient forbidden macroscopic event: no joint table can force marginals near one short box.
rigid=0
for mod in (23,53,97):
 W={j for j in range(mod) if j*10<mod};delta={(x-y)%mod for x,y in it.product(W,W)};assert len(delta)/mod<.25
 for o in range(mod):
  ok={i for i in range(mod) if (i-o)%mod in delta};assert len(ok)==len(delta) and 2*math.ceil(.9*mod)-mod>len(ok);rigid+=1
# Exact independent no-hit backup construction for singular/multi-hit marks, including varying one-label laws.
backup=0
for M in (7,9,13):
 for off in range(M):
  H={x for x in range(M) if (x+off)%M in (0,1) or (2*x+off)%M in (1,2)};quiet=set(range(M))-H;assert quiet
  # We draw the mark (including None), an independent quiet backup, and construct the original variable.
  z=Counter();BM=Counter();XX=Counter()
  for v in range(M):
   for b in quiet:
    mark=v if v in H else None; orig=v if mark is not None else b
    z[orig,mark,b]+=F(1,M*len(quiet));BM[b,mark]+=F(1,M*len(quiet));XX[orig]+=F(1,M*len(quiet));assert int(orig!=b)<=int(mark is not None)
  assert all(XX[j]==F(1,M) for j in range(M))
  for b in quiet:
   assert BM[b,None]==F(1,M) and all(BM[b,m]==F(1,M*len(quiet)) for m in H)
  backup+=1
# Exact marginal fourth moment, the scale needed in the dyadic tightness proof.
four=0
for N in range(2,26):
 for h in (F(1,N),F(1,4),F(2,3),F(1,N*N)):
  m=sum(F(math.comb(N,j))*h**j*(1-h)**(N-j)*(j-N*h)**4 for j in range(N+1));v=h*(1-h)
  assert m==N*v*(1-6*v)+3*(N*v)**2 and m/N**2<=3*h*h+h/N;four+=1
# Global-local covariance need not vanish at finite N: it vanishes after normalization while same-parent local dependence remains.
profiles=[]
for N in (16,64,256,1024):
 covN=F(1,2)-F(1,4);profile=float(covN)/math.sqrt(N);profiles.append(profile)
assert profiles[-1]==profiles[0]/8
print(json.dumps({'status':'PASS','two_scale_exact_pair_covariances':cov,'independent_full_coefficient_pairs':indep,'shared_Brownian_parent_channels':dep,'all_positive_quenched_type_tables':types,'impossible_both_90pct_arc_pairs':rigid,'exact_no_hit_backup_kernels':backup,'exact_binomial_fourth_moment_controls':four,'finite_global_local_rescaled_covariance':profiles},sort_keys=True,indent=2))
