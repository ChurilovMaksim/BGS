"""Finite exact fractional mass edits, true band pair functional and rate budgets."""
import math,json,sys
from fractions import Fraction
import numpy as np
rng=np.random.default_rng(20270102); counts={};maxima={}
def check(label,error,tol=0.0):
 e=float(abs(error))
 if not math.isfinite(e) or e>tol:raise RuntimeError(f"{label}:{e}>{tol}")
 counts[label]=counts.get(label,0)+1; maxima[label]=max(e,maxima.get(label,0))
for K in range(1,65):
 for n in range(0,513):
  old=min(Fraction(1),Fraction(K,n)) if n else Fraction(0)
  new=min(Fraction(1),Fraction(K,n+1))
  diff=n*abs(old-new)+new
  check("exact_fractional_bin_insertion",max(Fraction(0),diff-2))
  check("exact_cap_mass",max(Fraction(0),(n+1)*new-K))
def w(m,n):return 16*np.maximum(0,1-4*np.abs(np.asarray(m)/n-1.5))**2
def J(n,x):
 ms=np.arange(0,2*n+1);ww=w(ms,n)
 return np.sum(ww*np.exp(2j*np.pi*x[...,None]*ms/n),axis=-1)/n
def frac(n,x,K):
 bins=np.floor(x%n).astype(int);C=np.bincount(bins,minlength=n)
 return np.minimum(1,K/np.maximum(C[bins],1)),C
def V(n,x,v):
 return float(np.sum(J(n,x[:,None]-x[None,:])*v[:,None]*v[None,:]).real/n)
for n in [8,17,31,64]:
 j=np.minimum(np.arange(n),n-np.arange(n));S=np.sum(512/(1+j*j))
 for mode in range(5):
  for rep in range(8):
   x=rng.uniform(0,n,n)
   if mode:x[:mode*n//5]=rng.uniform(.01,.99,mode*n//5)
   vm=V(n,x,np.ones(n)); xp=x.copy(); xp[rep%n]=rng.uniform(0,n)
   for K in [1,2,4,8]:
    a,C=frac(n,x,K);b,D=frac(n,xp,K); vc=V(n,x,a); vd=V(n,xp,b)
    # Exact atomic variation bound ignoring cancellation of coincident coordinates.
    j=rep%n; mask=np.arange(n)!=j; tv=np.sum(abs(a[mask]-b[mask]))+a[j]+b[j]
    check("actual_replacement_weighted_TV",max(0,tv-4),1e-10)
    check("actual_fractional_kernel_edit",max(0,abs(vc-vd)-8*K*S/n),1e-10)
    check("actual_fractional_deletion",max(0,abs(vm-vc)-2*S*np.sum(C[C>K]**2)/n),1e-10)
def L(e):
 u=math.log(2/e);return 1+u/math.log(2+u)
for j in range(1,200):
 e=2**(-j);K=math.ceil(10*math.sqrt(L(e)))
 check("uniform_loglog_tail_budget",max(0,math.log(2/e)-K*K*math.log(2*K)/10))
for n_exp in range(10,27):
 n=2**n_exp
 for r in [1, int(n**.2), int(n**.38)]:
  a=(r*r+1)*math.log(2*n)/n
  if a>=.05:continue
  eps=math.sqrt(a*L(a))
  check("inverse_deviation_L_order",max(0,L(eps)-L(a)))
  check("net_entropy_budget",max(0,a*n - eps*eps*n/L(eps)),1e-8)
if "--bad" in sys.argv:check("intentional_refusal",1)
print(json.dumps({"total":sum(counts.values()),"counts":counts,"max_error":maxima,"status":"PASS"},indent=2,sort_keys=True))
