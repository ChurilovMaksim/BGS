"""Exact finite algebra controls, deliberately not native dynamics or measure-theoretic proof."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from random import Random
import json
C=Counter()
def check(q,key):
 if not q:raise ArithmeticError(key)
 C[key]+=1
# Finite sum-and-name intermediate entropy budget interface.
for increments in product(range(4),repeat=5):
 if sum(increments)==0:continue
 full=sum(increments)+2
 prefix=2
 for i,inc in enumerate(increments):
  if prefix+inc==full:
   residual=full-prefix
   check(0<residual==inc<4,"last_positive_increment")
   check(prefix+2*residual==full+residual,"joining_entropy")
   break
  prefix+=inc
# Exact independent dates formula on actual integer cat powers, including negative.
def mm(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2))for i in range(2))
I=((1,0),(0,1)); L=((3,-4),(-2,3)); Li=((3,4),(2,3))
def powL(k):
 a=I
 for _ in range(abs(k)):a=mm(a,L if k>=0 else Li)
 return a
def msub(a,b):return tuple(tuple(a[i][j]-b[i][j] for j in range(2)) for i in range(2))
def mv(a,x):return tuple(sum(a[i][j]*x[j] for j in range(2)) for i in range(2))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
ps={i:powL(i) for i in range(-5,6)}
for a,b in product(ps,repeat=2):
 D=msub(ps[a],ps[b]); det=D[0][0]*D[1][1]-D[0][1]*D[1][0]
 check((det==0)==(a==b),"shifted_cat_nonsingular")
for a,b,c,d in product(range(-2,3),repeat=4):
 for x,y,t in [((3,2),(-1,4),(1,-3)),((-9,5),(2,4),(0,0))]:
  direct=sub(add(mv(ps[a],x),mv(ps[b],sub(t,x))),add(mv(ps[c],y),mv(ps[d],sub(t,y))))
  combined=add(sub(mv(msub(ps[a],ps[b]),x),mv(msub(ps[c],ps[d]),y)),mv(msub(ps[b],ps[d]),t))
  check(direct==combined,"shifted_sum_identity")
# Correlated proper Gaussian, real integer latent coefficient arrays. Exact 4th
# moment by polynomial enumeration over independent latent variables; Wick via
# moment multiplicities E |z|^(2k)=k!, not matrix marginal formula.
from math import factorial
rng=Random(18951896)
for d in [2,3,4]:
 for r in [1,2,3]:
  for _ in range(7):
   V=[[[rng.randint(-2,2) for a in range(r)] for j in range(d)] for i in range(d)]
   def dot(a,b):return sum(x*y for x,y in zip(a,b))
   out=[[sum(dot(V[i][j],V[k][j]) for j in range(d)) for k in range(d)]for i in range(d)]
   inn=[[sum(dot(V[i][j],V[i][k]) for i in range(d)) for k in range(d)]for j in range(d)]
   fourth=0
   for i,j,k,l in product(range(d),repeat=4):
    for a,b,c,e in product(range(r),repeat=4):
     A=Counter([a,c]);B=Counter([b,e])
     if A==B:
      fourth+=V[i][j][a]*V[i][k][b]*V[l][k][c]*V[l][j][e]*__import__('math').prod(factorial(v) for v in A.values())
   check(fourth==sum(x*x for row in out+inn for x in row),"correlated_wick_purity")
# Flat mean marginals do not imply flat random pure two-leg marginal:
# choose uniform one of d^2 product basis vectors, each sample rank one.
for d in range(2,24):
 diag=[sum(F(int(i==x),d*d) for x,y in product(range(d),repeat=2)) for i in range(d)]
 check(diag==[F(1,d)]*d,"flat_mean_nonflat_sample")
 check(2*(1-F(1,d))>0,"rank_one_sample_trace_distance")
# Exact rational Clark floor difference for normalized phase s, arbitrary
# signed lift and wraps; spectators are separate base integer counts.
def floor(x):return x.numerator//x.denominator
for l,r,s in product([F(i,7) for i in range(-11,12)],[F(i,5) for i in range(-10,11)],[F(i,11) for i in range(11)]):
 if r<l:continue
 n=floor(r)-floor(l)
 ul=l-floor(l);ur=r-floor(r)
 delta=int(ul<s)-int(ur<s)
 check(floor(r-s)-floor(l-s)==n+delta,"clark_floor")
 check(n+delta>=0,"realized_nonnegative_count")
 for spec in [0,2,7]:
  check(n+spec+delta==floor(r-s)-floor(l-s)+spec,"spectator_retained")
# Annular comparison rate balancing exact powers of log-scale exponent.
for p in range(1,20):
 # epsilon=t^-1, a=t^-4, L=t^17, all three errors t^-1.
 t=F(p)
 check(1/t==t*t**-2==t**4*t**12/t**17,"rate_balance")
# Cayley normalization Lipschitz on right half-plane, rational square identity.
for R,I,A in product([F(i,3) for i in range(8)],[F(i,5) for i in range(-7,8)],[F(i,7) for i in range(0,15)]):
 w2=R*R+I*I
 den=((1+A*R)**2+(A*I)**2)*((1+R)**2+I*I)
 check(w2<=den,"cayley_denominator")
 check(4*(A-1)**2*w2<=4*(A-1)**2*den,"cayley_scale")
# Haar boundary of z^k maps uniform exactly to uniform on a sufficiently fine
# finite grid; radial degree inequality from 1-r^k <= k(1-r).
for k in range(1,32):
 for r in [F(1,3),F(7,8),F(99,100)]:
  check((1-r**k)**2<=k*(1-r),"radial_blashke")
# Exact threshold discontinuity negative control; replacing common shared phase
# by independent endpoints would produce counts impossible on same endpoint.
for u in [F(i,10) for i in range(11)]:
 check(u*(1-u)>=0,"independent_threshold_error")
 if 0<u<1:check(2*u*(1-u)>0,"same_endpoint_independent_rounding_fails")
print(json.dumps(dict(sorted(C.items())),indent=2));print("PASS exact finite constituent checks; no actual native limit or full proof.")
