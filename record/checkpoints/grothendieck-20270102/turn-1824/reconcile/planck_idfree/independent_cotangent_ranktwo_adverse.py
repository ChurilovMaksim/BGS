"""Finite conditional spectral-algebra tests, no native asymptotic numerical claim."""
from decimal import Decimal as D, localcontext
import numpy as np,json
rng=np.random.default_rng(20270102+177)
checks={}
def ck(k,ok):
  if not ok: raise AssertionError(k)
  checks[k]=checks.get(k,0)+1
# Noncontiguous finite fibers and exact normalized g(0)=0 weight:
# include zero rows and unequal orbit cardinalities. Naive counting is wrong.
g=lambda x:x/(1+abs(x))
for n in (3,17,51,127):
 for j in range(13):
  group=rng.integers(0,max(2,n//6),size=n)
  w=rng.uniform(0,4,n);w[rng.random(n)<.4]=0
  b=np.sqrt(w);M=(group[:,None]==group[None,:])*np.outer(b,b)
  S=np.array([w[group==p].sum() for p in group]);valid=S>0
  ref=np.sum(w[valid]/S[valid]*g(S[valid]))
  ck('arbitrary_fiber_weighted_trace',abs(np.sum(g(np.linalg.eigvalsh(M)))-ref)<1e-10)
  # Rank-one positive update: all but one eigenvalue interlace, no finite positive-mode cap needed.
  for amplitude in (0.,1.,1e2,1e4):
   l=amplitude*(rng.normal(size=n)+1j*rng.normal(size=n))/np.sqrt(n)
   R=np.outer(l,l.conj())-M
   eig=np.linalg.eigvalsh(R);baseline=np.linalg.eigvalsh(-M)
   ck('positive_mode_count',np.count_nonzero(eig>1e-6)<=1)
   # Bounded g with Lip 1; difference bounded by 2||g||∞ + ||M||op
   ck('bounded_test_signed_interlace',abs(sum(g(eig))-sum(g(baseline)))<=2+np.linalg.norm(M,2)+1e-6)
# Huge A,B: unbounded positive component not controlled by exact negative mass shape.
with localcontext() as ctx:
 ctx.prec=250
 for t in (D('.25'),D(1),D('1.75')):
  for A in tuple(D(10)**i for i in (-9,0,9,40,80))+(D(0),):
   for B in tuple(D(10)**i for i in (-9,0,9,40,80))+(D(0),):
    delta=A+B-t; root=(delta*delta+4*t*B).sqrt()
    lm=(delta-root)/2; lp=(delta+root)/2
    if delta>0: 
      stable=-(2*t*B)/(root+delta)
      ck('stable_formula',abs(stable-lm)<=D('1e-150')*(1+abs(lm)))
    ck('exact_trace_determinant',abs(lm+lp-delta)<=D('1e-150')*(1+abs(delta)) and abs(lm*lp+t*B)<=D('1e-80')*(1+t*B))
    ck('negative_mass_interval',-t-D('1e-150')<=lm<=D('1e-150'))
# A wildly different e0 projection can leave A+B and negative mass benchmark close only
# in specific edge cases; A,B remain independent unknown native quantities.
print(json.dumps({'status':'PASS bounded structural checks only','counts':checks,'total':sum(checks.values())},sort_keys=True))
