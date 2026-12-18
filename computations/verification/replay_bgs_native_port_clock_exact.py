#!/usr/bin/env python3
"""Exact finite controls for the local contour transfer and clock weights.

Only integer and rational arithmetic are used. The transfer graph has 36,864
vertices and is iterated only 400 times.
No native quantum operator, spectrum, or large-clock sample is constructed.
"""
from fractions import Fraction
from itertools import product
from math import comb


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def contour_certificate():
    labels = (0, 3, 5)
    look = {
        (a, b, c): tuple(i for i in range(-4, 5)
                         if (i + 2 - labels[a] - labels[b] - labels[c]) % 7 == 0)
        for a, b, c in product(range(3), repeat=3)
    }
    states = []
    state_id = {}
    for letters in product(range(3), repeat=8):
        for digits in product(*(look[letters[i:i+3]] for i in range(6))):
            state = (letters, digits)
            state_id[state] = len(states)
            states.append(state)

    weights = (41465, 66565)
    q, g, B = 171572875, 176776695, 10**9
    t_den = 7 * B**4
    eps_den = 10**20
    eps_num = 10**12 + 3 * 171573**3
    denominator = 14 * t_den * eps_den
    center = t_den * eps_den
    err = 14 * t_den * eps_num
    fuzz = denominator // 10**8
    boundary_fuzz = denominator // 10**10
    kernels = tuple(q**abs(i-3) * B**(3-abs(i-3)) for i in range(7))
    classes = {}
    edges = []
    boosts = total = 0
    for letters, digits in states:
        outgoing = []
        for new_letter in range(3):
            for new_digit in look[letters[-2], letters[-1], new_letter]:
                window = digits + (new_digit,)
                klass = classes.get(window)
                if klass is None:
                    val = 14 * eps_den * abs(g * sum(y*a for y, a in zip(window, kernels)))
                    klass = 0 if val - err > center + fuzz else (
                        2 if val + err >= center - fuzz - boundary_fuzz else 1)
                    classes[window] = klass
                if klass:
                    dest = state_id[letters[1:] + (new_letter,), window[1:]]
                    outgoing.append((dest, weights[klass-1]))
                    total += 1
                    boosts += klass == 2
        edges.append(outgoing)
    require((len(states), total, boosts) == (36864, 88868, 468), "transfer counts")
    v = [10**9] * len(states)
    max_numerator = 0
    for _ in range(400):
        numerator = [sum(w*v[j] for j, w in row) for row in edges]
        max_numerator = max(max_numerator, max(numerator))
        v = [(x + 99999) // 100000 for x in numerator]
    require(max_numerator == 1037064691896655, "trajectory maximum")
    require(max(v) == 969025289, "rounded contraction")
    print("three-slab transfer:", len(states), "states;", total, "edges;", boosts,
          "boosts; max x400", max(v), "/ 1000000000")


def clock_weights():
    moments = []
    for n in range(5):
        val = sum(Fraction(comb(n,j)) * Fraction(3,2)**(n-j) *
                  Fraction(1,4)**j * Fraction(16,(j+1)*(j+2)*(j+3))
                  for j in range(0,n+1,2))
        moments.append(val)
    expected = [Fraction(8,3), Fraction(4), Fraction(361,60),
                Fraction(363,40), Fraction(46117,3360)]
    require(moments == expected, "square-tent moments")
    print("clock square-tent moments:", ", ".join(map(str, moments)))


if __name__ == "__main__":
    contour_certificate()
    clock_weights()
    print("Exact finite controls only; no native computation or asymptotic verification.")
