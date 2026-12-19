"""Rational delay-line control of the physical-clock logarithmic coefficient."""

from fractions import Fraction
from math import comb


def main():
    # Hadamard mixing followed by delays 1 and 2.
    # tr B(z)^k=(z+z^2)^k/2^k, det(I-B)=(1-z)(1+z/2).
    checked = 0
    for m in range(1,201):
        mass = sum(Fraction(comb(k,m-k),(1 << k)*k)
                   for k in range((m+1)//2,m+1))
        if m*mass != 1+Fraction(-1,2)**m:
            raise ArithmeticError(f"physical-clock trace-log identity fails at {m}")
        checked += 1
    print(f"{checked} exact positive clock coefficients; expected simple-pole ramp plus geometric error")
    print("Finite rational delay-line control only; no native spectrum or asymptotic verification.")


if __name__ == "__main__":
    main()
