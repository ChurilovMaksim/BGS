"""Finite exact arithmetic for the rank-one real quadrature identity.

The checked identities do not determine the larger signed quadrature of
the original fixed-strength operator.
"""
from fractions import Fraction


def require(cond, label):
    if not cond:
        raise ArithmeticError(label)


checks=0
for x in range(-60,61):
    for y in range(-60,61):
        energy=x*x+y*y
        u=x*x-y*y
        v=2*x*y
        require(Fraction(energy+u,2)==x*x and
                Fraction(energy-u,2)==y*y and Fraction(v,2)==x*y,
                "same-root isotropic plus unconjugated-square part")
        require(x*x*y*y-(x*y)**2==0,"rank-one eigenvalue zero")
        require(x*x*x+x*y*y==energy*x and x*y*x+y*y*y==energy*y,
                "direction with eigenvalue equal to energy")
        checks+=1
require(Fraction(8,3)-2==Fraction(2,3) and -2+Fraction(2,3)==Fraction(-4,3),
        "two signed quadrature plateau constants")
print(f"PASS rank_one_signed_quadrature={checks} plateau_negative=-2 plateau_required_positive=2/3")
