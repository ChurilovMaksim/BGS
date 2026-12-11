#!/usr/bin/env python3
"""Exact arithmetic controls for relative FGR and the seed-routing comparison."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import factorial
from random import Random
import json

from replay_native_anisotropic_force import atan_boxes
from replay_native_fgr_graph import AXES, E1, E2, check_orbits, sigma

PI0=Q(3141592653589793238462643383279,10**30)
PI1=PI0+Q(1,10**30)
ZERO=(0,0)
SEEDS=tuple(AXES)+tuple(product((-7,-6,6,7),(-1,1)))
COARSE=(Q(100),20,157,{"small":(636,315),"large_c":(7,40),
                      "large_k_axes":(7,40),"large_k_mixed":(7,40)})
SHARP=(Q(5,2),12,3,{"small":(18,8),"large_c":(7,4),
                    "large_k_axes":(2,13),"large_k_mixed":(3,11)})


def need(x,reason):
    if not x:
        raise ArithmeticError(reason)


def centered(x,N):
    return (x+N//2)%N-N//2


def mod(v,N):
    return tuple(x%N for x in v)


def add(v,w):
    return v[0]+w[0],v[1]+w[1]


def cw(v,N):
    return tuple(centered(x,N) for x in v)


def pi_check():
    a,b=atan_boxes(5,32)
    c,d=atan_boxes(239,16)
    need(3<PI0<16*a-4*d<16*b-4*c<PI1<Q(22,7),"Machin rational pi box")


@lru_cache(maxsize=None)
def sine_centered_abs(r,N):
    if not r:
        return Q(0),Q(0)
    need(0<r<=N//2,"sine monotone branch supplied")
    lo,hi=PI0*r/N,PI1*r/N
    # Alternating bounds, exact rational. All arguments lie in (0,pi/2).
    def partial(x,n):
        return sum(((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(n)),Q(0))
    return partial(lo,12),partial(hi,13)


def sbox(x,N):
    return sine_centered_abs(abs(centered(x,N)),N)


def s_order(x,N):
    return abs(centered(x,N))


def shortest(v,a,target,N):
    x=v
    edges=[]
    delta=centered(target-v[a],N)
    s=1 if delta>=0 else -1
    e=(s,0) if a==0 else (0,s)
    for _ in range(abs(delta)):
        edges.append(e)
        x=mod(add(x,e),N)
    return x,edges


def to_hub(v,N):
    need(v!=ZERO,"only nonzero source sent to graph hub")
    a=1 if v[1]==0 else 0
    w,p=shortest(v,a,1,N)
    u,q=shortest(w,1-a,1,N)
    need(u==(1,1),"shortest nonzero-axis hub routes")
    return p+q


def loop_erase(v,steps,N):
    path=[v]
    loc={v:0}
    out=[]
    for e in steps:
        v=mod(add(v,e),N)
        if v in loc:
            i=loc[v]
            for w in path[i+1:]: del loc[w]
            path=path[:i+1]
            out=out[:i]
        else:
            loc[v]=len(path)
            path.append(v)
            out.append(e)
    return out


def route(v,b,N,case):
    threshold,divisor,R,bounds=case
    k,c=cw(v,N)
    u=s_order(k,N)
    w=s_order(c,N)
    M0,M1=sine_centered_abs(max(u,w),N)
    if M1*N <threshold*PI0:
        d=mod(add(v,(1,b)),N)
        need(v!=ZERO and d!=ZERO and max(u,w)<=R,"small branch starts inside the declared box")
        steps=to_hub(v,N)+[(-x,-y) for x,y in reversed(to_hub(d,N))]
        return "small",loop_erase(v,steps,N)
    need(M0*N >=threshold*PI1,"finite sample not in indeterminate threshold interval")
    if w>=u:
        j=max((6,7),key=lambda j:s_order(j*c-b*k,N))
        return "large_c",( (j,b), )+((-1,0),)*(j-1)
    c0,c1=sbox(c,N)
    if divisor*c0>=M1:
        return "large_k_axes",(E1,(0,b))
    need(divisor*c1<M0,"finite sample not in ambiguous small-c interval")
    return "large_k_mixed",((7,1),(-6,-1),(0,b))


def route_controls(case):
    threshold,divisor,R,bounds=case
    rng=Random(2026)
    fixtures=[]
    aggregate=Counter()
    for N in (3,5,9,15,21,35,101,315,321,401,501,769,1201,16383,10**9+7):
        if N<=35:
            X=set(product(range(N),repeat=2))
        else:
            thresholds={0,1,2,6,7,9,15,19,49,99,100,101,143,156,157,
                        N//2,N//2-1,N//5, N//4, N//3, N//9}
            X=set(mod(x,N) for x in product(thresholds,repeat=2))
            X|={mod((-v[0],v[1]),N) for v in X}
            X|={mod((v[1],-v[0]),N) for v in X}
            X|={(rng.randrange(N),rng.randrange(N)) for _ in range(150)}
        branches=Counter()
        lengths=Counter()
        sine_ratio_ceils=Counter()
        for v,b in product(sorted(X),(-1,1)):
            d=(1,b)
            u=mod(add(v,d),N)
            sign=sigma(d,v)
            if sign%N==0:
                continue
            typ,path=route(v,b,N,case)
            len_lim,raw_lim=bounds[typ]
            need(0<len(path)<=len_lim,"universal explicit route length")
            branches[typ]+=1
            lengths[typ]=max(lengths[typ],len(path))
            src0,src1=sbox(sign,N)
            w=v
            seen={v}
            min_residue=N//2+1
            disp=ZERO
            for e in path:
                need(e in SEEDS,"uses only specified isolated native seed edges")
                min_residue=min(min_residue,s_order(sigma(e,w),N))
                if typ!="small":
                    need(0<=disp[0]<=7 and -1<=disp[1]<=1 and mod(add(v,disp),N)==w,
                         "24-origin large route congestion, even across centered wrap")
                disp=add(disp,e)
                w=mod(add(w,e),N)
                need(w not in seen and w!=ZERO,"simple nonzero routed path")
                seen.add(w)
            el0,_=sine_centered_abs(min_residue,N)
            need(el0>0 and src1<=raw_lim*el0,"exact raw sine ratio and no missing edge")
            a,c=src1.numerator*el0.denominator,src1.denominator*el0.numerator
            sine_ratio_ceils[typ]=max(sine_ratio_ceils[typ],-(-a//c))
            need(w==u,"route gives exact intended diagonal endpoints")
        fixtures.append(dict(N=N,sources_sampled=len(X),branch_counts=branches,
                             maximum_lengths=lengths,ceiling_of_largest_raw_ratio=sine_ratio_ceils))
        aggregate.update(branches)
    need(set(aggregate)=={"small","large_c","large_k_axes","large_k_mixed"},
         "all analytic routing regimes exercised")
    return dict(fixtures=fixtures,aggregate_branch_counts=aggregate,
                large_threshold_in_pi_over_N=str(threshold),small_c_divisor=divisor,
                native_oriented_seeds=SEEDS,omitted_oriented_steps=list(product((-1,1),repeat=2)))


def rational_constants():
    C,groups,orbit=check_orbits()
    sing={v for v,a in groups if a=={0:v}}
    need(set(SEEDS)<=sing,"complete integer orbit isolation for all routing seeds")
    sq=lambda v: Q(sum(x*x for x in C[v]),4000**2)
    need(min(map(sq,SEEDS))==Q(1,800**2),"minimum routed singleton score")
    need({sq(n) for n in product((-1,1),repeat=2)}=={Q(1,400**2)},"omitted mixed score")
    q=Q(20,21)
    need(1-Q(1,10**4)-q*(1+30*Q(1,10**6))>Q(1,22),"both weighted Q resolvent bounds")
    need(15*Q(1,10**6)<Q(1,2),"geometric exponential bound")
    delta_R=22**2*30
    e_cross=15*22*2 + delta_R*2 +22*15
    need(Q(2*16,9*40000)>Q(1,20000),"both signs of both axes for the rounded Poincare coefficient")
    need(Q(10,7)**2>2 and 1/(1-Q(5,56))<Q(11,10),"sharp dual weight cap from native |c|≤1")
    windows=[]
    for case,D,beta,F,C3,C2 in (
            (COARSE,10**15,Q(1,10**23),Q(4),500000,6000),
            (SHARP,2*10**6,Q(1,10**13),Q(4),500000,6000),
            (SHARP,2*10**6,Q(1,10**12),Q(11,10),37000,1500)):
        threshold,divisor,R,bounds=case
        radial=Q(1,4*D)
        need(threshold*PI1/2<R+1 and threshold*PI1<bounds["small"][1],
             "small path extent and ratio")
        need(bounds["small"][0]>=4*R+6,"two short legs to and from the hub")
        lower1=1-Q(7,divisor)
        lower2=1-Q(6,divisor)-1/threshold
        c_ratio=max(4,2/(1-1/threshold))
        axis_ratio=max(divisor+1,(1+Q(1,divisor))/(1-1/threshold))
        mixed_ratio=(1+Q(1,divisor))/min(lower1,lower2,1-1/threshold)
        need(c_ratio<=bounds["large_c"][1] and axis_ratio<=bounds["large_k_axes"][1]
             and mixed_ratio<=bounds["large_k_mixed"][1],"explicit large-case determinant sine ratios")
        raw=24*max(L*R0**2 for name,(L,R0) in bounds.items() if name!="small")
        raw+=(2*R+1)**2*bounds["small"][0]*bounds["small"][1]**2
        need(1+16*raw<D,"native full first-order mass comparison")
        need(radial<Q(1,10**4) and beta<Q(1,10**6),"radial and coupling base windows")
        rem=F**2*(5+e_cross)
        norm=F*(15 + 15*2**2*22)
        need(rem<C3 and norm<C2,"relative Schur two constants")
        need((1/(1-radial)-1)*D<=Q(1,2),"finite lag radial comparison")
        need(2*C3*beta*D+C2**2*beta**2*D<Q(1,4),"relative loss exceeds Taylor remainder")
        need(beta**2/(160000*3**3)<radial,"analytic gap is inside the radial test window")
        windows.append(dict(raw_routing_dominance_constant=raw,first_order_mass_comparison=D,
                            radial_margin=str(radial),normalized_beta_window=str(beta),
                            worst_literal_dimension=int(beta/Q(1,10**80)),
                            relative_scalar_remainder_constant=str(rem),
                            relative_schur_vector_constant=str(norm),dual_weight_cap=str(F)))
    return dict(windows=windows,Q_resolvent_upper=22,
                spectral_radius_deficit="beta^2/(160000 N^3)",axis_support_orbit_control=orbit)


def mm(A,B):
    return tuple(tuple(sum((x*y for x,y in zip(row,col)),Q(0))
                       for col in zip(*B)) for row in A)


def mp(A,B):
    return tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(A,B))


def ms(A,s):
    return tuple(tuple(s*x for x in a) for a in A)


def ident(n):
    return tuple(tuple(Q(int(i==j)) for j in range(n)) for i in range(n))


def inv(A):
    n=len(A)
    v=[list(a+b) for a,b in zip(A,ident(n))]
    for j in range(n):
        k=next(i for i in range(j,n) if v[i][j])
        v[k],v[j]=v[j],v[k]
        v[j]=[x/v[j][j] for x in v[j]]
        for k in range(n):
            if k!=j:
                z=v[k][j]
                v[k]=[x-z*y for x,y in zip(v[k],v[j])]
    return tuple(tuple(a[n:]) for a in v)


def matrix_controls():
    # A represents the real skew generator iK. F_4 and E are exact
    # polynomials, to distinguish the algebraic Schur factoring from an
    # approximation assertion for the native infinite operator.
    K=((0,0,-1,-2),(0,0,-1,-2),(1,1,0,3),(2,2,-3,0))
    I=ident(4); P=((1,0,0,0),(0,1,0,0),(0,0,0,0),(0,0,0,0))
    Qp=mp(I,ms(P,-1))
    B=((0,0,0,0),(0,0,0,0),(0,0,Q(1,2),0),(0,0,0,Q(2,3)))
    K2=mm(K,K); K3=mm(K2,K); K4=mm(K3,K)
    rows=[]
    for beta,z in product((Q(1,100),Q(-1,200),Q(1,10**6)),(Q(9,10),Q(1),Q(-1))):
        F=mp(mp(mp(mp(I,ms(K,beta)),ms(K2,beta**2/2)),ms(K3,beta**3/6)),ms(K4,beta**4/24))
        E=mp(mp(mp(I,ms(K,beta/2)),ms(K2,beta**2/6)),ms(K3,beta**3/24))
        dF=mp(F,ms(I,-1))
        need(dF==mm(ms(K,beta),E)==mm(E,ms(K,beta)),"exact exponential-polynomial factorization")
        R0=inv(mp(ms(I,z),ms(B,-1)))
        R=inv(mp(ms(I,z),ms(mm(mm(Qp,F),B),-1)))
        R0=mm(Qp,R0); R=mm(Qp,R)
        need(mp(R,ms(R0,-1))==mm(mm(R,mm(mm(Qp,dF),B)),R0),"exact Q resolvent identity")
        x=mp(mm(P,F),mm(mm(mm(mm(mm(P,dF),B),R),Qp),dF))
        quadratic=ms(mp(ms(mm(P,K2),Q(1,2)),
                        mm(mm(mm(mm(mm(P,K),B),R0),Qp),K)),beta**2)
        D3=mp(ms(K,beta**3/6),ms(K2,beta**4/24))
        re=mp(mm(mm(mm(mm(E,B),R),Qp),E),ms(mm(mm(B,R0),Qp),-1))
        mid=mp(D3,ms(re,beta**2))
        tail=mm(mm(mm(P,K),mid),K)
        need(mm(x,P)==mm(mp(mp(P,quadratic),tail),P),"relative Schur remainder has K on both ends")
        first=None
        for mu in (Q(1),Q(1,2),Q(1,10**6),Q(0)):
            g=((Q(1),),(mu-1,),(Q(0),),(Q(0),))
            Ag=mm(K,g)
            form=lambda h,j:sum(a[0]*b[0] for a,b in zip(h,j))
            Rg=mm(tail,g)
            E0=form(g,Rg)
            need(E0==-form(Ag,mm(mid,Ag)),"dual pairing exposes both first-order vectors")
            if first is None: first=E0
            need(E0==mu**2*first,"exact quadratic scaling toward the kernel")
        rows.append(dict(beta=str(beta),candidate_z=str(z),kernel_approach_controls=4))
    return rows


if __name__=="__main__":
    pi_check()
    print(json.dumps(dict(
        scope="Exact sampled integer and rational controls, not a formalization of the all-moduli analytic FGR and trace-class theorem.",
        native_routing=[route_controls(COARSE),route_controls(SHARP)],
        rational_constants=rational_constants(),
        exact_schur_factorization_toy=matrix_controls(),
    ),indent=2,sort_keys=True))
