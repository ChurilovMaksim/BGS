"""Exact finite mismatch-fugacity checks; no native spectral computation."""

from collections import defaultdict
from fractions import Fraction
from itertools import product

F = ((3, 4), (4, -3))
PAIRS = tuple(product(range(2), repeat=2))


def require(flag, label):
    if not flag:
        raise ArithmeticError(label)


def direct(k):
    out = defaultdict(Fraction)
    for x in product(range(2), repeat=k):
        for y in product(range(2), repeat=k):
            m, n = k + sum(x), k + sum(y)
            b = sum(a != b for a, b in zip(x, y))
            # Two independent integer insertions, differentiated once each.
            u, v = 2 * sum(x) - k, k - 3 * sum(y)
            w = u * v
            for j in range(k):
                w *= F[x[j]][x[(j+1) % k]] * F[y[j]][y[(j+1) % k]]
            out[m, n, b] += Fraction(w, 25**k)
    return out


def transfer(k):
    out = defaultdict(Fraction)
    for start in PAIRS:
        # Keep the whole polynomial in (m,n,b), and the two linear mark powers.
        states = {(start,0,0,0,0,0): Fraction(1)}
        for _ in range(k):
            nxt = defaultdict(Fraction)
            for ((x,y), m,n,b,u,v), c in states.items():
                for p,q in PAIRS:
                    key = ((p,q), m+x+1, n+y+1, b+(x!=y),
                           u+(2*x-1), v+(1-3*y))
                    nxt[key] += c*Fraction(F[x][p]*F[y][q],25)
            states = nxt
        for (now,m,n,b,u,v), c in states.items():
            if now == start:
                out[m,n,b] += c*u*v
    return out


def main():
    checks = 0
    for k in range(1,8):
        D, T = direct(k), transfer(k)
        for m,n in product(range(k,2*k+1), repeat=2):
            # The positive-defect sum is [u^B](F(u)-F(0))/(1-u).
            running = Fraction(0)
            for b in range(k+1):
                require(D[m,n,b] == T[m,n,b], f"transfer k={k}, b={b}")
                if b:
                    running += T[m,n,b]
                require(running == sum(D[m,n,j] for j in range(1,b+1)),
                        f"positive-defect extraction k={k}, b={b}")
                checks += 1
    print(f"{checks} exact marked physical-clock fugacity coefficients and partial sums")
    print("Finite rational control only; no native spectrum or signed asymptotic verification.")


if __name__ == "__main__":
    main()
