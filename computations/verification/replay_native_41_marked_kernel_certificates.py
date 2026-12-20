#!/usr/bin/env python3
"""Replay exact scalar guards for TRACE-978, not the underlying native traces."""
import json
from fractions import Fraction as Q


def demand(condition, message):
    if not condition:
        raise ArithmeticError(message)


def atan_bounds(x, terms):
    lo = sum(((-1) ** k * x ** (2 * k + 1) / (2 * k + 1)
              for k in range(terms)), Q(0))
    hi = lo + (-1) ** terms * x ** (2 * terms + 1) / (2 * terms + 1)
    return min(lo, hi), max(lo, hi)


def tent(x):
    return 16 * max(Q(0), 1 - 4 * abs(x - Q(3, 2))) ** 2


def main():
    n = 41 ** 33
    pi_lo, pi_hi = Q(314159, 100000), Q(314160, 100000)
    l5, u5 = atan_bounds(Q(1, 5), 12)
    l239, u239 = atan_bounds(Q(1, 239), 3)
    # Machin's identity follows from the real arctangent addition law.
    demand(pi_lo < 16 * l5 - 4 * u239 < 16 * u5 - 4 * l239 < pi_hi,
           "pi interval is not certified")
    r, cell, deficit = Q(4, 25), Q(41, 5), Q(717, 20000)
    occupancy = cell * (1 - Q(9, 200))
    demand(occupancy == Q(7831, 1000), "unexpected interpolated occupancy")

    def pack_floor(m):
        angles = [(2 * i - m + 1) * pi_lo * r / cell for i in range(m)]
        demand(all(abs(x) < 1 for x in angles), "cosine Taylor guard out of range")
        return sum((x*x/2 - x**4/24 + x**6/720 - x**8/40320 for x in angles), Q(0))

    packing_guard = ((8-occupancy)*pack_floor(7) + (occupancy-7)*pack_floor(8)) / cell
    demand(packing_guard > deficit, "strict packing guard failed")
    weight_mean = Q(8, 3) - Q(32, 3 * n*n) + Q(8, n**3)
    demand(weight_mean > Q(53, 20), "clock-weight mean bound failed")
    sine_lower = pi_lo / 50 - (pi_hi / 50) ** 3 / 6
    cosine_lower = 1 - (2 * pi_hi / 25) ** 2 / 2
    demand(sine_lower > Q(3, 50) and cosine_lower > Q(24, 25),
           "positive kernel bound failed")
    native_microscopic_floor = Q(53, 20) * Q(9, 100) * Q(3, 50) * Q(24, 25)
    cue_microscopic_cap = (16*pi_hi*pi_hi/9) * (
        r**3/3 - (3*pi_lo)**2*r**5/10 + (3*pi_lo)**4*r**7/168)
    demand(cue_microscopic_cap < Q(99, 10000), "CUE comparison cap failed")
    demand(native_microscopic_floor - Q(99, 10000) == Q(4797, 1250000),
           "microscopic excess mismatch")

    tau_clock = Q(5, 41)
    demand(Q(5, 4)-tau_clock > 1, "shifted support must be post-Heisenberg")
    betas = [Q(58531379, 156000000), Q(4755863, 13000000),
             Q(4416841, 12000000), Q(5933297, 15600000)]
    weights = [(tent(k*tau_clock)/2
                + tent((k-1)*tau_clock)/4 + tent((k+1)*tau_clock)/4)
               for k in range(11, 15)]
    demand(weights == [Q(x, 1681) for x in (6700, 13616, 10928, 3308)],
           "unexpected shifted weights")
    fold_floor = sum((w*b*b for w, b in zip(weights, betas)), Q(0)) - Q(8, 3)
    demand(fold_floor > Q(1438698, 10000000), "folded excess floor failed")
    print(json.dumps({
        "dimension": str(n),
        "status": "PASS",
        "packing_deficit_floor": str(packing_guard),
        "native_microscopic_subtotal_floor": str(native_microscopic_floor),
        "cue_microscopic_expectation_cap": str(cue_microscopic_cap),
        "folded_subtotal_floor": str(fold_floor),
        "cue_folded_expectation": "0",
        "nonclaim": "No native trace has been recomputed; no unbounded subsequence or unmarked limit is tested.",
    }, sort_keys=True))


if __name__ == "__main__":
    main()
