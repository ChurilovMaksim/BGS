"""Exact arithmetic checks for the native caustic and comparison certificates.

These tests verify only the finite polynomial and rational-clock arithmetic,
not the analytic stationary phase, joining, or spectral-statistics theorems.
"""
from fractions import Fraction as F
import unittest

P = (-512, 448, 672, -560, -224, 168, 14, -8)
A = (40960, -282240, -76160, 493920, 42560, -246960, -7000, 30860, 140)
B = (5184, 4096, -9072, -6720, 4760, 3136, -735, -368, 13)
CENTERS = tuple(map(F, ('-.90488726', '-.62348980', '-.25300731', '.22252093', '.56284416', '.90096887', '.97005041')))
RADIUS = F(1, 10**8)


def horner(coeffs, x):
    value = F(0)
    for coeff in coeffs:
        value = value*x + coeff
    return value


def chebyshev7(x):
    a, b = F(1), x
    for _ in range(1,7):
        a, b = b, 2*x*b-a
    return b


def derivative_l1(coeffs):
    return sum(abs(c)*(len(coeffs)-1-i) for i,c in enumerate(coeffs[:-1]))


class NativeCausticRationalCertificate(unittest.TestCase):
    def test_exact_factorizations(self):
        # Equality at eight different rational points establishes equality
        # of the polynomials of degree at most seven appearing here.
        for j in range(8):
            c = F(j-4,4)
            cubic = 8*c**3-4*c**2-4*c+1
            quartic = 32*c**4-12*c**3-32*c**2+9*c+4
            self.assertEqual(horner(P,c), -2*cubic*quartic)
            self.assertEqual(1+chebyshev7(c), (c+1)*cubic*cubic)

    def test_seven_distinct_roots_and_curvature_margin(self):
        self.assertTrue(all(-1 < c-RADIUS < c+RADIUS < 1 for c in CENTERS))
        self.assertTrue(all(c+RADIUS < d-RADIUS for c,d in zip(CENTERS,CENTERS[1:])))
        for c in CENTERS:
            self.assertLess(horner(P,c-RADIUS)*horner(P,c+RADIUS),0)
            self.assertGreater(abs(horner(A,c))-abs(horner(B,c)),444)
        # Seven disjoint sign changes exhaust a degree-seven polynomial.
        self.assertEqual(len(P)-1,len(CENTERS))
        self.assertEqual(derivative_l1(A)+derivative_l1(B),6374362)
        for c in (F(-1), F(1)):
            self.assertGreaterEqual(abs(horner(A,c))-abs(horner(B,c)),3626)
        # The derivative bound preserves a strict margin throughout the
        # small root neighborhoods used by the stationary-phase proof.
        self.assertGreater(444-F(2,10**6)*6374362,430)

    def test_exact_pell_window_weight(self):
        values=[]
        for j in (11,12,13,14):
            t=F(5*j,41)
            self.assertTrue(F(5,4)<t<F(7,4))
            values.append(16*(1-4*abs(t-F(3,2)))**2)
        self.assertEqual(values,[F(3600,1681),F(19600,1681),F(11664,1681),F(784,1681)])
        self.assertEqual(sum(values),F(35648,1681))
        self.assertGreater(sum(values),F(8,3))


if __name__ == '__main__':
    unittest.main()
