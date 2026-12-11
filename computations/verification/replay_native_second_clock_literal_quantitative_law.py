#!/usr/bin/env python3
"""All conservative errors are rational; independent Bessel integral is only a sanity check."""
from fractions import Fraction as Q
from math import lcm,factorial
import json,mpmath as mp
from replay_native_two_clock_exact_action_filtration import terminal_moments
from pathlib import Path
HERE=Path(__file__).parent
def ck(v,s):
    if not v:raise ArithmeticError(s)
def run():
    J=json.loads((HERE.parent.parent/'evidence'/'executions'/'20261211'/'native-low-clock-filtration'/'native_two_clock_exact_action_filtration.json').read_text())['exact_action_derivative_jets'];D=[lcm(*(x[2] for x in r)) for r in J];ck(D==[500,10**6,8000000000,6000000000000,768000000000000000,240000000000000000000,184320000000000000000000000],'exact high jet denominators')
    H=10**22;S=Q(1,10**4);s=Q(7,10**80);rel=[]
    # Holomorphic continuation: elementary e^x≤1/(1−x) for 0≤x<1. Use e<11/4.
    ck(2*Q(11,4)<6 and 18*Q(11,4)<50 and 180*Q(11,4)<500,'Wiener strip margins')
    ck(Q(3,2)*50*S<Q(1,100) and Q(3,2)*7*(1/(1-500*S)-1)<Q(56,100),'paired continuation strict contraction')
    # note text obtains <.54 using one further positive geometric bound from e^x series.
    eupper=1+500*S+(500*S)**2/(2*(1-500*S));ck(Q(3,2)*7*(eupper-1)<Q(54,100),'displayed .54')
    for j in range(7):
        x=Q(1,81*10**12*H*(j+1)) if j<=1 else Q(1,D[j]*(j+1));tail=14*H*s/S**(j+1);ck(2*tail<x,'pinned actual nonresonance at each possible first order');rel.append(str(tail/x))
    Dm=H//22;K=H//18;n=Dm//16;delta=Q(24,n);eps=Q(25**16,31*24**31);W=Q(1120,K)+Q(1,10**69);KS=1152*delta+2*eps+Q(72,10**69);ck(W<Q(3,10**18) and KS<Q(1,10**15),'both full distribution distance constants');ck(16*(n-1)<=Dm and 18*(K-1)<=H,'exact bandwidth support');ck(16*12*H*Q(1,10**80)<1,'no progression alias');ck(25**16<31*24**31,'positive kernel tails');
    L=list(map(Q,terminal_moments(40)));P=[y*Q(-1,2)**i/factorial(i) for i,y in enumerate(L)];lo=sum(P[:-1]);hi=sum(P);trueLo=lo-W/2;trueHi=hi+W/2;z=Q(565339354755424,10**15);Z=Q(565339354755427,10**15);ck(z<trueLo<=trueHi<Z,'claimed strict literal Laplace bracket')
    mp.mp.dps=75;val=8*mp.quad(lambda k:k*mp.exp(-4*k*k)*mp.besselj(0,k)**8*mp.besselj(0,mp.sqrt(2)*k)**2,[0,1,2,4,8]);to=lambda r:mp.mpf(r.numerator)/r.denominator;ck(to(lo)<val<to(hi) and mp.exp(-256)<mp.mpf('1e-110'),'second integral formula, with analytic far-tail bound; quadrature itself is a numeric sanity control')
    return dict(pinned_tau='1e-80',empirical_limit='odd dimension tends to infinity at m=2 fixed',no_surviving_nonzero_character_l1_through=str(H),exact_common_jet_denominators=list(map(str,D)),certified_tail_over_minimum_leading_coefficient=list(rel),matched_moments_through=str(Dm),wasserstein_rational_upper=str(W),wasserstein_decimal_upper=mp.nstr(to(W),25),kolmogorov_rational_upper=str(KS),kolmogorov_decimal_upper=mp.nstr(to(KS),25),smoothing=dict(kernel_power=16,degree_per_factor=str(n),angle_radius=str(delta),angular_tail_upper=str(eps)),bounded_haar_test=dict(name='exp(-|Tr U^2|^2/2)',physical_rational_lower=str(trueLo),physical_rational_upper=str(trueHi),printed_strict_interval=['0.565339354755424','0.565339354755427'],uncoupled_walk_Bessel_integral_numeric=mp.nstr(val,65),haar_large_dimension='1/2'))
if __name__=='__main__':print(json.dumps(run(),indent=2))
