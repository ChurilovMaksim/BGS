#!/usr/bin/env python3
"""Exact finite checks of the ternary projected-circle W1 formula. No dependencies."""
from collections import Counter
from fractions import Fraction


def valuation_three(n):
    if n <= 0:
        raise ValueError("the exceptional origin is counted separately")
    exponent = 0
    while n % 3 == 0:
        n //= 3
        exponent += 1
    return exponent


def mean_after_uniform_smoothing(center):
    # Mean |center + Y| over Y uniform on [-3/8,3/8].
    if abs(center) >= Fraction(3, 8):
        return abs(center)
    return Fraction(3, 16) + Fraction(4, 3) * center ** 2


def check(depth):
    width = 3 ** depth
    digit_counts = Counter({0: 1})
    for _ in range(depth):
        updated = Counter()
        for value, multiplicity in digit_counts.items():
            for step in (-1, 0, 1):
                updated[value + step] += multiplicity
        digit_counts = updated
    expected = (sum(Fraction(abs(v) * multiplicity, 4)
                    for v, multiplicity in digit_counts.items())
                + Fraction(3, 16) * digit_counts[0]
                + Fraction(1, 48) * (digit_counts[-1] + digit_counts[1])) / width
    physical_cdf = []
    occupied = 0
    for x in range(width):
        if x and valuation_three(x) % 2 == 0:
            occupied += 1
        physical_cdf.append(Fraction(occupied) - Fraction(3 * x, 4))
    center = sum(physical_cdf) / width
    literal = sum(mean_after_uniform_smoothing(x - center)
                  for x in physical_cdf) / width
    if literal != expected:
        raise ValueError((depth, literal, expected))
    return literal


def main():
    known = (Fraction(35, 144), Fraction(127, 432), Fraction(145, 432),
             Fraction(1451, 3888), Fraction(1583, 3888), Fraction(1705, 3888))
    answers = [check(k) for k in range(1, 10)]
    if tuple(answers[:len(known)]) != known:
        raise ValueError(answers)
    print("PASS: direct projective valuation count versus centered digit convolution, K=1..9")
    print("T_1 =", answers[0], "; T_9 =", answers[-1])


if __name__ == "__main__":
    main()
