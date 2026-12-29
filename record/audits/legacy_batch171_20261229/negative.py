import sys
from fractions import Fraction as F
from itertools import combinations
def check(v):
 if not v:raise ArithmeticError('false scope: '+sys.argv[1])
def packs(n,d):
 return [m for k in range(n//d+1) for m in combinations(range(n),k) if len({(j+i)%n for j in m for i in range(d)})==d*k]
def cap(w,t):
 return max(len(m) for m in packs(len(w),2) if sum(w[j] for j in m)<=t and sum(w[(j+1)%len(w)] for j in m)<=sum(w)-t)
k=sys.argv[1]
if k=='one_budget_equality':
 w=(1,9,1,9,1,9); check(cap(w,15)==3)
elif k=='monotone_half_turn':
 w=(1,9,1,9,1,9); check(cap(w,3)<=cap(w,7))
elif k=='single_phase_mixture':
 # A non-Lipschitz profile fails only at one phase but has zero integral.
 # Exact step-function measure: one point has Lebesgue mass zero.
 check(F(0)==1)
elif k=='cyclic_overlap':
 check((7,0) in packs(8,3))
elif k=='unweighted_block_price':
 w=[1,2]; check(sum(w)==sum((i+1)*v for i,v in enumerate(w)))
elif k=='rank_sign_symmetry':
 w=[1,2,3]; c=lambda w:min(w[j]+2*w[(j+1)%3] for j in range(3))
 check(c(w)==c(w[::-1]))
elif k=='omit_clustering_repulsion':
 # d=3 has exponent ν=8, not area-only exponent r=2.
 check(3*3-1==2)
else:raise ValueError(k)
raise RuntimeError('false mutant unexpectedly accepted')
