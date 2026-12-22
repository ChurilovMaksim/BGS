#!/usr/bin/env python3
"""Replay rational constants for the scalar tiny/far renewal estimate, not the proof."""
import json
from fractions import Fraction as Q
from math import factorial


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def exp_sum(x, order):
    return sum((x**j / factorial(j) for j in range(order + 1)), Q(0))


def cosh_upper(x):
    return 1 + x*x / (2*(1 - x*x/12))


def shape(x):
    return Q(9,10) + cosh_upper(x/4)/10


def main():
    e_lo = Q(271828,100000)
    e_hi = Q(49,18)
    require(exp_sum(Q(1),10) > e_lo, "lower e")
    require(exp_sum(Q(1),4)+Q(1,120)*Q(6,5) < e_hi, "upper e")
    require(e_hi**3 < Q(9,2)**2, "upper exp(3/2)")
    require(cosh_upper(Q(1,4))-1 < Q(63,2000), "upper radial tent cosh factor")
    radial = Q(512)*Q(9,2)*Q(63,2000)
    require(radial < 73, "radial tent L1")
    one = Q(32,9)*shape(Q(3,4))/e_lo
    two = 4*shape(Q(4,5))/exp_sum(Q(9,8),10)
    first = Q(1310322675,10**9)
    second = Q(1301215819,10**9)
    require(one < first and two < second and second < first, "first-return whole tent bound")
    width = Q(1,200)
    baseline = Q(8,3)-first
    gain = Q(8,3)*(1-(Q(7,4)*width)**2/2)-292*width/(1-width)
    require(baseline > Q(13563,10000), "liminf threshold")
    require(gain > Q(119,100) > Q(118,100), "tiny trace-mass coefficient")
    print(json.dumps({
        "arithmetic_scope": "directed constants only; no operator proof or numerical tower extrapolation",
        "frozen_first_return_band_upper": str(first),
        "frozen_first_return_second_interval_upper": str(second),
        "radial_tent_L1_upper": "73",
        "raw_tiny_radius_times_N": str(width),
        "selected_liminf_strict_baseline": "13563/10000",
        "tiny_mass_eventual_coefficient": "59/50"
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
