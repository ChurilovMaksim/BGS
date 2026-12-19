"""Finite exact aperture and compulsory transition-count checks."""
from fractions import Fraction as Q


def require(condition):
    if not condition:
        raise ArithmeticError("exposed strip replay")


def cos_interval(x):
    term = total = Q(1)
    for j in range(1, 21):
        term *= -x*x/((2*j)*(2*j-1))
        total += term
    next_term = -term*x*x/(42*41)
    return total + next_term, total


def main():
    pl, ph = Q(314159265358979323846, 10**20), Q(314159265358979323847, 10**20)
    require(cos_interval(Q(2214, 1000))[0] > -Q(3, 5))
    require(cos_interval(Q(2215, 1000))[1] < -Q(3, 5))
    require(cos_interval(Q(452, 1000))[1] < Q(9, 10))
    require(cos_interval(Q(336, 10000)*pl)[1] < Q(194, 195))
    require(cos_interval(3*pl/4)[0] > -Q(4, 5))
    require(cos_interval(ph/7)[0] > Q(9, 10))
    require((Q(2214, 1000)-Q(452, 1000))/(2*ph) > Q(28, 100))
    require((Q(2215, 1000)+Q(452, 1000))/(2*pl) < Q(425, 1000))
    ql, qh, plow, phigh = Q(426, 1000), Q(574, 1000), Q(28, 100), Q(425, 1000)
    require(3*ql-4*phigh > qh-1 and 3*qh-4*plow < ql+1)
    require((ql-3*qh)/4+1 > phigh and (qh-3*ql)/4+1 < 1)
    checked = 0
    for m in range(1, 1025):
        for low in range(m//5+1):
            require(5*(m-2*low) >= 3*m)
            checked += 1
    print("Exact rational aperture separation and trigonometric margins")
    print(f"Compulsory high-to-high cyclic edges: {checked} finite checks")


if __name__ == "__main__":
    main()
