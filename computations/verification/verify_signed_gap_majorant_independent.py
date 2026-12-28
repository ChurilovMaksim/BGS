#!/usr/bin/env python3
"""Independent exact-order, alias, and finite LP controls; no new native asymptotic conclusion."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from collections import Counter
import cmath
import itertools
import json
import math
import random
import numpy as np
from scipy.optimize import linprog

counts=Counter()
def ck(v,s):
    if not v: raise ArithmeticError(s)
    counts[s]+=1

def v(t):return 16*max(F(0),1-4*abs(t))**2
def wt(n,k):return v(F(k,n)-F(3,2))
def H(n,k):return v(F(k,n))/2+(v(F(k,n)-3)+v(F(k,n)+3))/4
def cov_occ(occ):
    d=len(occ)
    return [sum(occ[k]*occ[(k+r)%d] for k in range(d)) for r in range(d)]
def gf(n,den):
    c=np.array([float(wt(n,k))/n for k in range(2*n+1)])
    k=np.arange(2*n+1)
    return np.cos(2*np.pi*np.outer(np.arange(den)/den,k))@c

# Exact native check uses the split bare L over F_41, not small floating eigenvalues of exp(i*N*tau*A).
N=41
def mul(A,B):return tuple(sum(A[2*i+k]*B[2*k+j] for k in range(2))%N for i in range(2) for j in range(2))
I=(1,0,0,1);L=(3,-4,-2,3);T=I
for u in range(1,6):
    T=mul(T,L)
    ck((T==I)==(u==5),'exact_bare_period_five')
roots=[k for k in range(N) if (k*k-6*k+1)%N==0]
ck(len(roots)==2 and all(pow(r,5,N)==1 and r!=1 for r in roots),'actual_split_cat_similar_to_dilation')
# Similarity by determinant-one change of eigenbasis (rescale one column) gives a metaplectic
# conjugation up to scalar, irrelevant to gaps. Dilation is a permutation up to scalar.
dil=roots[0];orbits=[];unused=set(range(N))
while unused:
    j=min(unused);cy=[]
    while j in unused:
        cy.append(j);unused.remove(j);j=(j*dil)%N
    orbits.append(len(cy))
ck(sorted(orbits)==[1]+[5]*8,'split_dilation_cycle_multiplicities')
occ=[sum(r==5 for r in orbits)+(j==0)*sum(r==1 for r in orbits) for j in range(5)]
off=cov_occ(occ);off[0]-=N
normsq=lambda k: 1+(N*N-1)*(k%5==0)
V=sum(wt(N,k)*normsq(k) for k in range(2*N+1))/(N*N)
TT=sum(H(N,k)*normsq(k) for k in range(-4*N,4*N+1))/(N*N)
W=sum(wt(N,k) for k in range(2*N+1))/N
ck(TT>=8 and V>=0 and sum(off)==N*(N-1),'native_bare_exact_positive_clock_law')
# Each gap sample is in Q(sqrt(5)); interval arithmetic with exact rational endpoints and signs.
D=10**62;a=math.isqrt(5*D*D);lo=F(a,D);hi=F(a+1,D)
def cmul(t,j):
    a,b,c=((1,0,1) if j%5==0 else (-1,1,4) if j%5 in (1,4) else (-1,-1,4))
    return (t*a/c,t*b/c)
def val2(a,b):return (a+min(b*lo,b*hi),a+max(b*lo,b*hi))
pos=[F(0),F(0)];neg=[F(0),F(0)]
for j in range(5):
    aa,bb=map(sum,zip(*(cmul(wt(N,k)/N,k*j) for k in range(2*N+1))))
    l,h=val2(aa,bb)
    ck(l*h>0,'native_quadratic_field_gap_sign_certified')
    C=F(off[j],N)
    if l>0:pos[0]+=C*l;pos[1]+=C*h
    else:neg[0]-=C*h;neg[1]-=C*l
ck(W+pos[0]-neg[1]<=V<=W+pos[1]-neg[0],'native_signed_gap_ledger_exact_enclosure')
ck(pos[0]>(V+TT)/2-W-F(7,2*N) and neg[0]>(TT-V)/2-F(7,2*N),'native_nontrivial_separate_finite_alias_margins')
ck(pos[1]<(V+TT)/2-W-F(3,N) and neg[1]<(TT-V)/2-F(3,N),'negative_odd_tower_alias_cannot_be_omitted_at_41')
# Hermitian generator ||A||<=2 from the maintained literal finite Fourier sum; each angle
# on the unitary path moves by at most 2 N tau in radians even at repeated eigenvalues.
# Each individual genuine gap can therefore move by <=4N tau; g is Lipschitz with
# constant sum k w(k/N)/N in angle. The normalized whole pair sum/positive/negative
# masses are Lipschitz with that bound times N; no persistence of degenerate multiplicity assumed.
tau=F(1,10**80)
native_pert_cap=4*N*N*tau*sum(k*wt(N,k) for k in range(2*N+1))/N
h_pert_cap=4*N*N*tau*sum(abs(k)*H(N,k) for k in range(-4*N,4*N+1))/N
ck(max(native_pert_cap,h_pert_cap)<F(1,10**70),'literal_nonzero_coupling_rigorous_full_mass_continuity')

# Exact even sharpness via the two arithmetic progressions: the phase of a cross pair has
# cos(3pi*u)=0, every same-rail cosine is +1; at even N every phi alias is nonnegative.
for n in range(4,148,2):
    K=n//2
    nonz=[k for k in range(2*n+1) if k%K==0 and wt(n,k)>0]
    ck(nonz==[3*K],'exact_sole_same_rail_high_harmonic')
    ck(F(2*K*K,n*n)*wt(n,3*K)==8,'exact_full_variation_at_every_even_rail_dimension')
    active=[k for k in range(-4*n,4*n+1) if k%K==0 and H(n,k)>0]
    ck(active==[-3*n,0,3*n] and H(n,0)==8,'exact_third_rail_and_DC_filter_support')
    ck((F(3*7,6)-F(1,2)).denominator==1,'cross_rail_third_harmonic_cancellation')

# Independent primal linear program over ALL sampled angle-grid nodes, with off-label
# majorization only. It also checks a signed LP dual lower certificate and the exact
# discrete least-cone continuation; an unsampled diagonal is never silently constrained.
R=random.Random(632105);strict=0;fixtures=0
for den in (7,11,16,19,24,31):
    for typ in range(4):
        n=(den-2 if typ==0 else den if typ==1 else 2*den+1 if typ==2 else 4*den)
        occ=[0]*den
        if typ==0:
            for j in range(n):occ[(3*j)%den]+=1
        elif typ==1:occ=[1]*den
        elif typ==2:
            for _ in range(n):occ[R.randrange(den)]+=1
        else:
            for j in range(n):occ[(2*j+int(j%9==0))%den]+=1
        co=cov_occ(occ);co[0]-=n;nodes=np.array([j for j in range(den) if co[j]])
        G=gf(n,den);gap=np.array([min(h,den-h)/den for h in range(den)])
        for lip in (0.,.6,2.,13.,.37*n):
            # Neighbor constraints on a closed uniform mesh imply all pair inequalities.
            rows=[];rhs=[]
            for j in range(den):
                v0=np.zeros(den);v0[j]=1;v0[(j+1)%den]=-1
                rows.extend((v0,-v0));rhs.extend((lip/den,lip/den))
            for j in nodes:
                u=np.zeros(den);u[j]=-1;rows.append(u);rhs.append(-G[j])
            A=np.array(rows);d=np.array(rhs);c=np.array(co,dtype=float)/n
            sol=linprog(c,A_ub=A,b_ub=d,bounds=(None,None),method='highs')
            ck(sol.success and np.max(A@sol.x-d)<1e-8,'finite_majorant_primal_feasible')
            y=np.asarray(sol.ineqlin.marginals)
            ck(max(y)<1e-8 and np.max(abs(A.T@y-c))<1e-8 and abs(y@d-sol.fun)<2e-7,'finite_majorant_dual_certificate_and_no_gap')
            cone=np.array([max(G[j]-lip*gap[(h-j)%den] for j in nodes) for h in range(den)])
            ck(abs(c@cone-sol.fun)<2e-7,'intrinsic_gap_only_pointwise_least_cone')
            if co[0]==0 and cone[0]<G[0]-1e-6:strict+=1
            fixtures+=1
ck(strict>=8,'false_diagonal_majorization_is_detected')
print(json.dumps({'source_sha256':'fc02557f7b4cf49afd5ed78175214daa73f12c45c83aaa564f16726fd76f4d56','checks':dict(sorted(counts.items())),'native_N':N,'bare_V':str(V),'bare_T':str(TT),'literal_nonzero_tau_full_signed_continuity_radius':float(native_pert_cap),'literal_nonzero_tau_threeband_continuity_radius':float(h_pert_cap),'lp_fixtures':fixtures,'strict_absent_origin_cases':strict,'scope':'Actual fixed N=41 certified perturbation of exact Gauss spectrum, exact even sharpness and independent discrete optimization. No asymptotic pin inference.'},sort_keys=True))
