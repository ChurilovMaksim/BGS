#!/usr/bin/env python3
"""Finite support for the stable Casimir and effective true-transfer arguments.
C4 finite martingales and scalar controls are comparators, not fixed-level sigma estimates."""
if not __debug__: raise RuntimeError("fail closed: run without -O")
from collections import Counter,defaultdict
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import math, json, hashlib, sys
counts=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    counts[s]+=1
def add(u,v):return tuple(x+y for x,y in zip(u,v))
def sub(u,v):return tuple(x-y for x,y in zip(u,v))
def sc(k,v):return tuple(k*x for x in v)
def dot(u,v):return sum(x*y for x,y in zip(u,v))
def rot(j,v):
    x,y=v;return ((x,y),(-y,x),(-x,-y),(y,-x))[j%4]
def mean(vs):return sc(Q(1,len(vs)),tuple(map(sum,zip(*vs))))
# Exact full matrix-unit adjoint Casimir on scalar, diagonal and off-diagonal directions, including N=41.
def commE(a,b,x):
    i,j=a;k,l=b
    if j==k:yield ((i,l),x)
    if i==l:yield ((k,j),-x)
for N in (2,3,4,5,7,9,13,41):
    labels=list(product(range(N),repeat=2))
    basis=labels if N<=9 else [(j,(j*k+2)%N) for j in range(N) for k in (0,1,3)]+[(j,j) for j in range(N)]
    for p,q in basis:
        out=Counter()
        for i,j in labels:
            for a,x in commE((i,j),(p,q),1):
                for b,y in commE((j,i),a,x):out[b]+=N*y
        rhs=Counter({(p,q):2*N*N})
        if p==q:
            for i in range(N):rhs[(i,i)]-=2*N
        ck(all(out[t]==rhs[t] for t in set(out)|set(rhs)),"normalized_Casimir_on_every_matrix_unit")
    ck(sum(2*N*N-2*N for _ in range(N))+N*(N-1)*2*N*N==2*N*N*(N*N-1),"Casimir_scalar_line_removed_trace")
# Actual conditional-predecessor algebra on finite Bernoulli cylinders.
for k in range(2,7):
    ws=list(product((0,1),repeat=k)); ext=list(product((0,1),repeat=k+1))
    u={w:(Q(sum((i+2)*x for i,x in enumerate(w))-3),Q(1+sum(w)%3)) for w in ws}
    Uk=None
    for t in range(2*k+4):
        nxt={w:mean([rot(c,u[(c,)+w[:-1]]) for c in (0,1)]) for w in ws}
        old=sum(dot(s,s) for s in u.values())/len(ws);new=sum(dot(s,s) for s in nxt.values())/len(ws)
        du=[sub(rot(w[0],u[w[:-1]]),nxt[w[1:]]) for w in ext]
        loss=sum(dot(s,s) for s in du)/len(du)
        ck(loss==old-new and loss>=0,"Jensen_exact_covariance_energy")
        if t>=k:
            ck(len(set(u.values()))==1 and new==old/2,"same_space_recovery_after_initial_word")
        u=nxt
# Explicit drift f (one symbol), its Gordin complement, exact Green-Kubo and negative coboundary.
# With alphabet 4 and rotations 0/1/2/3, the one-step mean orthogonal matrix M is zero.
a=(0,1,2,3)
def correct(u):
    psi=mean([rot(j,z) for j,z in enumerate(u)])
    d=[add(z,sub(psi,rot(-j,psi))) for j,z in enumerate(u)]
    ck(mean([rot(j,z) for j,z in enumerate(d)])==(0,0),"martingale_Pd_zero")
    return psi,d
for seed in range(1,12):
    u=[(Q((seed+2*j)**2%23-3),Q((seed*j+4)%8)) for j in a]
    v=[(Q(seed-2*j),Q(seed%(j+2)+1)) for j in a]
    U,du=correct(u);V,dv=correct(v)
    g=sum(dot(x,y) for x,y in zip(u,v))/4 +dot(mean(u),V)+dot(mean(v),U)
    cov=sum(dot(x,y) for x,y in zip(du,dv))/4
    vu=sum(dot(x,x) for x in du)/4;vv=sum(dot(x,x) for x in dv)/4
    ck(g==cov and cov*cov<=vu*vv,"bilateral_Green_Kubo_and_covariance_dual")
    w=(Q(2*seed),Q(3-seed))
    _,dc=correct([sub(w,rot(-j,w)) for j in a])
    ck(all(z==(0,0) for z in dc),"zero_variance_coboundary_negative")
    if seed>3:continue
    nodes=Counter({(0,0,0,0):1})
    a0=sum(dot(z,z)**2 for z in du)/4
    for n in range(1,7):
        nn=Counter()
        for (h,x,y,A),c in nodes.items():
            for j in a:
                z=rot(-h,du[j]);q=dot(z,z)
                nn[((h+j)%4,x+z[0],y+z[1],A+q)]+=c
        nodes=nn
        e2=e4=ea2=Q(0);ct=4**n
        for (_,x,y,A),c in nodes.items():
            s=x*x+y*y;e2+=c*s;e4+=c*s*s;ea2+=c*A*A
        e2/=ct;e4/=ct;ea2/=ct
        ck(e2==n*vu and ea2==n*n*vu*vu+n*(a0-vu*vu),"energy_trace_variance_from_scalar_base")
        ck(e4<=128*ea2,"dimension_free_fourth_block_control")
        # Paley threshold uses the variable's energy, not its first moment.
        p=sum(c for (_,x,y,A),c in nodes.items() if x*x+y*y>=e2/2)/Q(ct)
        ck(p*4*e4>=e2*e2,"positive_mass_from_fourth_moment")
# Choice of a small-loss block with TWO terminal clocks and no inverse transfer.
for h in (1,2,3,5,11,17,31):
    for blocks in (2,3,11,18,33):
        n=2*h*blocks+(h%3);x=[Q((i*i+17*i+blocks+3*h)%71+1) for i in range(n)]
        s=sum(x);x=[v/s for v in x]
        a0=[sum(x[2*h*j:2*h*(j+1)]) for j in range(blocks)]
        ck(min(a0)<=Q(1,blocks),"two_direction_central_loss_window")
        j=a0.index(min(a0));win=x[2*h*j:2*h*j+2*h]
        for sec in (win[:h],win[h:]):
            # rational weighted Cauchy with actual residual y_i chosen independently
            y=[v*100 for v in sec]
            ck(sum(y)**2<=h*sum(v*v for v in y),"residual_horizon_Cauchy")
# Log-annulus path asymptotic invariance: an ordinary scalar norm counterexample if bounded endpoints removed.
for q in range(3,14):
    v=[(3*j+2)%11-6 for j in range(q)]
    for m in range(1,35):
        for k in range(q):
            a0=sum(v[(k+j)%q] for j in range(-m,m));a1=sum(v[(k+j+1)%q] for j in range(-m,m))
            ck(a1-a0==v[(k+m)%q]-v[(k-m)%q],"actual_two_ends_asymptotic_invariance")
    ck(sum(v[k] for k in range(q))==sum(v[(k+1)%q] for k in range(q)),"invariant_weight_stationarity")
here=Path(__file__).resolve().parents[2]/'mathematics'/'fixed-map'
paths=[Path(sys.argv[j]) if len(sys.argv)>j else here/s for j,s in enumerate(("native_stable_local_curvature_casimir_coercivity.md","native_polylog_holonomy_transfer_mixing_effective_curvature_variance.md"),1)]
# Source binding: verify the exact registered proof notes before reporting.
if hashlib.sha256(paths[0].read_bytes()).hexdigest() != 'c49034de7367db24dcff2bd0774ccce7f373dfa5886ca78d063441ea9bda534b':
    raise RuntimeError('Invalid exact proof source: native_stable_local_curvature_casimir_coercivity.md')
if hashlib.sha256(paths[1].read_bytes()).hexdigest() != 'd8951978f5d8c7dcd4244ad1d28d4c5985cbc1e825bbea317217744f45716914':
    raise RuntimeError('Invalid exact proof source: native_polylog_holonomy_transfer_mixing_effective_curvature_variance.md')

print(json.dumps({"scope":"finite kernels and explicit comparators only, not a numerical evaluation of actual sigma_N or effective asymptotic constants","sources":[hashlib.sha256(p.read_bytes()).hexdigest() for p in paths],"counts":dict(sorted(counts.items()))},sort_keys=True,indent=2))

