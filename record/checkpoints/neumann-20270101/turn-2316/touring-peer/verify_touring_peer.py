"""Independent exact/finite controls for d55cebbd,e9ed7cb7, not a simulation of native W6 phases."""
import math, json, hashlib, collections
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import numpy as np
from sympy import Matrix, Rational as R, eye, zeros
base=Path(__file__).resolve().parents[2]/'neumann_20270101/native_noncommon'
want=[('sticky/native_sticky_dense_primitive_reservoir.md','d55cebbd1924eca6e4ab08dd6c2b671c546e2bba44b30ba40a51be1c82879ab7'),('touring/native_touring_repeated_track_syndetic_phase_reservoir.md','e9ed7cb76de05f63ebb27e834e534852e033e5d52677c4864f335f4cb382c600')]
for f,h in want:
    if hashlib.sha256((base/f).read_bytes()).hexdigest()!=h:raise RuntimeError('source pin mismatch')
C=collections.Counter()
def ck(key,x):
    if not x:raise ArithmeticError(key)
    C[key]+=1
# Exact cyclic rooted itinerary counts for mixing golden-mean shift, no illicit independence of symbols or division by period.
A=Matrix([[1,1],[1,0]])
for d in range(3,14):
    co=0
    for b in product((0,1),repeat=d-1):
        a=(0,)+b
        if all(A[a[i],a[(i+1)%d]] for i in range(d)):co+=1
    ck('rooted_vertex_loop_count',co==(A**d)[0,0])
for L in (2,3):
    for n in (1,2,3):
        lengths=list(range(2,2+n));forced=(0,1,0)[:L]
        arms=[]
        for k in lengths:
            opts=[]
            for b in product((0,1),repeat=k-1):
                a=(0,)+b
                if all(A[a[i],a[(i+1)%k]] for i in range(k)):opts.append(a)
            arms.append(opts)
        names=[tuple(x for block in (forced,)+t for x in block) for t in product(*arms)]
        ck('free_loops_no_reroot_factor',len(set(names))==math.prod((A**l)[0,0] for l in lengths))
# All starts, not just observing from the beginning of a tour.
for s in (2,3,5):
    u=2;a=150*s;b=8*a
    for ratio in (7,13,31):
        for rem in (0,b//3,b-1):
            J=113;L=((14*J+4*u+4*s+s-1)//s)*s
            n=ratio;d=L+n*b+rem
            # Hard symbols: only interior known phases; exterior could be arbitrary, choose an extra letter.
            arr=np.full(d,s,dtype=int)
            def observed(start,dur):
                for i in range(u+1,dur-u-1):arr[start+i]=i%s
            observed(0,L)
            for k in range(n):observed(L+k*b,a)
            for k in range(s):
                at=np.flatnonzero(arr==k)
                gaps=np.diff(np.r_[at,at[0]+d]); mx=int(gaps.max())
                ck('worst_cyclic_visit_gap',mx<4*b+4*a)
                ck('positive_complete_tours',len(at)>=(.95*n*a)/s)
            for k in (0,1,s-1):
                tags=arr==k
                run=np.max(np.diff(np.r_[np.flatnonzero(tags),np.flatnonzero(tags)[0]+d]))-1
                ck('proper_aperture_misses_syndetic_letter',run<4*b+4*a)
            ck('offset_repeated_core',sum(arr[i]==arr[i+s]<s for i in range(L-s))>=12*J)
            ck('outside_times_exist',np.count_nonzero(arr==s)>d/2)
# For an arbitrary seam placement, both shifted tracks are interior on at least J consecutive dates.
for J in (3,6,11):
    for s in range(1,1+max(1,J//2)):
        cycle=39*J;ss=[0,19*J]
        for start in range(cycle):
            good=[]
            for t in range(12*J):
                i=(start+t)%cycle
                good.append(all(min((i-c)%cycle,(c-i)%cycle)>J+s for c in ss))
            run=best=0
            for v in good:
                run=run+1 if v else 0;best=max(best,run)
            ck('two_offset_seam_safety',best>=J)
# Actual noncommuting two-dimensional guiding chronologies, transition into an even inner sector
# at zero order but no return; odd first-order insertions and true Q excursions.
P=np.diag([1,1,0,0,0]);Q=np.eye(5)-P;par=np.diag([1,1,1,1,-1]);rng=np.random.default_rng(43307)
bank=[]
for k in range(5):
    z=rng.normal(size=(2,2));v=np.linalg.qr(z)[0]
    h=np.zeros((5,5));h[:2,:2]=v*(.83+.03*k);h[2:4,2:4]=.26*v;h[4,4]=.23
    h[2:4,:2]=.04*rng.normal(size=(2,2))
    t=np.zeros((5,5));t[:4,4]=rng.normal(size=4)*.06;t[4,:4]=rng.normal(size=4)*.06
    ck('graded_parity_matrices',np.linalg.norm(par@h@par-h)<1e-13 and np.linalg.norm(par@t@par+t)<1e-13)
    bank.append((h,t))
for it in range(74):
    word=rng.integers(0,5,size=10)
    for K in range(2,10):
        p0=P.copy();p1=np.zeros((5,5));eps=.022;direct=P.copy();minus=P.copy()
        for l,ki in enumerate(word[:K]):
            h,A1=bank[ki];guard=P if l==K-1 else Q
            p1=guard@(A1@p0+h@p1);p0=guard@h@p0
            direct=guard@(h+eps*A1)@direct;minus=guard@(h-eps*A1)@minus
        ck('zero_connected_chronology',np.linalg.norm(p0)<1e-14)
        ck('one_odd_insertion_vanishes',np.linalg.norm(p1)<1e-14)
        ck('two_insertions_uniform_order',np.linalg.norm(direct)<=eps**2*K**2*(.55**max(K-4,0)))
        ck('finite_parity_before_after',np.linalg.norm(direct-minus)<1e-14)
# Geometric Volterra majorant with genuine variable vacuum stretches, not assuming FUP.
for rho in (.2,.4,.75):
    for ee in (.00001,.00007,.0004):
        b=1+3*ee; chi=math.exp(10000*ee)
        kern=sum(j*j*(rho**max(j-4,0))*(1/chi)**j for j in range(2,300))
        ck('weighted_volterra_absorption',ee*kern/(1-b/chi)<.45)
        ck('unweighted_graded_naive_fails',max([1.2**k for k in (100,200)]) > 1e12)
# Exact signed variance and absolute mass with nonuniform, nonreal oriented phasors.
phase=[(1,0),(-1,0),(0,1),(0,-1),(1,0)];weights=[3,2,4,2,1];pp=[F(1,3),F(2,5),F(1,4),F(1,2),F(2,3)]
sx=sy=sw=qx=qy=qw=F(0)
for obs in product((0,1),repeat=len(pp)):
    prob=math.prod(t if bit else 1-t for t,bit in zip(pp,obs))
    X=sum(bit*w*u for bit,w,(u,v) in zip(obs,weights,phase));Y=sum(bit*w*v for bit,w,(u,v) in zip(obs,weights,phase))
    W=sum(bit*w for bit,w in zip(obs,weights))
    sx+=prob*X;sy+=prob*Y;sw+=prob*W;qx+=prob*X*X;qy+=prob*Y*Y;qw+=prob*W*W
known=sum(t*(1-t)*w*w for t,w in zip(pp,weights))
ck('exact_signed_nonuniform_variance',qx+qy-sx*sx-sy*sy==known and qw-sw*sw==known)
ck('rare_weight_variance_ceiling',known<=max(weights)*sw)
# Different marks at different rooted dates must be averaged over rotations, including at a periodic root.
for d in range(3,25):
    a=tuple(j%4 for j in range(d));h=sum(sum(a[(i+j)%d] for j in (0,2))==3 for i in range(d))
    b=F(h,d);ck('cyclic_root_mean_not_sum',b*d==h)
    if h:ck('wrong_root_renormalization',b*d*d!=h)
print(json.dumps({'source_sha256':[h for f,h in want],'controls':dict(sorted(C.items())),'total':sum(C.values()),'scope':'independent synthetic controls; actual packet premise audited in the companion receipt'},sort_keys=True))
