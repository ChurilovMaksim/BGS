if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite physical Blaschke and unheated Cauchy tests for the equation of state."""
from fractions import Fraction as F
import itertools, json, math
from collections import Counter
import numpy as np
C=Counter();E=Counter()
def ok(k,v):
    if not v:raise RuntimeError(k)
    C[k]+=1
def near(k,z,tol):
    E[k]=max(E[k],abs(float(z)));ok(k,abs(z)<tol)
# Same finite probability/bistochastic shift: every rational conditioning row including atoms.
for n in range(2,8):
  for vals in itertools.product(range(3),repeat=n):
    vs=[F(i+1,3) for i in vals];base=sum(vs,F(0))/n
    for u in [F(3,5),F(4,5)]:
      a=sum(min(u,v) for v in vs)
      new=[(2*vs[k]+vs[(k+1)%n]+3*vs[(k-1)%n])/6 for k in range(n)]
      ok('exact_clipped_positive_convolution',sum(min(u,v) for v in new)>=a)
      ok('exact_signed_density_identity',sum(abs(v-base) for v in vs)==2*sum(base-min(base,v) for v in vs))
for N in [7,15,31,43]:
  for kind in ['regular','ragged','collapsed']:
    if kind=='regular':a=2*np.pi*np.arange(N)/N
    elif kind=='ragged':a=np.r_[np.zeros(N//3),2*np.pi*np.arange(N-N//3)/(N-N//3)]
    else:a=np.zeros(N)
    m=8192;zz=np.exp(2j*np.pi*(np.arange(m)+.71)/m)[:,None]*np.exp(1j*a)[None,:]
    u0=.87
    def rho(r):
      q=np.exp(-r/N);return np.mean((1-q*q)/(abs(1-q*zz)**2),axis=1)
    old=0.
    for beta in [3.,7.,13.,31.,71.]:
      r=beta/2;q=np.exp(-r/N)
      # Direct circle boundary samples of the *whole inner* determinant, not the Laplace formula.
      z=np.prod((q-zz)/(1-q*zz),axis=1)
      hf=np.fft.fft(z)/m
      mass=abs(hf)**2; j=np.arange(m)
      near('finite_mass',mass.sum()-1.,2e-10)
      if beta>=7:
        near('finite_degree',j@mass/N-1.,2e-9)
      rr=rho(r)
      near('literal_density_mean_one',rr.mean()-1,1e-10)
      current=float(np.mean(np.minimum(u0,rr)))
      ok('actual_Cauchy_Jensen_monotonicity',current>=old-1e-12);old=current
      for A in [1,2,3,5,7,9]:
        if 2*A>beta:continue
        lh=np.exp(-A*j/N)@mass
        ql=np.exp(-(beta-A)/(2*N));qh=np.exp(-(beta+A)/(2*N))
        ld=np.mean(np.exp(-A+2*np.sum(np.log(abs(1-ql*zz))-np.log(abs(1-qh*zz)),axis=1)))
        near('whole_inner_vs_determinant_Laplace',lh-ld,3e-10)
        ok('direct_comparison_lipschitz_bound',abs(lh-np.mean(np.exp(-A*rr)))<=A*A/beta+1e-9)
      for u in [.31,.73,1.,1.21,1.71]:
        sur=np.minimum(u,j/N)@mass
        ok('unheated_survival_Haar_cap',sur<=min(u,1)+2e-8)
        d=min(u,1)-np.mean(np.minimum(u,rr))
        if u==1:near('literal_L1_test',2*d-np.mean(abs(rr-1)),2e-10)
# Independent classification: piecewise exact trapezoid for density mixtures, canonical support starts at 5/4.
Ilist=[[F(0),F(1)],[F(3,4),F(5,4)],[F(7,8),F(9,8)],[F(1,2),F(3,2)],[F(0),F(2)],[F(1),F(1)]]
for I in Ilist:
  rho=sum(I)/len(I)
  for u in [F(5,4)+F(k,40) for k in range(21)]:
    defect=1-sum(min(u,v) for v in I)/len(I)
    ok('canonical_defect_exact',defect==1-rho+sum(max(0,v-u) for v in I)/len(I))
  ok('touching_band_single_test',((sum(min(F(1),v) for v in I)==len(I))==all(v==1 for v in I)))
# Absolute-power coeff budget of independently convolved L-fold Bernstein monomials.
for L in range(1,25):
 total=sum(math.comb(L,j)*2**(L-j) for j in range(L+1));ok('bernstein_budget',total==3**L)
print(json.dumps({'counts':dict(sorted(C.items())),'total':sum(C.values()),'numerical_max_errors':dict(sorted(E.items())),'scope':'finite clipped-convolution, density and true radial-coefficient tests; no proof of limiting order exchanges'},sort_keys=True,indent=2))
