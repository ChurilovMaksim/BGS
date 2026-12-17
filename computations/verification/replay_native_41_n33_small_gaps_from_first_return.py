#!/usr/bin/env python3
"""Check rational guards for the native first-return small-gap corollary."""

from fractions import Fraction as F


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def atan_bounds(x, terms=8):
    partial = sum((-1)**j * x**(2*j + 1) / (2*j + 1)
                  for j in range(terms))
    next_term = (-1)**terms * x**(2*terms + 1) / (2*terms + 1)
    return min(partial, partial + next_term), max(partial, partial + next_term)


a_lo, a_hi = atan_bounds(F(1, 5))
b_lo, b_hi = atan_bounds(F(1, 239))
# Machin's identity: pi = 16 atan(1/5) - 4 atan(1/239).
pi_lo, pi_hi = 16*a_lo - 4*b_hi, 16*a_hi - 4*b_lo
check(F("3.14") < pi_lo < pi_hi < F("3.142"), "pi enclosure")

beta, density = F(153, 200), F(41, 5)
low = beta**2 / 2 - beta**4 / 24
check(low > F("0.0751") / F("0.27"), "finite good mass > .73")
check(low > F("0.10") / F("0.36"), "conditional good mass > .64")
check(beta*density / (4*pi_lo) < F("0.49945") < F(1, 2),
      "strict unfolded diameter")

gap, pair = F("0.24219"), F("0.48439")
cue_gap, cue_pair = F("0.13712"), F("0.27424")
check(F("0.73") - 4/density > gap, "finite gap count")
check(2*(F("0.73") - 4/density) > pair, "finite pair count")
check(pi_hi**2 / 72 < cue_gap and pi_hi**2 / 36 < cue_pair,
      "strict finite CUE and Sine_2 reference guards")
check(gap-cue_gap == F("0.10507") and pair-cue_pair == F("0.21015"),
      "finite nearest-neighbor and pair excess")
native_bit, ref_bit = (1-gap)/2, (1-cue_gap)/2
check(native_bit == F("0.378905") and ref_bit == F("0.43144"),
      "finite binary thresholds")
check(ref_bit-native_bit > F("0.05253"), "finite binary excess")

tower_gap = F("0.15219")
check(F("0.64") - 4/density > tower_gap, "conditional tower gap count")
tower_bit = (1-tower_gap)/2
check(tower_bit == F("0.423905"), "conditional binary threshold")
check(ref_bit-tower_bit > F("0.00753"), "conditional binary excess")

print("PASS: finite native gap/pair bounds, CUE/Sine_2 witness, conditional tower constants.")
