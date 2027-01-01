#!/usr/bin/env python3
"""Finite arithmetic and LP-vertex controls; actual native spectral inputs are analytic."""
import json, math
from fractions import Fraction as F
from collections import Counter
import numpy as np
from scipy.optimize import linprog
rng=np.random.default_rng(20270101)
counts=Counter(); errs={}
def req(name,condition):
 if not condition: raise RuntimeError(name)
 counts[name]+=1
def ck(name,a,b,tol):
 e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
 if not np.isfinite(e) or e>tol: raise RuntimeError(f'{name}; {e} > {tol}')
 counts[name]+=1; errs[name]=max(errs.get(name,0.),e)

# Exact rational high-window leading phase cancellation without divisibility.
for N in [41,1681,68921]:
 for rho,t in [(F(5,41),F(0)),(F(1,2),F(-1,2)),(F(3,41),F(1))]:
  g=rho*N+t; req('integer_exact_fold',g.denominator==1);g=int(g)
  alphas=[F(0),F(1,2),F(5,41),F(3,2),F(-7,4)]
  q=math.lcm(*[(a/rho).denominator for a in alphas])
  for a in alphas:
   for s0 in range(-4,5):
    m=round(float(a*N))+s0; s=F(m)-a*N; sig=s-(a/rho)*t
    for u0 in range(-6,7):
     u=q*u0
     dd=F(m*u,g)-sig*u/g
     req('exact_leading_phase_integral',dd.denominator==1 and dd==(a/rho)*u)

# Synthetic but exact same-basis folded operation and numerical LP extreme
# controls for both Pell and half base folds. Nondivisible L, q, g explicit.
for N in [1681,3363,5043]:
 for case in range(4):
  # for multiples of 41 use T, otherwise use exact half.
  rho,t=(F(5,41),F(0)) if N%41==0 and case%2==0 else (F(1,2),F(-1,2))
  g=int(rho*N+t); H=2+(case%2); L=3+(case%3)
  alphas=[F(0),F(1,2),F(5,41),F(3,2)]
  q=math.lcm(*[(a/rho).denominator for a in alphas]);
  windows={}
  for a in alphas:
   for m in range(math.ceil(a*N-H),math.floor(a*N+H)+1): windows[m]=a
  mm=sorted(m for m in windows if m!=0); d=1+2*len(mm)
  theta=np.sort(rng.uniform(0,2*np.pi,size=N));lam=np.exp(1j*theta)
  h=np.floor(g*theta/(2*np.pi)).astype(np.int64); rr=h%q; bb=((h-rr)//q)%L
  a=np.array([np.ones(N)] + [z for m in mm for z in [np.cos(m*theta),np.sin(m*theta)]])
  rhs=a@(bb/L)
  R=linprog(rng.normal(size=N),A_eq=a,b_eq=rhs,bounds=(0,1),method='highs')
  req('LP_finds_vertex',R.success)
  x=R.x; frac=(x>1e-7)&(x<1-1e-7)
  req('LP_fractional_count',sum(frac)<=d)
  ck('LP_linear_constraints',a@x,rhs,1e-6)
  u=q*(bb-L*np.rint(x).astype(np.int64)); total=int(np.sum(u));
  req('integer_total_shift_multiple',total%q==0)
  fix=abs(total)//q; req('bounded_number_of_corrections',fix<=d*L and fix<N)
  inds=rng.choice(N,size=fix,replace=False)
  if total: u[inds]-=int(np.sign(total))*q
  bad=np.zeros(N,dtype=bool);bad[inds]=True
  req('exact_determinant_sum',sum(u)==0)
  req('shift_bounded',np.max(np.abs(u))<=q*(L+1))
  newh=h-u
  req('exact_comb_tooth_residue',np.all((newh[~bad]-rr[~bad])%(q*L)==0))
  req('few_comb_teeth',len(np.unique(newh[~bad]%g))<=g/L+2*q)
  req('all_rounded_linear_constraints',np.max(np.abs(a@u)) <= 2*q*d*L+1e-4)
  lap=lam*np.exp(-2j*np.pi*u/g)
  ck('exact_fold_matrix_eigenphases',lap**g,lam**g,2e-10)
  req('sample_simple_after_rounding',len(np.unique(np.round(lap,10)))==N)
  for m in mm:
   s=F(m)-windows[m]*N; sig=s-(windows[m]/rho)*t
   actual=lap**m-lam**m
   short=lam**m*(np.exp(-2j*np.pi*float(sig)*u/g)-1)
   ck('long_phase_short_residual_identity',actual,short,3e-10)
   trace_bound=2*np.pi*abs(float(sig))/g*2*q*d*L + (2*np.pi*float(sig)/g)**2 * np.sum(u**2)/2
   req('unnormalized_selected_trace_bound',abs(sum(actual))<=trace_bound+2e-8)
print(json.dumps({'status':'PASS','checks':dict(counts),'max_error':errs,'total':sum(counts.values())},sort_keys=True,indent=2))
