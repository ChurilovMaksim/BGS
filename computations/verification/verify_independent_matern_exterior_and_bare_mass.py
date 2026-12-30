#!/usr/bin/env python3
"""Independent exact differential-polynomial and normalized Matérn controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations
from math import factorial, prod
import json
import random
import mpmath as mp
rng=random.Random(274153)
counts=Counter()
def det(a):
 if not a:return 1
 return sum((-1)**i*a[0][i]*det([r[:i]+r[i+1:] for r in a[1:]]) for i in range(len(a[0])))
def wedge(ws,d):
 return {sum(1<<j for j in c):v for c in combinations(range(d),len(ws)) if (v:=det([[w[j] for j in c] for w in ws]))}
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def grad_coeff(ell,omega,q):
 # Differentiate a linear polynomial times an exponential recursively, then specialize.
 p0,p1=1,omega
 for _ in range(ell):p0,p1=p1-omega*p0,-omega*p1
 return p0+q*p1
def exp_wedge(blocks,vs,ws,heights):
 d=len(vs[0]);zero=(0,)*d
 vals={(zero,0):1}
 for q,b in blocks:
  for ell in range(b):
   nxt=defaultdict(int)
   for (ex,mask),old in vals.items():
    for idx,v in enumerate(vs):
     a=q*ws[q][idx]*grad_coeff(ell,heights[idx],q)
     if not a:continue
     e=tuple(y+q*x for y,x in zip(ex,v))
     for j,x in enumerate(v):
      if x and not(mask>>j&1):
       nxt[e,mask|1<<j]+=old*a*x*(-1)**((mask>>(j+1)).bit_count())
   vals={k:x for k,x in nxt.items() if x}
   counts['nonzero_sparse_exterior_polynomial_states']+=len(vals)
 return vals
def equal_block_det(q,weights,amplitudes):
 b=len(weights);z=[q*w for w in weights]
 # Explicit Schur/elementary-symmetric alternant, with derivative row constants.
 elementary=sum(prod(x) for x in combinations(z,b-1))+prod(z)
 vand=prod(z[j]-z[i] for j in range(b) for i in range(j))
 row=prod(F((-1)**ell,q**ell) for ell in range(b))
 v=row*prod(amplitudes)*q**b*vand*elementary
 mat=[[q*a*grad_coeff(ell,w,q) for w,a in zip(weights,amplitudes)] for ell in range(b)]
 assert det(mat)==v;counts['exact_confluent_schur_minors']+=1
 return v
for d in (2,3,4):
 for batch in range(5):
  # Both negative coordinates and parallel frequencies are intentional.
  f=tuple(9**j for j in range(d));vs=[tuple(int(i==j) for j in range(d)) for i in range(d)]
  extra=[tuple(2*int(i==0) for i in range(d)),tuple(-int(i==0)+int(i==1) for i in range(d))]
  for v in extra:vs.append(v)
  heights=list(map(lambda v:dot(v,f),vs))
  assert len(set(heights))==len(vs) and min(heights)>0
  vv=sorted(zip(heights,vs));heights,vs=map(list,zip(*vv))
  for ql in ([(1,1)],[(1,2)],[(1,1),(3,1)],[(2,2),(5,1)],[(3,1),(1,2)],[(4,3)],[(7,1),(2,2),(4,1)],[(3,4)]):
   k=sum(b for _,b in ql)
   if k>d:continue
   amps={q:[rng.choice([-3,-2,-1,1,2,3]) for _ in vs] for q,b in ql}
   dps=exp_wedge(ql,vs,amps,heights)
   # Exhaust MIN over every independent support, not a greedy loop.
   independent=[c for c in combinations(range(len(vs)),k) if wedge([vs[i] for i in c],d)]
   legal=sorted(independent,key=lambda c:sum(heights[i] for i in c))
   best=legal[0];assert all(all(i<=j for i,j in zip(best,c)) for c in independent)
   slots={};off=0
   for q,b in sorted(ql,reverse=True):slots[q]=best[off:off+b];off+=b
   groups=[(q,slots[q]) for q,b in ql];assign=[(q,i) for q,c in groups for i in c]
   exp=tuple(sum(q*vs[i][j] for q,i in assign) for j in range(d))
   mins=min(dot(f,e) for e,_ in dps);minimal={e for e,_ in dps if dot(f,e)==mins}
   assert minimal=={exp}
   fac=prod(equal_block_det(q,[heights[i] for i in c],[amps[q][i] for i in c]) for q,c in groups)
   coeff={m:v for (e,m),v in dps.items() if e==exp}
   assert coeff=={m:fac*v for m,v in wedge([vs[i] for q,i in assign],d).items()}
   counts['full_leading_exponent_and_all_signed_wedge_coordinates']+=1
   counts['independent_supports_exhausted']+=len(legal)
   if len(ql)>1:
    rev=exp_wedge(list(reversed(ql)),vs,amps,heights)
    sgn=(-1)**sum(x[1]*y[1] for x,y in combinations(ql,2))
    assert {e:sgn*v for e,v in dps.items()}==rev
    counts['complete_block_order_sign_controls']+=1
 # Strictness matters: two literally identical non-jet readings yield zero two-form.
 amps={1:[1]*len(vs)}
 assert not exp_wedge([(1,1),(1,1)],vs,amps,heights)
 counts['illegal_identical_width_readout_controls']+=1
# Exact positive-density CDF band over T(1±eps), no oscillatory cutoff or midpoint surrogate.
mp.mp.dps=100
def cdf_unnormalized(x,w):return mp.atan2(x,w)+w*x/(w*w+x*x)
for w in map(mp.mpf,('1e-10','0.06','0.8','1','1.7320508075688772','19','1e10')):
 for eps in map(mp.mpf,('0.12','0.003','1e-5','1e-9')):
  exact=cdf_unnormalized(1+eps,w)-cdf_unnormalized(1-eps,w)
  ref=4*w**3*eps/(1+w*w)**2
  ratio=exact/ref
  assert (1+eps)**-4<=ratio<=(1-eps)**-4 and abs(ratio-1)<=12*eps**2
  counts['independent_bare_window_analytic_cdf_controls']+=1
# Underlying positive profile maximizer: use exact rational polynomial factorizations away from the critical point.
for j in range(1,151):
 r=F(j,32);q=r*r; lhs=F(27,256)-r**6/(1+q)**4
 rhs=(q-3)**2*(27*q*q+14*q+3)/(256*(1+q)**4)
 assert lhs==rhs>=0
 counts['exact_all_width_optimality_certificates']+=1
# Prime-primary denominators of every listed gap type, and level separation under integer valuation shifts.
def vp(v,p=41):
 n=0
 while v and v%p==0:v//=p;n+=1
 return n
levels=[]
for n in range(1,11):
 num=[2]+list(range(3,10))+[41**t+j for t in range(1,n) for j in range(9,17)]
 vals={F(a,40*41**(n-1)) for a in num}
 assert all(0<u<1 and vp(u.denominator)==n-1 for u in vals)
 assert not any(vals&z for z in levels);levels.append(vals)
 for v in vals:
  for shift in (-71,-2,0,9,83):
   a=v+shift;assert a-a.numerator//a.denominator==v
   counts['exact_primary_denominator_and_shift_controls']+=1
print(json.dumps(dict(status='PASS',scope='Exact formal exterior-polynomial, frequency conductor and normalized window controls; not a computation of the true fixed-coupling limit.',counts=dict(sorted(counts.items()))),indent=2,sort_keys=True))
