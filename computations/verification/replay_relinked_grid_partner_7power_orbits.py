"""Exact finite arithmetic replay: nonzero grid shifts, no trace or Gibbs inference.

Checks every shift through the fourth 7-power by disjoint full orbits,
including both split axes.  Integer convolution modulo the cyclotomic
polynomial tests exact squared magnitudes. Also checks mixed odd-prime
period lifting and suborbit cancellation, including p=13 where a_p=2.

Standard library only. All tests are active under python -OO.
"""
from itertools import chain, product
from math import gcd, lcm


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def advance(x, y, n):
    return (3*x - 4*y) % n, (-2*x + 3*y) % n


def square_histogram(c):
    # Base B=2^24 exceeds T^2 for every period tested. Ordinary packed
    # integer multiplication computes the exact difference histogram,
    # then fold exponents modulo n. No coefficient can carry.
    n = len(c)
    require(sum(c)**2 < 2**24, "counter width")

    def pack(seq):
        return int.from_bytes(b"".join(k.to_bytes(3, "little") for k in seq),
                              "little")

    z = pack(c) * pack([c[0]] + c[:0:-1])
    mask = (1 << (24*n)) - 1
    return (z & mask) + (z >> (24*n))


def split_orbits(s):
    n = 7**s
    t = 3*n//7
    d = next(k for k in range(3, n, 7) if (k*k-2) % n == 0)
    di, u = pow(d, -1, n), (3+2*d) % n
    ui = pow(u, -1, n)
    seen = bytearray(n*n)
    # First coordinate along the bare orbit: a*u^(-j)+b*u^j.
    # Representatives of unit classes modulo <u> are 1 and 3.
    representatives = chain(product((1, 3), range(n)),
                            product(range(0, n, 7), (1, 3)))
    count = units = active = literal_axis = extremal = 0
    block = 1 << (24*(n//7))
    geometric = sum(block**i for i in range(7))
    for a, b in representatives:
        x0, y0 = (a+b) % n, ((a-b)*di) % n
        x, y = x0, y0
        left, right = a, b
        c = [0]*n
        for _ in range(t):
            require(x == (left+right) % n and y == ((left-right)*di) % n,
                    "split formula")
            require((x % 7 or y % 7) and not seen[n*x+y], "orbit disjointness")
            seen[n*x+y] = 1
            c[x] += 1
            x, y = advance(x, y, n)
            left, right = left*ui % n, right*u % n
        require((x, y) == (x0, y0), "period")
        count += 1
        z = square_histogram(c)
        if s == 1:
            # Off-diagonal phases occur in three opposite pairs.
            # At most one pair has zero phase; each of the others has
            # cosine <= cos(2pi/7). Equality requires both at +/-1.
            h = [(z >> (24*i)) % (1 << 24) for i in range(7)]
            require(h[0] in (3, 5) and sum(h) == 9 and h[1:] == h[:0:-1],
                    "tame bound")
            extremal += h == [5, 2, 0, 0, 0, 0, 2]
            continue
        units += bool(a*b % 7)
        literal_axis += a == 0 or b == 0
        stationary = (a*b % 7) in (1, 2, 4)
        active += stationary
        # A polynomial of degree < n is zero at a primitive n-th root
        # iff its seven coefficient blocks of length n/7 are identical.
        # Subtract n at coefficient zero exactly for an active saddle.
        expected = n if stationary else 0
        require((z & ((1 << 24)-1)) >= expected, "nonnegative diagonal")
        z -= expected
        require(z == (z % block)*geometric, "cyclotomic squared magnitude")
    covered = sum(seen)
    require(covered == n*n-(n//7)**2 == t*count, "complete coverage")
    return count, covered, units, active, literal_axis, extremal


def valuation(x, p):
    require(x != 0, "finite valuation")
    k = 0
    while x % p == 0:
        k += 1
        x //= p
    return k


def pell_order(p):
    # First column of L^r is (b,-c); the second is (-2c,b).
    b, y = 1, 0
    for r in range(1, p+2):
        b, y = 3*b-4*y, -2*b+3*y
        if b % p == 1 and y % p == 0:
            a = valuation(y, p)
            require(b*b-2*y*y == 1 and valuation(b-1, p) == 2*a, "Pell lift")
            return r, a
    raise ArithmeticError("order modulo p")


def finite_support():
    # For each chosen denominator Q, check EVERY primitive vector via
    # disjoint orbits. For high p verify every p-term block directly.
    primes = (3, 5, 7, 13)
    data = {p: pell_order(p) for p in primes}
    require(data == {3: (4, 1), 5: (6, 1), 7: (3, 1), 13: (14, 2)},
            "base orders")
    offsets = orbits = progressions = cancelling = 0
    moduli = (3, 5, 7, 9, 13, 15, 21, 25, 27, 35, 39, 45, 49, 63, 65,
              75, 81, 91, 105, 117, 125, 135, 147, 169, 175, 189, 225,
              243, 245, 273, 315, 343, 441, 525, 675, 729, 1575, 2197)
    for n in moduli:
        exponents = {p: valuation(n, p) for p in primes if n % p == 0}
        d = lcm(*(data[p][0] * p**max(0, s-data[p][1])
                  for p, s in exponents.items()))
        high = [p for p, s in exponents.items() if s-data[p][1] >
                max([0] + [valuation(data[q][0], p) for q in primes if q != p])]
        seen = bytearray(n*n)
        expected = n*n
        for p in exponents:
            expected = expected//(p*p)*(p*p-1)
        for x0, y0 in product(range(n), repeat=2):
            if seen[n*x0+y0] or gcd(x0, y0, n) != 1:
                continue
            x, y = x0, y0
            orbit = []
            for _ in range(d):
                require(not seen[n*x+y], "mixed orbit disjointness")
                seen[n*x+y] = 1
                orbit.append((x, y))
                x, y = advance(x, y, n)
            require((x, y) == (x0, y0) and any(x for x, _ in orbit),
                    "mixed period and mismatch")
            orbits += 1
            for p in high:
                r = d//p
                good = 0
                for j in range(r):
                    x, y = orbit[j]
                    dx, dy = orbit[j+r]
                    dx, dy = (dx-x) % n, (dy-y) % n
                    require((dx or dy) and p*dx % n == p*dy % n == 0, "order p")
                    good += dx != 0
                    for i in range(2, p):
                        require(orbit[j+i*r] == ((x+i*dx) % n, (y+i*dy) % n),
                                "full affine p-suborbit")
                require(good >= r//2 and 3*good >= r, "cancelled blocks")
                progressions += r
                cancelling += good
        require(sum(seen) == expected, "all primitive offsets")
        offsets += expected
    return len(moduli), orbits, offsets, progressions, cancelling


def main():
    stats = tuple(map(sum, zip(*(split_orbits(s) for s in range(1, 5)))))
    require(stats == (6400, 5764800, 4788, 2394, 12, 2), "7-power totals")
    print("7-power: classes, offsets, wild unit pairs, active, wild axes, tame maximum classes:", stats)
    odd = finite_support()
    require(odd == (38, 86968, 8741504, 1264872, 1063042), "mixed totals")
    print("odd support: moduli, orbits, offsets, p-progressions, cancelling:", odd)


if __name__ == "__main__":
    main()
