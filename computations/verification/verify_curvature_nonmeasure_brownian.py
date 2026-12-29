#!/usr/bin/env python3
"""Finite exact witnesses for the signed rigidity and the actual curvature law's algebraic kernels.
The abelian Fourier and C4 martingale models test mechanisms, never the literal fixed-N variance."""
if not __debug__:
    raise RuntimeError("fail closed: run without -O")
from collections import Counter, defaultdict
from itertools import product
from fractions import Fraction as Q
import hashlib, json, math, sys
from pathlib import Path
C=Counter()
def check(ok,key):
    if not ok: raise ArithmeticError(key)
    C[key]+=1
def digest(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
here=Path(__file__).resolve().parents[2]/'mathematics'/'fixed-map'
nm_source=Path(sys.argv[1]) if len(sys.argv)>1 else here/"native_nonmeasure_curvature_and_infinite_variation.md"
clt_source=Path(sys.argv[2]) if len(sys.argv)>2 else here/"native_brownian_log_resolution_projective_curvature.md"
# Source binding: verify the exact registered proof notes before reporting.
if hashlib.sha256(nm_source.read_bytes()).hexdigest() != '1f0706bad12ae1be729b0eb96654b5bd0158d6b0b59da00ca5c8a2a7119a9a26':
    raise RuntimeError('Invalid exact proof source: native_nonmeasure_curvature_and_infinite_variation.md')
if hashlib.sha256(clt_source.read_bytes()).hexdigest() != 'ba5c830ccc0efb5f4dad7ab94355f025014fe92b3a0e63a3a08202cda6276dcf':
    raise RuntimeError('Invalid exact proof source: native_brownian_log_resolution_projective_curvature.md')

def step(x): return (3*x[0]+4*x[1],2*x[0]+3*x[1])
def back(x): return (3*x[0]-4*x[1],-2*x[0]+3*x[1])
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def sub(a,b):return add(a,neg(b))
def scale(a,n):return tuple(n*x for x in a)
def rot(h,a):
    x,y=a
    return ((x,y),(-y,x),(-x,-y),(y,-x))[h%4]
# Distinct integer characters, not finite-N deck characters.
for k in [(x,y) for x in range(-3,4) for y in range(-3,4) if (x,y)!=(0,0)]:
    ks=[k]
    for j in range(1,12):
        ks.append(step(ks[-1]))
        check(back(ks[-1])==ks[-2],"hyperbolic_integer_inverse")
    sums={(0,0)}
    for j,v in enumerate(ks[:8]):
        pos={add(s,v) for s in sums}; minus={sub(s,v) for s in sums}
        check(not (pos&sums or minus&sums or pos&minus),"balanced_ternary_dissociation")
        sums|=pos|minus
    for m in range(1,13):
        pairs=Counter(add(a,b) for a in ks[:m] for b in ks[:m])
        check(sum(n*n for n in pairs.values())==2*m*m-m,"complex_character_fourth_moment")
        # All positive and negative integer weights; four distinct/repeated equal-frequency controls.
        signed=ks[:m]+[neg(v) for v in ks[:m]]
        pairs2=Counter(add(a,b) for a in signed for b in signed)
        check(Q(sum(n*n for n in pairs2.values()),16)==Q(6*m*m-3*m,8),"real_character_fourth_moment")
# Deleting invariance or using modular frequencies invalidates the geometric lacunarity conclusion.
u=k=(1,0); period=None
for j in range(1,2000):
    s=step(u);u=(s[0]%41,s[1]%41)
    if u==k:
        period=j;break
check(period is not None and period>1,"finite_modular_alias_negative")
parab=[k,k];collisions=Counter(add(a,b) for a in parab for b in parab)
check(sum(n*n for n in collisions.values())==16 and sum(n*n for n in collisions.values())!=2*2*2-2,"parabolic_repeated_frequency_negative")
# Dyadic polar cancellation: root signed cell has zero mass but positive variation.
for levels in range(2,9):
    den=2**levels;dirs=[((1,0),(-1,0),(0,1),(0,-1))[i%4] for i in range(den)]
    for j in range(levels+1):
        block=2**(levels-j); bad=0;good=0
        for start in range(0,den,block):
            v=tuple(sum(d[c] for d in dirs[start:start+block]) for c in (0,1))
            sq=sum(x*x for x in v)
            if 4*sq<block*block: bad+=block
            else:
                check(block*block<=4*sq,"polar_good_cell_variation")
                good+=block
        check(bad+good==den,"dyadic_polar_partition")
        if j==0:check(bad==den,"net_signed_bound_not_variation_negative")
        if j==levels:check(bad==0,"generation_recovers_unit_polar")
# Exact two-sided skew identities with variable projective-coordinate gauges.
bad_sign=0
for L in range(3,14):
    frame=[(j*j+3*j+L)%4 for j in range(L)]
    def T(v,j):
        return [rot(frame[i]-frame[(i+j)%L],v[(i+j)%L]) for i in range(L)]
    def vo(a,b,sg=1):return [add(x,scale(y,sg)) for x,y in zip(a,b)]
    X=[(i*i+2*L,3*i-L) for i in range(L)]
    Z=[(i%3-L,5*i*i+7) for i in range(L)]
    cur=[rot(fr,(2,-5)) for fr in frame]
    Y=vo(vo(cur,X,-1),Z,-1)
    f=vo(X,T(X,1),-1);g=vo(Y,T(Y,-1),-1)
    check(T(cur,1)==cur,"exact_invariant_curvature_coordinate")
    check(g==vo(T(f,-1),vo(T(Z,-1),Z,-1)),"two_drift_cohomology_orientation")
    if g!=vo(T(f,-1),vo(Z,T(Z,-1),-1)):bad_sign+=1
    for m in range(1,2*L+3):
        part=[(0,0)]*L
        for j in range(-m,m):part=vo(part,T(f,j))
        check(cur==vo(vo(vo(part,T(X,m)),T(Y,-m)),T(Z,-m)),"two_sided_exact_endpoint_identity")
    for a in range(-3,4):
        for b in range(-3,4):
            check(T(T(f,a),b)==T(f,a+b),"skew_cocycle_composition")
check(bad_sign==11,"cohomology_wrong_sign_negative")
# Concrete Gaussian cutoff test for the abelian single spatial mode; never native finite-level evidence.
# Fourier convolution of the model distribution sum_j e(k_j*x) differs from its log cutoff by O(1).
lam=3+2*math.sqrt(2);k=(1,0)
freq={0:k}
for j in range(1,85):freq[j]=step(freq[j-1]);freq[-j]=back(freq[-j+1])
diffs=[]
for m in range(2,45):
    for fac in (1.,1.16,1.82,3.98):
        ell=lam**(-m)/fac
        delta=sum(abs(math.exp(-4*math.pi**2*ell**2*(v[0]**2+v[1]**2))-(1 if -m<=j<m else 0)) for j,v in freq.items())
        diffs.append(delta);check(delta<4.2,"model_gaussian_log_cutoff_l1_coefficient_error")
# Exact compact skew martingale. A(0)=I,A(1)=J, d(0)=e1,d(1)=e2 on the C4-Haar frame.
# P(d)(next frame)=0, conditional covariance is not assumed pointwise constant.
for n in range(1,11):
    norms=xx=yy=xy=0;last=defaultdict(list);sz=0
    for w in product(range(2),repeat=n):
        for h in range(4):
            hnow=h;S=(0,0)
            for i,c in enumerate(w):
                d=rot(-hnow,((1,0),(0,1))[c])
                hnow=(hnow+c)%4
                if i==0:last[(hnow,w[1:])].append(d)
                S=add(S,d)
            x,y=S;norms+=x*x+y*y;xx+=x*x;yy+=y*y;xy+=x*y;sz+=1
    for ds in last.values():
        check(len(ds)==2 and add(*ds)==(0,0),"skew_conditional_reverse_centering")
    check(norms==n*sz and 2*xx==2*yy==n*sz and xy==0,"stationary_martingale_covariance")
check(add((1,0),(0,1))!=(0,0),"forward_centering_is_false_negative")
for m in range(41):
    for n in range(41):
        a=set(range(-m,m));b=set(range(-n,n))
        check(len(a&b)==2*min(m,n),"log_annulus_brownian_covariance")
        if n>m:check(len(b-a)==2*(n-m),"two_disjoint_innovation_sides")
# Chi moments via exact independent Rademacher columns in dimensions 1/2/3: not asymptotic claims about BGS.
for d in range(1,4):
    base=list(product((-1,1),repeat=d));pop={(0,)*d:1}
    for n in range(1,9):
        nxt=Counter()
        for v,wgt in pop.items():
            for e in base:nxt[add(v,e)]+=wgt
        pop=nxt;den=(2**d)**n;E2=E4=0
        for v,p in pop.items():
            q=sum(a*a for a in v);E2+=q*p;E4+=q*q*p
        check(E2==den*n*d and E4==den*(n*n*d*(d+2)-2*d*n),"chi_second_fourth_model")
print(json.dumps({"claims":"finite algebraic and comparator witnesses only; not a computation of actual sigma_N, FCLT, nonmeasure, or Sine2","nonmeasure_sha256":digest(nm_source),"brownian_sha256":digest(clt_source),"counts":dict(sorted(C.items())),"mod41_first_return":period,"gaussian_fourier_cutoff_max":round(max(diffs),9)} ,sort_keys=True,indent=2))

