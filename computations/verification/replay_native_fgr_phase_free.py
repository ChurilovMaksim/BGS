#!/usr/bin/env python3
"""Rational controls for the all-constant-fiber r=2 FGR estimate."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path


def graph_capacity(M):
    """Sum of canonical path resistance bounds using sin(pi a/N)>=2a/N."""
    N=2*M+1
    # Shell r has total initial match deficit 4r², hence N² resistance per shell.
    initial=N*N*M
    # Sum first over shells r<=s; two staircase edges at each level s.
    stair=N*N*(2*M-1-Q(1,M))
    # At most two wrap edges at level M for all 4M(M+1) points.
    wrap=2*N*N*Q(M+1,M)
    total=initial+stair+wrap
    assert total==N*N*(3*M+1+Q(1,M))
    assert total<=2*N**3
    return total

def graph_guard():
    checks=0
    for M in tuple(range(1,151))+(10**6,10**14,4999999999999999):
        N=2*M+1
        total=graph_capacity(M)
        if M<=150:
            # Independent multiplicity expansion.
            init=sum(Q(N*N,4*r*r)*
                     sum(4*(r-abs(j)) for j in range(-r+1,r)) for r in range(1,M+1))
            stair=Q(N*N,4)*sum(
                sum(8*r for r in range(1,j+1))*(Q(1,j*j)+Q(1,(j+1)**2))
                for j in range(1,M))
            wrap=Q(2*(N*N-1)*N*N,4*M*M)
            assert init+stair+wrap==total
        checks+=1
    # Four seeds suffice; in this lower bound use only the two positive ones.
    min_sq=Q(1,200**2)
    mass_coeff=4*min_sq/2 # canonical resistance ≤2N³
    assert mass_coeff==Q(1,20000)
    assert Q(1,4)*mass_coeff==Q(1,80000)
    return dict(shell_capacity_checks=checks,total_resistance_bound="2 N^3",
                isolated_mass_coefficient="1/(20000N^3)",
                FGR_coefficient_for_quarter_mass="1/(80000N^3)")

def radial_guard():
    # Bound on directions and paths from the explicit routed singleton construction.
    pi_upper=Q(22,7)
    assert 50*pi_upper<158 and 10*157*pi_upper<5000
    assert Q(13,20)-Q(23,100)>Q(1,20)
    assert 1-Q(9,100)>Q(1,20)
    assert 10*20<=2500
    length,ratio,radius=800,2500,800
    # Overcount repeated edge occurrences by length; include signed seeds.
    C=10**20
    assert 2*length**2*ratio**2*(2*radius+1)**2<=C
    # Omitted scores have |g|=1/400; isolated routing seeds have |g|>=1/800.
    conversion=4*4*Q(1,400**2)*C/(4*Q(1,800**2))
    assert conversion==16*C
    window=Q(1,64*C)
    inv_deficit=1/(1-window)-1
    assert inv_deficit<=Q(1,32*C)
    assert inv_deficit*conversion/2<=Q(1,4)
    return dict(difference_energy_domination=C,max_path_edges=length,
                max_weight_ratio=ratio,congestion_radius=radius,
                omitted_mass_domination=16*C,radial_window=str(window))

def perturbation_guard():
    Nmax=10**16
    t=Q(1,10**80)
    B=Nmax*t
    G=15
    J=Q(1,80000)
    assumed_scale=Q(1,10**16)
    assert Nmax**4*t==assumed_scale
    # Use l1 in real and imaginary parts; no floating exponential is needed.
    exp_upper=Q(87,28)
    assert 4*Q(593,500)*exp_upper<G
    assert Q(7,5)**2<2
    # D>=2sqrt(2) gives e^(-sqrt(2)/8)<1/(1+7/40)=40/47.
    bare_upper=Q(40,47)
    b=G*B
    assert b<=Q(1,2)
    exp_small_bound=1/(1-b)
    window=Q(1,64*10**20)
    assert (1-window)-bare_upper*exp_small_bound>=Q(1,21)
    # Both resolvents <=21. The conservative proof permits the second to be <=42.
    cubic_21=(42+21+882+Q(1,3))*G**3
    cubic_42=(84+42+1764+Q(1,3))*G**3
    S=G**2*(Q(1,2)+21)
    assert cubic_21==3_190_500 and cubic_42==6_379_875
    assert cubic_42<7_000_000 and S<5000
    # Uniformly for |beta|N³ <= 10^-16; beta ≤ 10^-16 is more than enough.
    cubic_ratio=7_000_000*assumed_scale/J
    sq_ratio=(5000+7_000_000*assumed_scale)**2*assumed_scale**2/J
    assert cubic_ratio==Q(7,125000) and sq_ratio<Q(3,10**20)
    assert 2*cubic_ratio+sq_ratio<Q(1,1000)
    # Sharper literal-endpoint square remainder; the ratio grows as N^5.
    literal_sq_ratio=(5000+7_000_000*B)**2*B**2*Nmax**3/J
    assert literal_sq_ratio<Q(3,10**68)
    assert t*t/(320000*3)<window  # radial gap beta²/(320000 N³)
    return dict(maximum_N_literal=Nmax,kick=str(t),bare_complement_norm_upper=str(bare_upper),
                normalized_generator_bound=G,each_resolvent_in_window=21,
                explicit_remainder_constant_21=cubic_21.numerator,
                explicit_remainder_constant_42=cubic_42.numerator,
                explicit_second_order_norm_bound=str(S),
                worst_remainder_over_FGR_quadratic=str(cubic_ratio),
                worst_squared_error_over_FGR_quadratic_upper="3/10^20",
                literal_squared_error_ratio_upper="3/10^68",
                sufficient_scale="|beta| N^3 <= 10^-16",
                spectral_radius_upper="1 - beta^2/(320000 N^3), if radial routing incorporated")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    res=dict(status="pass",scope="rational constants; not a formalization of the analytic expansion",
             verifier_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             weighted_graph=graph_guard(),radial_extension=radial_guard(),
             perturbation=perturbation_guard())
    data=json.dumps(res,sort_keys=True,indent=2)+"\n"
    if args.out:
        args.out.write_text(data,encoding="utf-8")
    print(data,end="")

if __name__=="__main__":
    main()
