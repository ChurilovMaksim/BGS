"""Exact arithmetic checks of alias equations in the multicut Bloch argument."""
from itertools import product
from random import Random


def matvec(a, x):
    return tuple(sum(i*j for i, j in zip(row, x)) for row in a)


def matmul(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col))
                       for col in zip(*b)) for row in a)


def powers(m):
    l = ((3, -4), (-2, 3))
    out = [((1, 0), (0, 1))]
    for _ in range(m):
        out.append(matmul(l, out[-1]))
    return out


def alias_factory(times, m):
    pp = powers(m)
    (a, b), (c, d) = pp[m]
    a -= 1
    d -= 1
    det = a*d - b*c
    if det == 0:
        raise ValueError(f"singular periodic matrix for m={m}")

    def alias(freq):
        lifts = [matvec(pp[j], k) for j, k in zip(times, freq)]
        x, y = map(sum, zip(*lifts))
        return (d*x - b*y) % det == 0 and (-c*x + a*y) % det == 0
    return alias


def main():
    count = 0
    for h, n, slack in product((1, 2, 3), (1, 2, 3), (0, 1)):
        if h == 3 and n == 3:
            continue
        g = 2*(16*h).bit_length() + 4
        alias = alias_factory(tuple(j*g for j in range(n)), n*g + slack)
        freq = tuple(product(range(-h, h+1), repeat=2))
        for packet in product(freq, repeat=n):
            if alias(packet) != all(k == (0, 0) for k in packet):
                raise ArithmeticError(f"exhaustive alias mismatch: {h=}, {n=}, {slack=}, {packet=}")
            count += 1
    rng = Random(604)
    for _ in range(6000):
        h = rng.randint(1, 4096)
        g = 2*(16*h).bit_length() + 4
        n = rng.randint(1, 9)
        times = tuple(j*g for j in range(n))
        alias = alias_factory(times, n*g + rng.randrange(8))
        packet = tuple(tuple(rng.randint(-h, h) for _ in range(2))
                       for _ in times)
        if alias(packet) != all(k == (0, 0) for k in packet):
            raise ArithmeticError(f"seeded alias mismatch: {h=}, {n=}, {packet=}")
    # L(0,1)=(-4,3); adjacent impulses admit a nonzero cancellation.
    if not alias_factory((0, 1), 32)(((4, -3), (0, 1))):
        raise ArithmeticError("expected short-gap alias was not detected")
    if count != 39088:
        raise ArithmeticError(f"unexpected exhaustive coverage: {count}")
    print(f"{count} exhaustive and 6000 seeded alias cases; short-gap alias confirmed")


if __name__ == "__main__":
    main()
