#!/usr/bin/env python3
"""Exact terminal scalar guards for the prime-dimensional unit-void bounds."""
from fractions import Fraction as Q
from itertools import permutations

P = 10**16
EPS = Q(1, P)
SQRT2_LO = Q(7071, 5000)
SQRT12_LO = Q(34641, 10000)
PI_HI = Q(22, 7)
SQRT_ORD_RATIO_HI = (1 + EPS) / SQRT2_LO
INV_FOURTH = Q(1, 10**4)
INV_ROOT = Q(1, 10**8)


def check(predicate: bool, label: str) -> None:
    if not predicate:
        raise ArithmeticError(label)


def main() -> None:
    check(SQRT2_LO**2 < 2 and SQRT12_LO**2 < 12, "root lower bounds")
    ku = (1 + Q(1, 10**5)) ** 2
    for sq_sinc, bound in [(8, Q(82, 100)), (4, Q(41, 100))]:
        check(ku * sq_sinc / Q(98, 10) < bound, "kernel upper bounds")
    check(1 / (1 - Q(10, 6 * 10**6)) < 1 + Q(1, 10**5), "finite CUE correction")
    det = Q(0)
    for order in permutations(range(3)):
        inversions = sum(order[i] > order[j] for i in range(3) for j in range(i + 1, 3))
        term = Q((-1) ** inversions)
        for row, col in enumerate(order):
            term /= row + col + 1
        det += term
    check(6 * det == Q(1, 360), "squared Vandermonde integral")
    pair_lo = Q(18, 100) * Q(5, 32) + Q(59, 100) / 8
    triple_hi = Q(1000, 129600)
    check(pair_lo - triple_hi > Q(94, 1000), "reference void lower")
    check(Q(1, 8) + Q(25, 288) < Q(212, 1000), "reference void upper")

    def return_terms(mass_envelope: Q) -> tuple[Q, Q, Q]:
        return (
            mass_envelope * INV_FOURTH * SQRT_ORD_RATIO_HI,
            2 * mass_envelope**2 * SQRT_ORD_RATIO_HI**3 / SQRT12_LO,
            mass_envelope**2 * (1 + EPS) * INV_ROOT / 2,
        )

    for x, hi in zip(return_terms(Q(6, 5)), [Q(121, 10**6), Q(294, 1000), Q(15, 10**9)]):
        check(x < hi, "literal short return")
    ell = Q(295, 1000)
    check(sum(return_terms(Q(6, 5))) < ell, "literal total short return")
    trace_lo = 1 - ell**2 / 2
    check(trace_lo * Q(7, 22) > Q(304, 1000), "literal short return void")
    check(
        Q(5773838, 10**8) * trace_lo**2 - Q(206353, 10**7) - 5 * EPS > Q(32, 1000),
        "literal split pair excess",
    )
    check(EPS + 2 * Q(2147, 10**5) < Q(43, 1000), "literal maximal-order void")

    for x, hi in zip(return_terms(Q(1, 4)), [Q(25, 10**6), Q(1276, 10**5), Q(1, 10**9)]):
        check(x < hi, "generic short return")
    generic_ell = Q(13, 1000)
    check(sum(return_terms(Q(1, 4))) < generic_ell, "generic total short return")
    sinc_lo = 1 / (PI_HI / 2) - (PI_HI / 2) * Q(1, 10**5)
    check((1 - generic_ell**2 / 2) * sinc_lo / 2 > Q(318, 1000), "generic short-order void")
    maximal = (
        INV_FOURTH / (16 * (1 - EPS)),
        (1 + EPS) / (32 * SQRT12_LO),
        INV_ROOT / 64,
    )
    for x, hi in zip(maximal, [Q(626, 10**8), Q(9024, 10**6), Q(2, 10**10)]):
        check(x < hi, "generic maximal-order matching")
    check(sum(maximal) < Q(91, 10000), "generic maximal-order displacement")
    check(EPS + 2 * Q(91, 10000) < Q(19, 1000), "generic maximal-order void")
    print("Exact kernel, return, transport and terminal unit-void bounds passed")


if __name__ == "__main__":
    main()
