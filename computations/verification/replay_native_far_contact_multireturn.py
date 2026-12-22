#!/usr/bin/env python3
"""Directed rational checks for the far-contact renewal lower bound.

No NumPy, spectral computation, or repository inputs are required.
This is the numerical constant check, not a proof of the operator estimates.
"""
from fractions import Fraction as Q
from math import factorial
import json


def even_moment(j):
    return Q(6, 36**j * (2*j+1) * (2*j+2) * (2*j+3))


area = Q(8, 3)
mid = Q(3, 2)
reciprocal_upper = (area / mid) * (
    sum(even_moment(j) for j in range(3)) + even_moment(3) * Q(36, 35)
)
exp_upper_exact = sum(Q(6**j, factorial(j)) for j in range(46))
exp_upper_exact += Q(6**46, factorial(46)) * Q(47, 41)
exp_upper = Q(40343, 100)
curvature = 16/mid + 8/mid**2 + 2/mid**3
exponential_lower = area / exp_upper * (1/mid + Q(1, 320) * curvature)
lower = area - reciprocal_upper + exponential_lower
if not (
    exp_upper_exact < exp_upper
    and reciprocal_upper < Q(1782755709, 10**9)
    and exponential_lower > Q(4712675, 10**9)
    and lower > Q(4443, 5000)
    and mid**2 * even_moment(1) == Q(1, 160)
):
    raise ArithmeticError("directed rational enclosure failed")

print(json.dumps({
    "area": str(area),
    "exponential_integral_lower": str(exponential_lower),
    "exponential_series_upper_below_40343_over_100": exp_upper_exact < exp_upper,
    "reciprocal_integral_upper": str(reciprocal_upper),
    "selected_liminf_lower": str(lower),
    "strictly_exceeds": "4443/5000",
}, sort_keys=True))
