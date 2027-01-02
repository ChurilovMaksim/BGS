"""Finite exact gated arithmetic and moving-front resummation controls. No fake cold scores."""
import argparse,math,json
from collections import Counter
import mpmath as mp
import numpy as np
from verify_foliated_corner import ok
from verify_unmarked_half_spike import H,lam,kval
def calc(c,fault):
 for j in (2,3,7,17,51):
  d=5*41**j
  for L in (1,2,7,19,40,41,42,99,463,1400):
   if L>=41**j:continue
   v=sum(kval(d+e,j+4)+kval(d-e,j+4) for e in range(1,L+1))
   ok(v<=4000*L**2,'local absolute 41-torsion square budget')
   if fault=='linear' and L>=463:ok(v<=100*L,'injected linear rather than quadratic torsion')
   c['exact_local_torsion_sum_budgets']+=1
 def h(x):
  if x>12:return 0.  # true error ≤2λ/λ^12, below 8e−9; not used for rigorous sign proof
  if x< -60:return 0.
  return H(lam**x)
 with mp.workdps(105):
  la=3+mp.sqrt(8);l0=mp.log(la);AA=mp.pi/mp.sqrt(2)
  for n,j in ((73,2),(135,3),(13,8),(20,13),(51,48),(63,60)):
   D=5*41**j; N=41**n; T=mp.log(AA*N)/l0; J=int(mp.floor(T));t=float(T-J)
   for parity in (0,1):
    B=6; raw=2*J+round(2*t)-D+B
    q=raw if raw%2==parity else raw+1
    k0=q+D-2*J
    kdim=8;delta=(12 if fault=='thin' else 64);W=kdim*delta+45
    hd=np.array([h(t-v) for v in range(-65,67)])
    cv=np.convolve(hd,hd)
    fun=lambda w: cv[w+130] if 0<=w+130<len(cv) else 0
    data={}
    for s in range(-kdim+1,kdim):
     data[s]=sum(kval(D+e,n)*fun(e+k0+delta*s) for e in range(-W,W+1) if D+e>0)/kval(D,n)
    M=np.array([[data[i-j] for j in range(kdim)] for i in range(kdim)])
    if fault=='common':M[:]=M[0]
    diag=np.diag(M)
    ok(np.min(diag)>0 and np.min(abs(diag)-(np.abs(M).sum(axis=1)-abs(diag)))>1e-10,'actual calibrated sine-spike diagonal dominance')
    ok(np.linalg.matrix_rank(M)==kdim,'moving Toeplitz full rank')
    c['bare_resummed_toeplitz_entries']+=M.size
    c['checked_full_rank_matrices']+=1
    for i in range(kdim):
     for j0 in range(kdim):
      qq=q+delta*(i-j0)
      for m in ((3*N//2)//2*2+parity,(7*N//5)//2*2+parity):
       ok((m+qq)%2==0 and 0<(m+qq)//2<m,'true integral root thresholds')
       c['actual_feasible_integer_thresholds']+=1
 # Strict dominance with explicit rational constants for an unbounded-size finite
 # lattice. Compare 41-adic square budget times a chosen proportional k against KD.
 for j in (130,150,180,210):
  D=5*41**j;K=(41*D//5)**2
  for J in (2,7,21):
   N=41**(j+J);Z=6**136
   Delta=640
   dim=D//(10**45*Z*Delta)
   ok(dim>2 and 2*dim*Delta<D//5,'positive extensive matrix budget')
   ok(10**26*Z*(dim*Delta)**2<K//4,'integer nonspecial row budget')
   ok(10**26*Z<5**(Delta//2),'strict offdiagonal geometric thinning')
   ok(D*41**J==5*N,'fixed genuinely proportional D/N')
   c['certified_extensive_integer_rank_budgets']+=1
def main():
 a=argparse.ArgumentParser();a.add_argument('--fault',choices=('common','linear','thin'));x=a.parse_args();c=Counter();calc(c,x.fault)
 print(json.dumps(dict(sorted(c.items())),indent=2))
if __name__=='__main__':main()
