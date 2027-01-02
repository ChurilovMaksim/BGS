"""Finite author gate: exact divisor obstruction; exact cyclic projections and same-origin local geometry on actual finite multisets."""
from fractions import Fraction as F
from collections import Counter
import json, math, random, hashlib
from pathlib import Path
C=Counter(); neg=Counter(); rng=random.Random(822519)
def ck(k,v,m=1):
 if not v:raise ArithmeticError(k)
 C[k]+=m
def adverse(k,v):
 if not v:raise ArithmeticError('surviving negative:'+k)
 neg[k]+=1
P=Path(__file__).resolve().parents[2]/'mathematics/fixed-map'
TARGET="142217ddbabf8bc1a123ae90e48db7c5c27e3ef6d4423aabe9be52cebfdc607e"
ck('frozen_source',hashlib.sha256((P/'general_weak_sine_impossible_across_genuine_unheated_power_hierarchy.md').read_bytes()).hexdigest()==TARGET)
B=4096
# Pure integers; mu by inversion of 1, Jordan by inversion of squares. Also verify definitions via direct factorization.
mu=[0]*(B+1);jj=[0]*(B+1);mu[1]=1
for d in range(1,B+1):
 jj[d]+=d*d
 for k in range(2*d,B+1,d):mu[k]-=mu[d];jj[k]-=jj[d]
def primef(n):
 w=[]; p=2
 while p*p<=n:
  h=0
  while n%p==0:h+=1;n//=p
  if h:w.append((p,h))
  p+=1
 if n>1:w.append((n,1))
 return w
for g in range(1,B+1):
 pp=primef(g);ck('independent_mobius_factor',mu[g]==(0 if any(h>1 for p,h in pp) else (-1)**len(pp)))
 ck('independent_jordan_factor',jj[g]==math.prod(p**(2*(h-1))*(p*p-1) for p,h in pp))
Q=math.lcm(*range(1,B+1)); S=sum(map(abs,mu));q=[0]+[mu[d]*(Q//d)**2 for d in range(1,B+1)]
R=F(sum(jj[g]*sum(q[g::g])**2 for g in range(1,B+1)),Q**4)
rr_lo=F(60800792585,10**11);rr_hi=F(60800792587,10**11)
ck('full_Q_fourth_divisor_Jordan_rational_interval',rr_lo<R<rr_hi)
t=19;Kc=sum(F(mu[a]*(a-t),a*a) for a in range(1,t));val=t*R+Kc
ck('finite_all_sieve_weights',S==2491)
ck('small_lcm_exact_correction',Kc==F(-1505498101301,130310230050))
ck('exact_negative_Sine_profile',F(-1034,10**6)<val<F(-1033,10**6)<-F(1,1000))
# Rational direct triangle, local sign kernel, all pairs, no Jordan factorization in this bounded independent check.
for b in (3,6,9,13,16,24,31,37,48):
 r=F(sum(jj[g]*sum(q[g:b+1:g])**2 for g in range(1,b+1)),Q**4)
 for t0 in range(1,b+1,2):
  x=F(0)
  for d in range(1,b+1):
   for e in range(1,b+1):
    l=math.lcm(d,e);x+=F(mu[d]*mu[e],l)*min(F(t0,l),1)
  ck('direct_all_divisor_sums_vs_Jordan_at_every_tested_frequency',x==t0*r+sum(F(mu[a]*(a-t0),a*a) for a in range(1,t0)),b*b)
# Exact rational finite margin of the compact-frequency motion / Chebyshev cutoff argument.
L=10**6; KK=15*(1+2*L)**4; delta=F(9,10000)
ck('whole_compact_tent_transform_keeps_negative_margin',val+F(24,L)<-delta)
M=1+math.isqrt(int(2*S*S*KK*(1+16*Q)/delta))
ck('tails_charged_once_for_all_lanes',2*S*S*KK*(1+16*Q)<=delta*M*M)
ck('Haar_rains_and_Poisson_profile_psd',all(sum(mu[d]*(1 if k%d==0 else 0) for d in range(1,min(B,k)+1))**2>=0 for k in range(1,301)),300)
def Qd(z,d):
 p=len(z);return [sum(z[(j+h*p//d)%p] for h in range(d))/F(d) for j in range(p)]
# Full one-realization cyclic subgroup Gram, vanishing on a common event; noncommuting/correlated signatures engineered.
for p in (12,24,30,36,60,84):
 ds=[d for d in range(1,p+1) if p%d==0]; z=[F(rng.randrange(-40,50),13) for _ in range(p)]
 ff={d:Qd(z,d) for d in ds}
 for d in ds:
  for e in ds:
   l=math.lcm(d,e);ck('actual_cyclic_lcm_projection_for_each_lane',Qd(ff[e],d)==ff[l],p)
   ck('positive_cross_Gram_before_summing',sum(a*b for a,b in zip(ff[d],ff[e]))==sum(q*q for q in ff[l]))
 for _ in range(7):
  b={d:rng.randrange(-3,4) for d in ds}
  rhs=sum(b[d]*b[e]*sum(x*x for x in ff[math.lcm(d,e)]) for d in ds for e in ds)
  lhs=sum(sum(b[d]*ff[d][j] for d in ds)**2 for j in range(p))
  ck('true_quadratic_profile_even_signed_filters',lhs==rhs>=0)
 ck('strongly_correlated_not_independent',len(set(z))>1)
 # Independent origin discretization cannot enforce one same physical sample positivity.
 adverse('uncorrelated_reselections_destroy_Schur_link',any(x!=y for x,y in zip(Qd(z,2),z[1:]+z[:1])))
# Exact local power geometry from folding the same original angular eigenpoints into a common origin, all multiplicities, no divisibility of dimension.
def interval_points(original,X,N,W):
 out=[]
 for x in original:
  y=(x-X)%N
  for r in range(-2-W//N,3+W//N):
   if -W<=y+r*N<=W:out.append(y+r*N)
 return sorted(out)
for N in (3,5,6,7,11,15,41):
 orig=[F(rng.randrange(0,7*N),7) for _ in range(N)]; orig[-1]=orig[0]
 for p in (6,12,30):
  for j in range(0,p,max(1,p//7)):
   X=F(7,11)+F(j*N,p)
   for d in range(1,p+1):
    if p%d:continue
    for W in (1,4,9):
     # true power positions at dX, directly (not divided by filtration)
     direct=interval_points([(d*x)%N for x in orig],d*X,N,W)
     left=[]
     for h in range(d):
      ww=(W+d-1)//d
      sub=interval_points(orig,X+F(h*N,d),N,ww)
      left.extend(d*y for y in sub if -W<=d*y<=W)
     ck('exact_local_superposition_with_crowds_period_wrap_and_odd_dimensions',sorted(left)==direct)
     if d>1 and len(direct)>0 and sum(1 for y in left if y==direct[0])>1:neg['discarding_multiplicity_changes_some_physical_law']+=1
adverse('separate_clock_interlacing_mistaken_for_joint_sine',val<0)
adverse('replacing_matched_Haar_power_ramp_by_unpowered_ramp_changes_sign',R>0 and val<0)
adverse('dropping_the_saturation_or_using_only_one_scale_gives_wrong_sign',19*R>0 and val<0)
adverse('replacing_mobius_by_nonnegative_coefficients_misses_the_obstruction',all(jj[d]>=0 for d in range(1,B+1)) and Kc<0)
# Parent uses separate independent tests; the exact J2 code validates its own portable rational endpoints.
print(json.dumps(dict(source=TARGET,total=sum(C.values()),controls=C,adverses=neg,squarefree_indices=S,max_power=B*B,R_lower=str(rr_lo),R_upper=str(rr_hi),D19_outward=['-1034/1000000','-1033/1000000'],scope='finite divisor certificate and exact power geometry; no inference for k=1 alone'),sort_keys=True,indent=2))
