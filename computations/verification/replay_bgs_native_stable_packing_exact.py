"""Finite stable-section, winding, and retained-index arithmetic."""
from fractions import Fraction as Q
from itertools import product


def require(condition):
    if not condition:
        raise ArithmeticError("stable-section control")


def horizontal(x, x1, y):
    return y*(x1-x) + y*y*(x1*x1-x*x)/40


def stable_replay():
    x = (Q(2, 9), Q(-1, 4), Q(5, 13))
    y = (Q(1, 5), Q(-6, 11), Q(3, 10))
    ref = (Q(-3, 8), Q(5, 12), Q(4, 17))
    for perm in ((1, 0), (1, 2, 0), (2, 0, 1)):
        f = lambda i, v, t: v*v*(i+1) + v*t*t + Q(i*t, 17)
        old = sum(horizontal(x[i], x[j], y[i]) for i, j in enumerate(perm))
        base = sum(horizontal(x[i], x[j], ref[i]) for i, j in enumerate(perm))
        areas = sum((y[i]-ref[i])*(x[j]-x[i]) +
                    (y[i]**2-ref[i]**2)*(x[j]**2-x[i]**2)/40 for i, j in enumerate(perm))
        require(old-base == areas)
        for t in range(-4, 7):
            incoming = sum(f(j, y[j], t)-f(j, ref[j], t) for j in perm)
            outgoing = sum(f(i, y[i], t)-f(i, ref[i], t) for i in range(len(perm)))
            require(incoming == outgoing)
    # A loop lifted from (q0,p0) to (q0+1,p0+1). Vertical reference
    # displacement changes only horizontal actions, not the q deck term.
    q0, q1, qend = Q(1, 10), Q(7, 10), Q(11, 10)
    lift = (Q(3, 10), Q(7, 10))
    ref = (Q(29, 100), Q(71, 100))
    deck = -q0
    area = lambda levels: levels[0]*(q1-q0)+levels[1]*(qend-q1)
    require(area(lift)+deck-(area(ref)+deck) == Q(1, 500))
    require((area(lift)+deck-area(lift))*41 % 1 != 0)
    print("Nonconstant area two/three cycles, scalar telescoping and winding deck: exact")


def counts():
    checked = 0
    for p, b, r in product(range(3, 65), range(1, 33), range(17)):
        if 2*b <= p and 4*r <= p:
            require(4*(p-b-r) >= p)
            checked += 1
    print(f"Retained-row exponent inequalities: {checked}")


if __name__ == "__main__":
    stable_replay()
    counts()
