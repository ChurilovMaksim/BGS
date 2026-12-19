"""Exact mixed derivative controls in a rational serial-delay model."""

from fractions import Fraction
from math import comb


def main():
    # Hadamard mixing, delays 1 and 2, empty cross-chirp in the modulus
    # square. The zero-average mark assigns +1 and -1 to the two delays.
    # lambda=(z+z^2)/2, ell=(z-z^2)/2:
    # mixed log derivative = lambda/(1-lambda) + ell^2/(1-lambda)^2.
    for m in range(1,151):
        base = [
            (k, Fraction(comb(k,m-k),(1 << k)*k))
            for k in range((m+1)//2,m+1)
        ]
        aligned = sum(m*m*p for k,p in base)
        centered = sum((3*k-2*m)**2*p for k,p in base)
        aligned_expected = m*(1+Fraction(-1,2)**m)
        centered_expected = Fraction(2,3) + Fraction(1,3)*Fraction(-1,2)**m
        if m>=2:
            centered_expected += Fraction(m-1,4)*Fraction(-1,2)**(m-2)
        if aligned != aligned_expected or centered != centered_expected:
            raise ArithmeticError(f"marked physical clock identity fails at {m}")
    print("300 exact mixed-derivative clock coefficients: aligned double pole; centered simple pole")
    print("Finite rational delay-line control only; no native spectrum or signed residual estimate.")


if __name__ == "__main__":
    main()
