#!/usr/bin/env python3
"""Exact native axis Weyls, FGR orbit Gram, and odd-modulus graph controls."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import gcd
import json

from replay_native_adaptive_cutoff import (
    T, ZERO, abs_le, act, add, mod, need, neg, root_reduce,
)
from replay_native_anisotropic_force import native_modes

TI = (3,-2,-4,3)
E1, E2 = (1,0), (0,1)
AXES=(E1,neg(E1),E2,neg(E2))


def signed_act(v,m):
    for _ in range(abs(m)):
        v=act(T if m>=0 else TI,v)
    return v


def sigma(v,w):
    return v[0]*w[1]-v[1]*w[0]


def check_orbits():
    C={(k,l):(a,b) for k,l,a,b,_ in native_modes()}
    need(all(v in C for v in AXES) and ZERO not in C,"four nonzero seeds and zero constant")
    U=lambda v:(v[0],Q(v[1],2))
    q=lambda v:2*v[0]**2-v[1]**2
    for v in C:
        need(q(v)!=0 and abs_le(*U(v),10) and abs_le(v[0],-U(v)[1],10),
             "support bound in both eigencoordinates")
        need(q(act(T,v))==q(v),"Pell invariant")
    # 2|us|≥1; the upper bound 10 implies |u|,|s|≥1/20.
    # Since lambda>5, four expanding steps would exceed 10.
    need(Q(1,20)*5**4>10,"full-integer-orbit search cutoff")
    groups=[]
    rest=set(C)
    while rest:
        v=min(rest)
        group={i:signed_act(v,i) for i in range(-3,4) if signed_act(v,i) in C}
        need(v in group.values() and set(group.values())<=rest,"native orbits disjoint")
        groups.append((v,group))
        rest-=set(group.values())
    for e in AXES:
        need(any(group=={0:e} for _,group in groups),"complete Pell orbit is a singleton on support")
    need(min(C[e][0]**2+C[e][1]**2 for e in AXES)==400,
         "minimum seed coefficient modulus is 1/200")
    return C, groups, dict(support_size=len(C),orbit_count=len(groups),exact_integer_search_radius=3,
                           axes=[dict(label=e,four_thousand_g=C[e]) for e in AXES],
                           nonsingleton_support_orbits=[list(g.values()) for _,g in groups if len(g)>1])


def lie_control(N):
    labels={mod(e,N) for e in AXES}
    unit=nonunit=steps=0
    def bracket(e,v):
        nonlocal unit,nonunit,steps
        e=mod(e,N); v=mod(v,N)
        need(e in labels and v in labels,"bracket only uses generated labels")
        s=sigma(e,v)
        need(s%N!=0,"commutator is nonzero even when determinant is a nonunit")
        w=mod(add(e,v),N)
        need(w!=ZERO,"never generate scalar by a commutator")
        steps+=1
        if gcd(s,N)>1: nonunit+=1
        else: unit+=1
        labels.add(w)
        return w
    w=bracket(E1,E2)
    for _ in range(N-1):
        w=bracket(E1,w)
    for a in range(1,N):
        w=(a,1)
        for _ in range(N-1):
            w=bracket(E2,w)
    for b in range(1,N):
        bracket(neg(E1),(1,b))
    need(labels==set(product(range(N),repeat=2))-{ZERO},"all primitive and nonprimitive Weyl modes")
    return dict(N=N,generated_modes=len(labels),unit_determinant_witnesses=unit,
                nonunit_nonzero_determinant_witnesses=nonunit,
                nonprimitive_modes=sum(gcd(gcd(a,b),N)>1 for a,b in labels))


def alias(v,N):
    w=mod(v,N)
    d=((v[0]-w[0])//N,(v[1]-w[1])//N)
    return w,(-1)**((w[0]*d[1]+w[1]*d[0]+N*d[0]*d[1])%2)


def point_weyl(v,j,N):
    k,c=v
    return (j-c)%N,(k*(2*j-c))%(2*N)


def alias_control():
    count=0
    # Compare ordinary-half formulas to sparse matrix entries, on negative
    # lifts and nonprimitive/composite residue classes.
    for N in (3,5,9,15,21):
        V=list(product((-N-1,-N,-2,0,1,N-1,N+2),repeat=2))
        for v,w,j in product(V,V,(0,1,N-1)):
            k,a=point_weyl(w,j,N)
            i,b=point_weyl(v,k,N)
            t,c=point_weyl(add(v,w),j,N)
            need(i==t and (a+b-c+sigma(v,w))%(2*N)==0,"ordinary Weyl cocycle sign")
            vr,s=alias(v,N)
            r,d=point_weyl(vr,j,N)
            i,e=point_weyl(v,j,N)
            need(i==r and (e-d)% (2*N)==(0 if s==1 else N),"ordinary half shift aliases")
            _,s2=alias(neg(v),N)
            _,t2=alias(neg(vr),N)
            need(s*s2==t2,"opposite lifts exactly cancel in X_f")
            count+=1
        for e,v,n in product(AXES,V,((1,-1),(-1,0),(0,1),(2,2))):
            a=add(v,(N*n[0],N*n[1]))
            _,s=alias(add(v,e),N)
            _,t=alias(neg(v),N)
            _,s1=alias(add(a,e),N)
            _,t1=alias(neg(a),N)
            need(s*t*s1*t1==(-1)**(sigma(e,n)%2),"output Weyl alias matches sine sign")
    return count


def p_add(V,k,p,a=1):
    for i,c in p.items():
        V[k][i]+=a*c


def p_dot(A,B,q):
    p=Counter()
    for k,H in A.items():
        if k not in B: continue
        for a,b in H.items():
            for c,d in B[k].items():
                p[(c-a)%q]+=b*d
    return p



def comm_exp(e,f,N,mult=(1,0)):
    # Weyl-basis exact commutator with X_f and ordinary half-angle carrier.
    ans=defaultdict(Counter)
    q=4*N
    for v in f:
        vel=add(v,e)
        d=f[v]-f[mod(vel,N)]
        if not d: continue
        a,sa=alias(vel,N)
        b,sb=alias(neg(v),N)
        j=2*sigma(e,v)
        p_add(ans,(a,b),{(-j)%q:1,j%q:-1} if (2*j)%q else {},d*sa*sb*mult[0])
        p_add(ans,(a,b),{(-j+N)%q:1,(j+N)%q:-1} if (2*j)%q else {},d*sa*sb*mult[1])
    return ans


def graph_exp(e,f,N):
    # 4 sin²(pi sigma/N)=2-zeta_(2N)^sigma-zeta_(2N)^(-sigma).
    E=Counter()
    q=4*N
    for v in f:
        d=abs(f[v]-f[mod(add(v,e),N)])**2
        e0=4*sigma(e,v)
        E[0]+=2*d
        E[e0%q]-=d
        E[-e0%q]-=d
    return E


def h_on(v,w,j,N):
    a,e=point_weyl(v,j[0],N)
    b,d=point_weyl(w,j[1],N)
    return (a,b),2*(e+d)


def position_comm_norm(e,f,N):
    # Independent sparse position-matrix multiplication, no Weyl algebra.
    q=4*N
    regs=tuple(f)
    coeff=defaultdict(Counter)
    for j in regs:
        for v in regs:
            A=f[v]
            if not A: continue
            V=neg(v)
            k,b=h_on(v,V,j,N)
            for x1,x2 in ((e,ZERO),(ZERO,e)):
                a,c=h_on(x1,x2,k,N)
                coeff[a,j][(b+c)%q]+=A
                z,c=h_on(x1,x2,j,N)
                a,b1=h_on(v,V,z,N)
                coeff[a,j][(b1+c)%q]-=A
    return p_dot(coeff,coeff,q)


def comm_controls():
    rows=[]
    for N in (3,5,9,15,21):
        V=tuple(product(range(N),repeat=2)); q=4*N
        f={(a,b):((31*a+19*b+7*a*b+3)%17)-8 for a,b in V}
        axes_norms=[]
        fixtures=AXES+((N+1,-N),(2,-3))
        for e in fixtures:
            E=graph_exp(e,f,N)
            coeff=comm_exp(e,f,N)
            C=p_dot(coeff,coeff,q)
            need(root_reduce(C,q)==root_reduce(E,q),"exact Weyl norm to weighted graph identity")
            if N<=9:
                P=position_comm_norm(e,f,N)
                need(root_reduce(P,q)==root_reduce({i:N*N*z for i,z in E.items()},q),
                     "independent position matrix commutator and normalized HS comparison")
            axes_norms.append(dict(generator=e,nonzero_edge_differences=sum(
                f[v]!=f[mod(add(v,e),N)] and sigma(e,v)%N!=0 for v in V)))
        rows.append(dict(N=N,fixtures=axes_norms,independent_position_multiplication=(N<=9)))
    return rows


def centered(z,N):
    return (z+N//2)%N-N//2


def walk(v,u,coordinate,N):
    x=v
    delta=centered(u[coordinate]-v[coordinate],N)
    step=1 if delta>=0 else -1
    edges=[]
    for _ in range(abs(delta)):
        a,b=x
        y=((a+step)%N,b) if coordinate==0 else (a,(b+step)%N)
        # Equation uses only the +axis generator, treating each edge once.
        edges.append((coordinate,x if step==1 else y))
        x=y
    return x,edges


def graph_routing(N):
    V=tuple(v for v in product(range(N),repeat=2) if v!=ZERO)
    M=N//2
    root=(M,M)
    charges=[Counter(),Counter()]
    f={v:Q((31*v[0]+13*v[1]+v[0]*v[1])%19-9) for v in V}
    h={v:Q(((v[0]+v[1])*(v[0]-3*v[1]))%11-5) for v in V}
    real_imag_check=0
    for i,g in enumerate((f,h)):
        mean=sum(g.values())/len(V)
        qg={v:x-mean for v,x in g.items()}
        need(sum(qg.values())==0,"variance excludes isolated zero vertex")
        err=Counter()
        for v in V:
            k=0 if abs(centered(v[1],N))>=abs(centered(v[0],N)) else 1
            w,leg1=walk(v,root,k,N)
            u,leg2=walk(w,root,1-k,N)
            need(u==root and len(leg1)<=M and len(leg2)<=M,"shortest nonzero-line routes")
            need(sum((qg[a]-qg[b])**2 for a,b in ((v,w),(w,u)))*2
                   >= (qg[v]-qg[u])**2,"two-leg Cauchy")
            for phase,leg in enumerate((leg1,leg2)):
                for e,x in leg:
                    a=abs(centered(x[1-e],N))
                    need(a!=0,"route traverses no missing modular edge")
                    wgt=Q(16*a*a,N*N)
                    if i==0: charges[phase][e,x]+=Q(len(leg),wgt)
                    err[phase]+=len(leg)*(qg[x]-qg[mod(add(x,(E1,E2)[e]),N)])**2
        E=Q(0)
        for x in V:
            for e in (0,1):
                a=abs(centered(x[1-e],N))
                if not a: continue
                E+=Q(16*a*a,N*N)*(qg[x]-qg[mod(add(x,(E1,E2)[e]),N)])**2
        var=sum(a*a for a in qg.values())
        rootvar=sum((a-qg[root])**2 for a in qg.values())
        need(var<=rootvar<=2*(err[0]+err[1])<=Q(9,16)*N**3*E,
             "weighted graph Poincare on variance, exact lower-sine rational weights")
        real_imag_check+=1
    c1=max(charges[0].values(),default=0); c2=max(charges[1].values(),default=0)
    need(c1<=Q(3,32)*N**3 and c2<=Q(3,16)*N**3,"uniform weighted route congestion")
    return dict(N=N,vertices=len(V),max_phase_one_charge=str(c1),max_phase_two_charge=str(c2),
                normalized_combined_congestion=str(Q(2*(c1+c2),N**3)),
                rational_energy_fixtures=real_imag_check)


def transport(A,m,N):
    C=defaultdict(Counter)
    for (v,w),P in A.items():
        a,s=alias(signed_act(v,m),N)
        b,t=alias(signed_act(w,m),N)
        p_add(C,(a,b),P,s*t)
    return C


def cycles_mod(N):
    cycles=[]
    rest=set(product(range(N),repeat=2))-{ZERO}
    while rest:
        a=min(rest); v=a; c=[]
        while v in rest:
            rest.remove(v)
            c.append(v)
            v=mod(act(T,v),N)
        need(v==a,"finite bare permutation cycles")
        cycles.append(c)
    return cycles


def fgr_controls(C,groups):
    rows=[]
    for N in (3,5,9,15,21):
        V=list(product(range(N),repeat=2)); q=4*N
        cy=cycles_mod(N)
        for z in (1,-1):
            f={v:0 for v in V}
            if z==1:
                need(len(cy)>=2,"two nonzero permutation cycles for +1 test")
                for v in cy[0]: f[v]=len(cy[1])
                for v in cy[1]: f[v]=-len(cy[0])
            else:
                c=next((x for x in cy if len(x)%2==0),[])
                if not c: continue
                for i,v in enumerate(c): f[v]=(-1)**i
            need(f[ZERO]==0 and sum(f.values())==0 and any(f.values())
                 and all(f[mod(act(T,v),N)]==z*f[v] for v in V),
                 "choose nontrivial bare eigenspaces outside the permanent permutation span")
            A={n:comm_exp(n,f,N,(-g[1],g[0])) for n,g in C.items()}
            for n,Vn in A.items():
                need(all(mod(add(v,w),N)==mod(n,N) for v,w in Vn),
                     "kick preserves lattice/fiber equivariance")
            diag=Counter()
            for Vn in A.values(): diag.update(p_dot(Vn,Vn,q))
            pair=Counter()
            for n,Vn in A.items():
                for j in range(1,4):
                    w=signed_act(n,j)
                    if w not in A: continue
                    d=p_dot(A[w],transport(Vn,j,N),q)
                    for b,d0 in d.items():
                        pair[b]+=z**j*d0
                        pair[-b%q]+=z**j*d0
            diag.update(pair)
            sum_of_squares=Counter()
            singleton_terms=0
            for n,d in groups:
                W=defaultdict(Counter)
                for j,w in d.items():
                    for k,Z in transport(A[w],-j,N).items():
                        p_add(W,k,Z,z**(j%2))
                sq=p_dot(W,W,q)
                sum_of_squares.update(sq)
                if n in AXES:
                    ax=graph_exp(n,f,N)
                    a,b=C[n]
                    need(root_reduce(sq,q)==root_reduce({k:(a*a+b*b)*w for k,w in ax.items()},q),
                         "isolated FGR term exactly equals native coefficient squared times graph energy")
                    singleton_terms+=int(bool(root_reduce(sq,q)))
            need(root_reduce(diag,q)==root_reduce(sum_of_squares,q),
                 "direct signed return covariance equals full orbit Gram square")
            need(singleton_terms>0,"positive graph witness in nontrivial bare eigenspace")
            rows.append(dict(N=N,bare_phase=z,nonzero_sample_coefficients=sum(v!=0 for v in f.values()),
                             smallest_cycle=min(map(len,cy)),longest_cycle=max(map(len,cy)),
                             active_singleton_terms=singleton_terms,
                             number_of_full_support_orbits=len(groups)))
    return rows


def rational_margins(N):
    beta=Q(N,10**80)
    B=Q(20,21); A=2*2*Q(117,100)*Q(31,10)
    need(A<15,"native weighted generator upper")
    need(B*(1+30*Q(1,10**6))<1-Q(1,22),"finite Schur Q inverse bounds")
    need(22*30*21<14000,"resolvent difference upper")
    T3=225*22*30+15*14000*30+15*21*225+1125
    D=Q(15**2,2)+15**2*21
    lip=15**2*21**2
    need(T3<7*10**6 and D<5000 and lip<10**5,"Taylor and Schur constants")
    need(5000+7*10**6*Q(1,10**6)<6000,"distance to bare spectrum")
    distance=6000*beta**2
    gap=Q(4,N**4)
    kappa=Q(1,80000*N**3)
    err_over_beta_sq=14*10**6*beta+(3*10**7*N**4+12*10**8)*beta**2
    squared_over_beta_sq=6000**2*beta**2
    need(distance<gap/2 and 3000*N**4*beta**2<Q(1,2),"bare phase isolation")
    if N<=10**5:
        need((3*10**7*N**4+12*10**8)*beta<6*10**6,
             "Schur projection error below 2 times 10^7 beta^3")
    need(2*err_over_beta_sq+squared_over_beta_sq<kappa,
         "strict inward FGR gap dominates errors at literal tau")
    return dict(N_upper=N,beta_upper=str(beta),max_native_weighted_generator_norm=str(A),
                Schur_remainder_integer_upper=T3,D_rational_upper=str(D),
                D_lipschitz_integer_upper=lip,bare_gap_lower=str(gap),
                damping_lower=str(kappa),error_over_beta_squared_upper=str(err_over_beta_sq),
                rescaled_inward_margin_at_least=str(kappa))


if __name__=="__main__":
    C,groups,orbits=check_orbits()
    print(json.dumps(dict(
        scope="Exact arithmetic finite controls and rational margins; the operator perturbation and trace-class arguments are external analytic proofs.",
        complete_integer_seed_orbit_arithmetic=orbits,
        constructive_composite_Weyl_generation=[
            lie_control(N) for N in tuple(range(3,40,2))+(45,63,105,225,315)],
        ordinary_half_alias_matrix_entry_checks=alias_control(),
        exact_cyclotomic_commutator_graph_identity=comm_controls(),
        exact_rational_Poincare_routes=[graph_routing(N) for N in (3,5,9,15,21,35,65)],
        exact_signed_FGR_return_covariance_to_Gram=fgr_controls(C,groups),
        literal_tau_rational_margins=[rational_margins(N) for N in (10**5,2*10**16)],
    ),indent=2,sort_keys=True))
