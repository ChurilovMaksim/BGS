#!/usr/bin/env python3
"""Finite nonidentifiability on an actual deck and a synthetic return cocycle."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd,lcm
import json


T=(3,2,4,3)
S=(3,4,2,3)
I=(1,0,0,1)
ZERO=(0,0)
U=(-7,5,-24,17)
P=(0,1,1,-2)
SMITH=(24,48)
K=9


def need(v,what):
    if not v:
        raise ArithmeticError(what)


def plus(a,b):
    return a[0]+b[0],a[1]+b[1]


def scale(a,k):
    return k*a[0],k*a[1]


def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]


def mod(a,n):
    return a[0]%n,a[1]%n


def act(A,v):
    a,b,c,d=A
    return a*v[0]+b*v[1],c*v[0]+d*v[1]


def mm(A,B):
    a,b,c,d=A
    e,f,g,h=B
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h


def det(A):
    a,b,c,d=A
    return a*d-b*c


def trp(A):
    a,b,c,d=A
    return a,c,b,d


def adj(A):
    a,b,c,d=A
    return d,-b,-c,a


@lru_cache(maxsize=None)
def power(m):
    if not m:
        return I
    R=power(m//2)
    R=mm(R,R)
    return mm(T,R) if m%2 else R


def deck(m):
    a,b,c,d=power(m)
    return a-1,b,c,d-1


def class_of(w):
    a,b=act(U,w)
    return a%24,b%48


def group_add(x,y):
    return (x[0]+y[0])%24,(x[1]+y[1])%48


def group_times(x,k):
    return (k*x[0])%24,(k*x[1])%48


def order(x):
    return lcm(24//gcd(x[0],24),48//gcd(x[1],48))


def ring_clean(A):
    return {i:c for i,c in A.items() if c}


def ring_mul(A,B):
    C=Counter()
    for a,u in A.items():
        for b,v in B.items():
            C[group_add(a,b)]+=u*v
    return ring_clean(C)


def ring_conj(A):
    return {group_times(a,-1):z for a,z in A.items()}


def ring_comb(A,B,u,v):
    return ring_clean({k:u*A.get(k,0)+v*B.get(k,0) for k in set(A)|set(B)})


def high_models(h):
    x=class_of(h)
    D={group_times(x,j):1 for j in range(K)}
    need(len(D)==K,"no alias in K successive Dirichlet frequencies")
    P={k:Q(z,K) for k,z in ring_mul(D,ring_conj(D)).items()}
    L={ZERO:1,x:-1}
    Qh={k:Q(z,2) for k,z in ring_mul(L,ring_conj(L)).items()}
    need(P[ZERO]==Qh[ZERO]==1 and sum(P.values())==K and sum(Qh.values())==0,
         "two nonnegative squared-modulus models with opposite pinned heights")
    return P,Qh


def char_exp(h,c):
    return (2*h[0]*c[0]+h[1]*c[1])%48


def poly_at_primitive48(poly):
    # Phi_48(X)=X^16-X^8+1 since X^8 is a primitive sixth root.
    a=[Q(0)]*48
    for i,c in poly.items():
        a[i%48]+=c
    for i in range(47,15,-1):
        a[i-8]+=a[i]
        a[i-16]-=a[i]
        a[i]=Q(0)
    return {i:ai for i,ai in enumerate(a[:16]) if ai}


def finite_fourier(A,k,chars):
    P=Counter()
    for h in chars:
        v=char_exp(h,k)
        for a,b in A.items():
            P[(char_exp(h,a)-v)%48]+=b
    return poly_at_primitive48({i:Q(b,len(chars)) for i,b in P.items()})


def h_controls():
    L=deck(4)
    need(mm(mm(U,L),P)==(24,0,0,48) and det(U)==1 and det(P)==-1
         and abs(det(L))==24*48,"explicit unimodular Smith certificate")
    low=list(product(range(-2,3),repeat=2))
    represented={class_of(w) for w in low}
    need(len(represented)==len(low),"represented low box has no deck alias")
    hs=((-3,-1),(-3,1))
    found=[]
    chars=list(product(range(24),range(48)))
    phase_checks=0
    pin_checks=[]
    for h in hs:
        x=class_of(h)
        powers=[group_times(x,j) for j in range(1,K)]
        need(order(x)>=2*K-1 and len(set(powers))==K-1
             and all(v not in represented and group_times(v,-1) not in represented for v in powers),
             "nonzero harmonics of both signs avoid all represented low frequencies")
        F,G=high_models(h)
        A=ring_comb(F,G,Q(1,K),-Q(1,K))  # F_a = G+a A.
        need(all(G.get(c,0)==int(c==ZERO) and not A.get(c,0) for c in represented)
             and sum(G.values())==0 and sum(A.values())==1,
             "every pinned scalar by the same affine family of low Fourier moments")
        for c in represented:
            for H in (F,G):
                need(finite_fourier(H,c,chars)==({0:Q(1)} if c==ZERO else {}),
                     "direct compatible-grid exact mean and represented coefficients")
                phase_checks+=1
        found.append(dict(integer_representative=h,smith_coordinates=x,order=order(x),
                          nonzero_positive_multiples=powers,Dirichlet_height=sum(F.values()),
                          mean_Dirichlet=F[ZERO],mean_cosine_model=G[ZERO]))
        for a in (Q(0),Q(1),Q(7,3),Q(K)):
            M=ring_comb(F,G,a/K,1-a/K)
            need(sum(M.values())==a and M[ZERO]==1,"exact pinned convex mixture")
            pin_checks.append(dict(frequency=h,pinned_scalar=str(a),
                                   constant_coefficient=str(M[ZERO]),at_origin=str(sum(M.values()))))
    F,G=high_models(hs[0])
    pinned=ring_comb(F,G,Q(1,K),1-Q(1,K))
    h0=(0,24)
    need(char_exp(h0,class_of(hs[0]))==24,"nonorigin order-two witness character")
    at_witness=sum(z*((-1) if char_exp(h0,a)==24 else 1) for a,z in pinned.items())
    need(at_witness==Q(145,81) and at_witness!=1,"nonconstant and constant models pinned to the same scalar")
    F2,G2=high_models(hs[1])
    need(ring_comb(F2,G2,Q(1,K),1-Q(1,K))!=pinned,
         "two nonconstant models also agree at origin and on low spectrum")
    return dict(native_N=3,clock_m=4,deck_matrix=L,smith_left=U,smith_right=P,
                smith_invariants=SMITH,discrete_character_count=len(chars),
                declared_low_representative_max_norm=2,represented_low_classes=len(represented),
                Dirichlet_height_K=K,chosen_high_frequencies=found,
                exact_discrete_fourier_checks=phase_checks,mixed_pin_checks=pin_checks,
                constant_and_nonconstant_same_pin_example=dict(smith_dual_character=h0,
                    constant_model=str(Q(1)),nonconstant_model_at_character=str(at_witness)))


def compatible(m,Qn):
    L=deck(m)
    d=abs(det(L))
    need(Qn%d==0,"common finite denominator")
    A=adj(trp(L))
    gens=[mod(scale(act(A,(1,0)),Qn//d),Qn),mod(scale(act(A,(0,1)),Qn//d),Qn)]
    out=[ZERO]
    seen={ZERO}
    for v in out:
        for g in gens:
            w=mod(plus(v,g),Qn)
            if w not in seen:
                out.append(w)
                seen.add(w)
    need(len(out)==d and all(mod(act(trp(L),v),Qn)==ZERO for v in out),
         "exact finite compatible torus grid")
    return seen


def sqnorm2(z):
    return z[0]*z[0]+z[1]*z[1]


def trace_energy_3(k):
    unities=((1,0),(0,1),(-1,0),(0,-1))
    total=ZERO
    for j in (1,2,3):
        total=plus(total,unities[(j*k)%4])
    energy=sqnorm2(total)
    need(energy==(9 if k%4==0 else 1),"exact nontrivial fourth root trace-power energy")
    return energy


def finite_orbit_model():
    clocks=(2,3,4,5,6)
    Ms={m:abs(det(deck(m))) for m in clocks}
    Qn=lcm(*Ms.values())
    grids={m:compatible(m,Qn) for m in clocks}
    union=set().union(*grids.values())
    remaining=set(union)
    period={}
    orbits=Counter()
    chosen=set()
    while remaining:
        start=remaining.pop()
        orbit=[start]
        u=mod(act(S,start),Qn)
        while u!=start:
            need(u in remaining,"finite compatible torus orbits partition the union")
            remaining.remove(u)
            orbit.append(u)
            u=mod(act(S,u),Qn)
        d=len(orbit)
        for x in orbit:
            period[x]=d
        orbits[d]+=1
        chosen.add(min(orbit))
    need(ZERO in chosen and period[ZERO]==1 and len(period)==len(union),"pinned fixed point retained")
    trials=[]
    for m in clocks:
        G=grids[m]
        need(all(m%period[x]==0 for x in G)
             and set(x for x,d in period.items() if m%d==0)==G,
             "clock compatibility matches actual primitive-period divisibility")
        base=sum(trace_energy_3(m//period[x]) for x in G)
        origin_default=trace_energy_3(m)
        origin_high=9
        origin_low=9 if m%3==0 else 0  # all third roots once at origin
        high=base-origin_default+origin_high
        low=base-origin_default+origin_low
        need(high-low==origin_high-origin_low,"changing only the fixed-point unitary")
        need(base==len(G)+8*sum(int((m//period[x])%4==0) for x in G),
             "primitive-orbit exceptional repeated clocks counted exactly")
        trials.append(dict(clock=m,compatible_points=len(G),true_period_counts=dict(Counter(period[x] for x in G)),
                           default_energy_mean=str(Q(base,len(G))),
                           origin_high_energy=origin_high,origin_low_energy=origin_low,
                           high_pin_energy_mean=str(Q(high,len(G))),low_pin_energy_mean=str(Q(low,len(G))),
                           all_Fourier_coefficients_pin_perturbation=str(Q(high-low,len(G)))))
    # Every two distinct sampled torus points have sup distance at least
    # 1/Qn. One continuous tent per marked representative with radius
    # 1/(3Qn) therefore gives disjoint supports. At its apex one can put a
    # diagonal phase unitary by exponentiating its tent times the angle list.
    radius=Q(1,3*Qn)
    need(2*radius<Q(1,Qn),"disjoint continuous tent extension of the finite unitary assignments")
    return dict(common_grid_denominator=Qn,compatible_union_size=len(union),
                orbit_counts_by_primitive_period=dict(orbits),marked_representatives=len(chosen),
                torus_tent_radius=str(radius),clock_fixtures=trials,
                construction="One diagonal unitary with nontrivial fourth roots per primitive orbit; identity elsewhere; independent finite-value changes at the fixed point. Continuous tent extension is synthetic, not native.")


def main():
    out=h_controls()
    print(json.dumps(dict(true_deck_nonidentifiability=out,
                          synthetic_finite_toral_orbit_model=finite_orbit_model(),
                          scope="Exact finite countermodels to inference from low Bloch coefficients alone; no analytic assertion about native U_N or its pinned return."),
                     indent=2,sort_keys=True,default=str))


if __name__=="__main__":
    main()
