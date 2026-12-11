#!/usr/bin/env python3
"""Exact finite nonnormal-power controls and rational near-forcing margins."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
import json

from replay_native_anisotropic_force import abs2, balanced, le, qpair, scale, sub


def need(v,what):
    if not v:
        raise ArithmeticError(what)


def msum(A,B):
    return tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(A,B))


def ms(A,s):
    return tuple(tuple(s*x for x in a) for a in A)


def mm(A,B):
    return tuple(tuple(sum((x*y for x,y in zip(a,b)),Q(0))
                       for b in zip(*B)) for a in A)


def tr(A):
    return sum(a[i] for i,a in enumerate(A))


def tp(A):
    return tuple(zip(*A))


def ident(n):
    return tuple(tuple(Q(int(i==j)) for j in range(n)) for i in range(n))


def diag(v):
    return tuple(tuple(x*int(i==j) for j in range(len(v))) for i,x in enumerate(v))


def outer(u,v):
    return tuple(tuple(x*y for y in v) for x in u)


def power(A,p):
    R=ident(len(A))
    for _ in range(p):
        R=mm(R,A)
    return R


def positive_transfer_toy():
    W=((1,1,1,1),(1,-1,1,-1),(1,1,-1,-1),(1,-1,-1,1))
    u=tuple(tuple(Q(x,2) for x in w) for w in W)
    need(mm(u,tp(u))==ident(4),"rational orthonormal constant and Walsh carriers")
    P=outer(u[0],u[0])
    B=msum(outer(u[1],u[2]),outer(u[2],u[3]))
    A=ms(B,Q(1,3))
    L=msum(P,A)
    H=diag(tuple(3+x+y for x,y in zip(W[1],W[2])))
    phase=diag(W[2])
    need(all(x>0 for row in L for x in row) and all(sum(row)==1 for row in L)
         and all(sum(row)==1 for row in tp(L)), "strict positive doubly stochastic transfer")
    need(mm(L,tp(L))!=mm(tp(L),L),"positive transfer is nonnormal")
    need(mm(H,L)!=mm(L,H),"positive tested multiplier does not commute with the transfer")
    need(mm(A,P)==mm(P,A)==ms(P,0),"permanent constant split")
    need(power(A,2)!=ms(P,0) and power(A,3)==ms(P,0),"nonpermanent spectral radius exactly zero")
    a=tuple(tr(power(A,j)) for j in (1,2,3,4))
    b=tuple(tr(mm(H,power(A,j))) for j in (1,2,3,4))
    z=tuple(tr(mm(phase,power(A,j))) for j in (1,2,3,4))
    need(a==(0,0,0,0) and b==(Q(1,3),Q(1,9),0,0) and z[1]==Q(1,9),
         "untwisted spectra do not determine the noncommuting weighted power traces")
    need(tr(mm(H,P))==3 and tr(mm(phase,P))==0,"multiplier permanent trace depends on mean")
    C=msum(P,msum(outer(u[1],u[1]),outer(u[3],u[3])))
    inner=mm(mm(C,L),C)
    exact=mm(mm(C,power(L,2)),C)
    need(inner==P and exact!=power(inner,2),"punctured Fourier cutoff loses a two-step transition")
    need(tr(mm(H,exact))==3+Q(1,9) and tr(mm(H,power(inner,2)))==3,
         "weighted trace of true cutoff power is not power of the cutoff transfer")
    # Exact contour residues, finite Laurent series on complement.
    U=msum(ident(4),ms(P,-1))
    for z0 in (Q(1,5),Q(1,2),Q(3,4)):
        R=msum(ms(U,1/z0),msum(ms(A,1/z0**2),ms(power(A,2),1/z0**3)))
        Z=msum(ms(U,z0),ms(A,-1))
        need(mm(Z,R)==mm(R,Z)==U,"exact nonnormal resolvent Laurent series")
    residues={1:U,2:A,3:power(A,2)}
    for m in range(1,6):
        cp=residues.get(m+1,ms(A,0))
        need(cp==power(A,m),"coefficient of z^-1 in exact true-power Cauchy formula")
    return dict(order=4,min_positive_entry=str(min(x for row in L for x in row)),
                complementary_spectral_radius=0,untwisted_trace_powers=[str(x) for x in a],
                positive_multiplier=tuple(H[i][i] for i in range(4)),
                twisted_trace_powers=[str(x) for x in b],
                zero_mean_phase_trace_powers=[str(x) for x in z],
                true_weighted_cutoff_second_power=str(tr(mm(H,exact))),
                weighted_power_of_cutoff=str(tr(mm(H,power(inner,2)))),
                exact_residue_checks=5)


def near_forcing_margins():
    x=Q(1,10**6)
    d0=Q(1,1000)
    old=800
    bound=801
    need(old+3*d0<bound and Q(bound,100)*Q(10,7)<12,
         "forcing increases alignment defect coefficient only to below 12")
    need(Q(18,25)>Q(21,25)**2 and 12*x*x<Q(1,100),
         "same aligned doublet Gram gap persists throughout forcing window")
    need((Q(21,25)-Q(1,100))**2/2>Q(1,3),
         "unit-phase raw loss exceeds 1/3")
    radial=Q(1,10**4)
    need(Q(1,3)-radial/(2*(1-radial))>Q(1,4),
         "radial raw loss exceeds 1/4")
    total=40000*x+2*d0+bound*bound*x*x
    need(total<Q(1,4), "absorbs both the vector square and the additive forcing")
    e0=1 - Q(20,21)*(1+16*x)-radial
    need(e0>Q(1,22) and 22*16*x<1,"Q resolvent and Schur connector estimates")
    # m_schur >= 0.001 beta² kappa = (16/1000) eta_bind.
    need(2*Q(1,16)<Q(1,4), "candidate radius lies outside the contradiction square gap")
    need(4/(16*d0)+22<300, "absolute full inverse constant (for eta_bind<=1)")
    return dict(beta_times_s_upper=str(x),forcing_coefficient=str(d0),
                pre_square_propagated_vector_constant=bound,
                max_relative_squared_error=str(total),square_gap_fraction="1/4",
                radial_ring_deficit="beta^2 kappa / 16",shear_connector_bound=2,
                Q_resolvent=22,full_resolvent_upper_constant=300,
                minimum_schur_singular_value_over_eta="16/1000")


def algebraic_schur_toy():
    # A true contractive/rotational two-state block with Q part. Cayley
    # parametrization gives exact rational near-identity unitary kicks.
    out=[]
    for q,s,beta,scaled_b in product((Q(1,5),Q(3,5),Q(20,21)),(1,3),
                              (Q(1,10**7),Q(-1,10**8)),(Q(1,100),Q(2))):
        b=s*scaled_b
        x=beta*b/2
        a, c=2*x/(1+x*x),(1-x*x)/(1+x*x)
        L=((c,-a*q),(a,c*q))
        need(mm(tp(L),L)==diag((1,q*q)) and mm(L,tp(L))!=mm(tp(L),L),
             "rational genuine kick and nonnormal block")
        eta=beta*beta*b*b/16
        z=1-eta
        R=1/(z-c*q)
        d=z-c+a*a*q*R
        delta0=c-1-a*a*q*R
        need(z-1==delta0+d,"exact forced constant Schur equation")
        need(d>=beta*beta*b*b/1000 and R<=22,"exact toy separation from near-forcing range")
        E=((Q(1),), (R*a,))
        F=((Q(1),-a*q*R),)
        resolve=msum(ms(mm(E,F),1/d),((Q(0),Q(0)),(Q(0),R)))
        Z=msum(ms(ident(2),z),ms(L,-1))
        need(mm(Z,resolve)==mm(resolve,Z)==ident(2),"exact two-space block inverse identity")
        need(sum(y*y for row in resolve for y in row)<(300/eta)**2,
             "full resolvent Frobenius bound in rational toy")
        out.append(dict(q=str(q),s=s,beta=str(beta),raw_score_norm=str(b),
                        exact_Schur_over_beta_sq_score_sq=str(d/(beta*beta*b*b))))
    return out


def weight_control():
    count=0
    mx=qpair(0)
    for k,c,N,a,b in product(range(-4,5),range(-4,5),(3,9,21),range(-2,3),range(-2,3)):
        u,s=balanced(k,c)
        v,t=balanced(k+N*a,c+N*b)
        old=sub(abs2(s),abs2(u)); new=sub(abs2(t),abs2(v))
        delta=scale(sub(new,old),Q(1,16))
        limit=qpair(Q(N*max(abs(a),abs(b)),8))
        need(le(abs2(delta),limit),"H_l twisted multiplier anisotropic endpoint bound")
        if le(mx,abs2(delta)): mx=abs2(delta)
        count+=1
    return dict(exact_quadratic_field_shift_checks=count,
                bound="exp(N ||ell||_infinity / 8)",
                maximum_log_shift_as_a_plus_b_sqrt2=list(map(str,mx)))


def log2_upper_fraction(q):
    n,d=q.numerator,q.denominator
    e=max(0,n.bit_length()-d.bit_length())
    return e if n<=d*2**e else e+1


def growth_guards():
    # Concrete exact fixtures; the analytic argument uses bivariate o(N²).
    out=[]
    for N,B in ((10**40+1,1),(10**50+1,2),(10**60+1,100)):
        s=B*N
        beta=Q(1,N*N)
        m=N**20
        L=isqrt(N)
        kappa0=Q(1,10**10*s*s*N**12)  # illustrative conservative c_0
        eta=beta**2*kappa0/16
        C=Q(300*7100,1)/eta
        least=(m-1)*eta
        overhead=log2_upper_fraction(C)+(2*s-2)*log2_upper_fraction(Q(N))+Q(N*L,8)
        need(s*beta<Q(1,10**6) and 2*overhead<least,
             "m=N^20 damping beats polynomial prefactors and all L<=sqrt(N) twists")
        out.append(dict(N=N,B=B,s=s,twist_max=L,
                        eta_inverse_integer=int(1/eta),
                        overhead_upper_log_floor=overhead.numerator//overhead.denominator,
                        half_damping_log_floor=least.numerator//(2*least.denominator)))
    return out


if __name__=="__main__":
    print(json.dumps(dict(
        scope="Exact arithmetic finite controls, not a spectral or local-statistics theorem.",
        nonnormal_positive_transfer=positive_transfer_toy(),
        near_forcing_rational_bounds=near_forcing_margins(),
        rational_Schur_resolvent_fixture=algebraic_schur_toy(),
        exact_twist_weight_shift_checks=weight_control(),
        polynomial_clock_overhead_fixtures=growth_guards(),
    ),indent=2,sort_keys=True))
