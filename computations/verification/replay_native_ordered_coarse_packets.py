"""Exact finite controls for BGS-TRACE-747; run with Python 3, no inputs.

Use integers (Fourier coefficients in units of 1/4000, kernel phases in
1/(2N)) and rational error budgets. At most 80 dates, 192323 shift words
and 370737 kernel entries. No packet propagation, asymptotic or BGS test.
"""
import json
from collections import Counter
from fractions import Fraction
from itertools import product


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def budgets():
    tau = Fraction(1, 10**80)
    for r in range(1, 81):
        err = tau * (3 * 10**7 * 7**r + 10**10 * r**2)
        check(err < Fraction(1, 1000), "ordered error")
    # lambda = 3 + sqrt(8) > 29/5, for the first-ten-terms argument.
    check(Fraction(14, 5)**2 < 8, "expansion rate")
    inv = Fraction(5, 29)
    tail = 60 * inv**10 / (1 - inv)
    check(tail < Fraction(2, 10**6), "geometric tail")
    check(140000 * sum(7**i for i in range(10)) < 10**14, "early terms")
    check(tail + 10**14 * tau < Fraction(1, 1000), "fixed-lag error")
    return str(err)


def harmonics():
    # TRACE-106 (5): R = 4 times the Fourier coefficients of r(x).
    def R(k):
        return {0: 4, 1: 2, 6: -1, 7: -2, 8: -1}.get(abs(k), 0)

    g = {}
    for k in range(-9, 10):
        g[k, 0] = (2000 * (abs(k) == 7) + 100 * R(k) - 400 * (k == 0),
                   5 * (R(k + 1) - R(k - 1)))
        # Half-period translation and exp(i alpha) = (-3 + 4i)/5.
        shifted = (-1 if k % 2 else 1) * R(k)
        for p in (-1, 1):
            g[k, p] = (-3 * shifted, -4 * p * shifted)
    g = {d: z for d, z in g.items() if z != (0, 0)}
    check(len(g) == 32 and (0, 0) not in g, "nonzero support")
    check(g[1, 0] == (200, -20) and g[0, 1] == (-12, -16), "pure modes")
    check(sum(abs(x) + abs(y) for x, y in g.values()) < 8000, "symbol norm")
    for (k, p), (x, y) in g.items():
        check(abs(k) + abs(p) <= 10 and abs(p) <= 1, "symbol degree")
        check(g[-k, -p] == (x, -y), "reality")

    # Integer frequency evolution is L transpose. Do not reduce modulo N.
    images = Counter()
    pure = []
    current = {d: d for d in g}
    for _ in range(80):
        current = {d: (3*x - 2*y, -4*x + 3*y) for d, (x, y) in current.items()}
        images.update(current.values())
        pure.extend((current[1, 0], current[0, 1]))
    check(sum(images.values()) == 2560 and len(pure) == 160, "date coverage")
    check(all(images[d] == 1 for d in pure), "pure frequency date collision")
    return len(pure)


def shift_words():
    # At steps 0,...,r-1 use h=(-v_2,v_1)/q. The terminal displacement
    # affects the final constant only, not the pre-kick translations.
    words = 0
    for q, r in ((3, 5), (5, 3), (7, 3)):
        for labels in product(range(q), repeat=2*r):
            x = y = 0
            active = False
            for i in range(0, 2*r, 2):
                u, v = labels[i], labels[i+1]
                b = (3*(x-v) - 4*(y+u)) % q
                d = (-2*(x-v) + 3*(y+u)) % q
                check(((3*b + 4*d - x) % q, (2*b + 3*d - y) % q)
                      == (-v % q, u), "inverse cumulative shift")
                active |= (b, d) != (0, 0)
                x, y = b, d
            check(active == any(labels), "terminal-only criterion")
            words += 1
    check(words == 192323, "shift coverage")
    return words


def kernel_signs():
    count = 0
    for n in (3, 5, 7, 9, 11, 15, 21, 35, 49):
        inv8 = pow(8, -1, n)

        def phase(x, y):
            return -2 * inv8 * (3*x*x - 2*x*y + 3*y*y)

        for k, l in product(range(-4, 5), repeat=2):
            a, b = 3*k + 2*l, 4*k + 3*l
            for x, y in product(range(n), repeat=2):
                left = phase(x, y-l) + k*(2*y-l)
                right = a*(2*x+b) + phase(x+b, y)
                check((left-right) % (2*n) == 0, "M W_d = W_(S^t d) M")
                # W_(k,l) D_(x,y) versus the reverse product at site 0.
                wd = k*l + x*(2*l+y) + n*x*y
                dw = x*y + n*x*y + k*(2*y+l)
                check((wd-dw - 2*(l*x-k*y)) % (2*n) == 0, "packet shift sign")
                count += 1
    check(count == 370737, "kernel coverage")
    return count


if __name__ == "__main__":
    print(json.dumps({"endpoint_error": budgets(), "isolated_modes": harmonics(),
                      "shift_words": shift_words(), "kernel_pairs": kernel_signs()},
                     sort_keys=True))
