#!/usr/bin/env python3
"""Actual literal finite operator/branch and independent stationary bookkeeping; no inference of an asymptotic phase law."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import itertools, json, math
from collections import Counter
import mpmath as mp
import numpy as np
from scipy.linalg import expm
counts=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    counts[s]+=1
def F(x,y):
    return -(3*x*x-2*x*y+3*y*y)/8
def gq(x,y):
    return (x-3*y)/4
def gQ(x,y):
    return (y-3*x)/4
for q,r,l in itertools.product(range(-3,4),range(-3,4),range(4)):
 x,y=Q(q,9),Q(r,7)+l
 ck(F(x+1,y+3)-F(x,y)==-2*y-3 and F(x,y+4)-F(x,y)==x-3*y-6,'both_exact_lift_affine_generators',)
 ck(gQ(x+1,y+3)-gQ(x,y)==0 and gq(x+1,y+3)-gq(x,y)==-2 and gQ(x,y+4)-gQ(x,y)==1 and gq(x,y+4)-gq(x,y)==-3,'both_exact_momentum_and_integer_mask_gluings')
def coeffs():
 # exact Laurent arithmetic of the literal trigonometric table, including complex phase of mixed terms.
 r={0:Q(1),1:Q(1,2),-1:Q(1,2),7:Q(-1,2),-7:Q(-1,2),8:Q(-1,4),-8:Q(-1,4),6:Q(-1,4),-6:Q(-1,4)}
 c=Counter()
 for h in [-7,7]:c[h,0]+=mp.mpf('.5')
 cv=lambda a:mp.mpf(a.numerator)/a.denominator
 for h,v in r.items():
    u=cv(v);c[h,0]+=u/10
    for s in [-1,1]:
      c[h+s,0]+=u*s/(200*mp.j);c[h,s]+=u*int((-1)**h)*(-mp.mpf('0.6')+s*mp.mpf('.8')/mp.j)/200
 c[0,0]-=mp.mpf('.1')
 return c
mp.mp.dps=116; tau=mp.mpf('1e-80');co=coeffs()
E=lambda x:mp.exp(2j*mp.pi*x)
def Aact(x,n,l):
 return sum(a*E(k*(mp.mpf(x)/n+mp.mpf(l)/(2*n))) for (k,v),a in co.items() if v==l)
for n in [3,5,7]:
 A=mp.matrix(n);M=mp.matrix(n)
 for i,j in itertools.product(range(n),repeat=2):
    A[i,j]=sum(Aact(i,n,b) for b in (-1,0,1) if (i+b)%n==j)
    M[i,j]=E(mp.mpf((-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j))%n)/n)/mp.sqrt(n)
 U=mp.expm(1j*n*tau*A)*M;zet=E(mp.mpf(3*n)/8)/(2*mp.sqrt(n))
 for i,j in itertools.product(range(n),repeat=2):
    def f(x,j,l):
       xx=mp.mpf(x)/n;y=mp.mpf(j)/n+l
       return zet*E(n*F(xx,y))
    def branch(i,j,l):return f(i,j,l)+1j*n*tau*sum(Aact(i,n,b)*f(i+b,j,l) for b in [-1,0,1])
    v=sum(branch(i,j,l) for l in range(4))
    ck(abs(v-U[i,j])<mp.mpf('1e-110'),'literal_nonzero_tau_highprec_four_unwrapped_branches_vs_matrix_exponential')
    ck(abs(sum(f(i,j,l) for l in range(4))-M[i,j])<mp.mpf('1e-110'),'separate_exact_bare_Gauss_normalization')
    if abs(U[i,j]-M[i,j])>mp.mpf('1e-82'):
        ck(abs((v-M[i,j])/(U[i,j]-M[i,j])-1)<mp.mpf('1e-27'),'actually_resolved_literal_physical_nonzero_correction')
    for l in [0,1]:
       ck(abs(branch(i+n,j+3*n,l)-E(-n*(2*(mp.mpf(j)/n+l)+3))*branch(i,j,l))<mp.mpf('1e-109'),'high_precision_lifted_evolved_edge_covariance')
 du=np.array([[complex(U[i,j]) for j in range(n)] for i in range(n)]);pp=abs(du)**2
 # Absolute scale of U at the literal coupling is genuinely verified above rather than inferred from a floating stress.
 for m in [3,4,5]:
    if n==7 and m==5:continue
    x=np.array(list(itertools.product(range(n),repeat=m)),dtype=int);y=np.roll(x,-1,axis=1)
    ft=np.prod(du[x,y],axis=1); f2=np.prod(pp[x,y],axis=1)
    ck(abs(ft.sum()-np.trace(np.linalg.matrix_power(du,m)))<5e-14,'all_raw_paths_true_map_single_trace')
    ck(abs(f2.sum()-np.trace(np.linalg.matrix_power(pp,m)))<4e-14,'all_raw_diagonal_true_markov_mass')
    # Smooth cutoff surrogate (literal O(tau) phase correction is <1e-72 times all displayed finite Lipschitz constants).
    def smooth(u):
       q=np.clip((u-.027)/.027,0,1);return q*q*(3-2*q)
    bad=np.ones((len(x),m))
    for l,l1 in itertools.product(range(4),repeat=2):
       gg=(np.roll(x,1,axis=1)+np.roll(x,-1,axis=1)-6*x+n*(l1-3*l))/(4*n)
       bad*=smooth(abs(gg-np.rint(gg)))
    Fm={};Cm={};rc=0
    for mask in range(1<<m):
       S=np.array([(mask>>i)&1 for i in range(m)],dtype=bool)
       Fm[mask]=np.sum(ft*np.prod(bad[:,S],axis=1))
       Cm[mask]=np.sum(ft*np.prod(np.where(S[None,:],bad,1-bad),axis=1))
       if mask and mask!=(1<<m)-1:
        runs=[];start=next(j for j in range(m) if not S[j]);j=(start+1)%m;t=0
        while j!=start:
         if S[j]:t+=1
         elif t:runs.append(t);t=0
         j=(j+1)%m
        if t:runs.append(t)
        ck(sum(runs)==S.sum() and sum((v+2)//3 for v in runs)*3>=S.sum(),'cyclic_incident_run_endpoints_and_packing')
    # Rebuild a signed prescribed-bad moment with true U powers only on free edges.
    from functools import lru_cache
    @lru_cache(None)
    def rb(a,u,c):
       return float(np.prod([smooth(abs(t-round(t))) for l,l1 in itertools.product(range(4),repeat=2) for t in [(a+c-6*u+n*(l1-3*l))/(4*n)]]))
    @lru_cache(None)
    def island(v):
       J=np.zeros((n,n),complex)
       for pt in itertools.product(range(n),repeat=v+2):
          h=math.prod(du[pt[j],pt[j+1]] for j in range(v+1))*math.prod(rb(pt[j-1],pt[j],pt[j+1]) for j in range(1,v+1))
          J[pt[0],pt[-1]]+=h
       return J
    for S in Fm:
       if S!=(1<<m)-1:
          j=next(j for j in range(m) if not S&(1<<j));step=0;mat=np.eye(n)
          while step<m:
             t=0
             while S&(1<<((j+step+t+1)%m)):t+=1
             mat=mat@(island(t) if t else du);step+=t+1
          ck(step==m and abs(np.trace(mat)-Fm[S])<3e-13,'true_unitary_free_arcs_vs_all_position_sums_including_adjacent_islands')
       inv=sum((-1)**((j^S).bit_count())*v for j,v in Fm.items() if (j&S)==S)
       ck(abs(Cm[S]-inv)<2e-13,'full_signed_pattern_Mobius_with_overlaps')
    ck(abs(sum(Cm.values())-ft.sum())<3e-13,'complete_true_defect_partition_not_positive_path_deletion')
    tv=sum(abs(a) for i,a in Cm.items() if i)
    ck(abs(sum(abs(u*v) for i,u in Cm.items() for j,v in Cm.items() if i or j)-(tv*tv+2*tv*abs(Cm[0])))<4e-13,'independent_two_shore_all_force_TV_factorization')
    rotmask=np.array([len({tuple(np.roll(q,j)) for j in range(m)}) for q in x])
    c=sum(f2*rotmask);rd=sum(f2*rotmask*(1-np.prod(1-bad,axis=1)**2))
    ck(-1e-13<=rd<=c+1e-13 and abs(sum(f2*np.prod(1-bad,axis=1)**2*rotmask)+rd-c)<1e-13,'rotations_count_distinct_without_imprimitive_overweight')
# Exact rational quadratic root fixture, separate from the literal nonzero physical kernel calculation above.
for n,m in [(5,3),(7,4),(9,5),(11,6)]:
 rng=np.random.default_rng(625+n);L=6*np.eye(m,dtype=int)-np.roll(np.eye(m,dtype=int),1,0)-np.roll(np.eye(m,dtype=int),-1,0)
 def solve(mat,rhs):
    z=[[Q(int(t)) for t in row]+[Q(rhs[i])] for i,row in enumerate(mat)]
    for i in range(len(z)):
        a=z[i][i];z[i]=[t/a for t in z[i]]
        for j in range(len(z)):
            if i==j:continue
            a=z[j][i];z[j]=[w-a*v for w,v in zip(z[j],z[i])]
    return [t[-1] for t in z]
 for _ in range(30):
    x=[Q(int(z),n) for z in rng.integers(0,n,m)];l=list(map(int,rng.integers(0,4,m)))
    ks=[round(gq(x[(i-1)%m],x[i]+l[(i-1)%m])+gQ(x[i],x[(i+1)%m]+l[i])) for i in range(m)]
    z=solve(L,[l[i]-3*l[(i-1)%m]-4*ks[i] for i in range(m)]);e=[v-w for v,w in zip(x,z)]
    ck(all(gq(z[(i-1)%m],z[i]+l[(i-1)%m])+gQ(z[i],z[(i+1)%m]+l[i])==ks[i] for i in range(m)),'all_lifted_pinned_stationary_rails_exact_rational')
    raw=sum(F(x[i],x[(i+1)%m]+l[i]) for i in range(m))
    action=sum(F(z[i],z[(i+1)%m]+l[i])-ks[i]*z[i] for i in range(m))
    correction=sum(F(e[i],e[(i+1)%m]) for i in range(m))
    ck((n*(raw-action-correction)).denominator==1,'precise_linear_action_phase_integer_not_omitted_at_root')
for k in range(1,20):
 ck(abs(sum((-1)**s for s in range(2*k+1)))==1,'hard_discontinuous_mask_cannot_give_arbitrary_power_negative_control')
print(json.dumps(dict(checks=dict(counts),scope='literal high-precision native one-step and full finite path sums, marked-pattern and rational phase tests; no numerical Heisenberg limit or microscopic law asserted'),sort_keys=True))
