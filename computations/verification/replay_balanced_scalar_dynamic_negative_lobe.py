#!/usr/bin/env python3
"""Directed constants for balanced microscopic-core renewal; no spectrum fit."""
from fractions import Fraction as Q
from math import factorial
import json


def must(p,name):
    if not p:
        raise ArithmeticError(name)


def exp_sum(x,j):
    return sum((x**k/factorial(k) for k in range(j+1)),Q(0))


def cos_lo(x,j):
    return sum(((-1)**k*x**(2*k)/factorial(2*k) for k in range(j+1)),Q(0))


def main():
    pi_lo,pi_hi=Q(157,50),Q(22,7)
    a,A=Q(7,10),Q(11,10)
    W=Q(8,3)
    v=pi_lo/14
    r=W*(v-v**3/6)*(1-(2*pi_hi/7)**2/320)
    J=Q(16,49)*pi_hi*(Q(5,8)+Q(1,128))
    must(exp_sum(Q(7,2),9)>32 and J<Q(65,100),"Volterra contraction")
    must(r>Q(59,100),"uniform true raw core coefficient")
    strip=Q(214,1000); factor=Q(2081,1000)
    must(2/(1-(A-pi_lo/3)/(2*a))<factor,"ordered strip count")
    must(W*(3*A/2-pi_lo/2)<strip,"negative raw strip")
    must(W*cos_lo(3*a/2,3)*(1-a*a/320)>Q(132,100),"positive raw inner core")
    e3=exp_sum(Q(3),14)
    z=Q(1,2)
    M=sum((6*z**(2*j)/factorial(2*j+3) for j in range(4)),Q(0))
    M+=6*z**8/factorial(11)/(1-z*z/Q(12*13))
    h=Q(32,3)*M/e3
    must(h<Q(5378,10000) and W-h>Q(21289,10000),"far exact limit guard")
    rt=Q(7071,5000)
    must(rt**2<2 and Q(5378,10000)+16*A*A/(9*rt)<Q(206,100),"first-return upper")
    g=W-strip*factor-Q(206,100)
    must(g>Q(16,100) and Q(132,100)-strip*factor>Q(87,100),"wide negative-lobe guard")
    print(json.dumps({
        "arithmetic_scope":"directed constants only; no estimate of true phase-gap masses",
        "volterra_ratio_strict_upper":"13/20",
        "core_pi_over_7_true_mass_coefficient":"59/100",
        "far_exact_limit_strict_lower":"21289/10000",
        "negative_lobe_radius_times_N":"11/10",
        "negative_lobe_selected_strict_lower":"4/25",
        "negative_lobe_inner_7_over_10_mass_coefficient":"87/100"
    },sort_keys=True,indent=2))


if __name__=="__main__":
    main()
