"""Finite integer checks of Weyl phases and cyclic/reversed equality graphs.

No numerical approximation to the kick, WKB error, signed ramp, or spectral
pair law is tested. Sizes and samples below are deterministic.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from math import gcd
from random import Random


def weyl_phase_checks():
    cat = transposed = mixed = multiplier = 0
    for n in (3, 5, 7, 9, 11, 15, 21, 25):
        half = pow(2, -1, n)
        eighth = pow(8, -1, n)

        def chirp(x, y):
            return -eighth * (3 * x * x - 2 * x * y + 3 * y * y)

        for a in range(n):
            for b in range(n):
                u, v = 3 * a + 4 * b, 2 * a + 3 * b
                for x in range(n):
                    assert (b * (x - a + a * half) - b * (x - a * half)) % n == 0
                    transposed += 1
                    for y in range(n):
                        left = chirp(x, y - a) + b * (y - a * half)
                        right = v * (x + u * half) + chirp(x + u, y)
                        assert (left - right) % n == 0
                        cat += 1
                        raw = b * (x + a * half) + (x + a) * y
                        left = x * y + a * y + b * x + a * b * half
                        right = b * a * half + a * y + (y + b) * x
                        assert (raw - left) % n == 0
                        assert (raw - right) % n == 0
                        mixed += 2
        for aa, bb, cc, dd in (
            (1, 0, 0, 1), (-1, 0, 0, 1), (3, 4, 2, 3),
            (1, 1, 1, 2), (2, 1, 0, 1),
        ):
            scale = 1 + aa * dd - bb * cc
            for a in range(n):
                for b in range(n):
                    wa, wb = -aa * a - bb * b, -cc * a - dd * b
                    for x in range(n):
                        for y in range(n):
                            va, vb = -aa * x - bb * y, -cc * x - dd * y
                            omega = a * y - b * x
                            assert (omega + wa * vb - wb * va - scale * omega) % n == 0
                            multiplier += 1
    return cat, transposed, mixed, multiplier


def equality_overlay_checks():
    rng = Random(20261208)
    count = 0
    for m in range(3, 25):
        for orientation_left in (-1, 1):
            for orientation_right in (-1, 1):
                for left in range(m):
                    for right in range(m):
                        if orientation_left == orientation_right and left == right:
                            continue
                        bound = (
                            gcd(m, left - right)
                            if orientation_left == orientation_right else (m + 2) // 2
                        )
                        edges = [
                            (t, m + (root + orientation * t) % m)
                            for root, orientation in (
                                (left, orientation_left), (right, orientation_right)
                            )
                            for t in range(m)
                        ]
                        # Retain parallel edges at fixed points of a reflection.
                        for h in (0, 2, 4):
                            deleted = set(rng.sample(range(2 * m), h))
                            parent = list(range(2 * m))
                            degree = [0] * (2 * m)

                            def find(x):
                                while parent[x] != x:
                                    parent[x] = parent[parent[x]]
                                    x = parent[x]
                                return x

                            for i, (x, y) in enumerate(edges):
                                if i not in deleted:
                                    parent[find(x)] = find(y)
                                    degree[x] += 1
                                    degree[y] += 1
                            c = len({find(x) for x in range(2 * m)})
                            singletons = degree.count(0)
                            assert c <= bound + h
                            assert singletons <= h
                            assert 2 * (m - c) + singletons >= m - 2 - 2 * h
                            count += 1
    return count


def main():
    cat, transposed, mixed, multiplier = weyl_phase_checks()
    graphs = equality_overlay_checks()
    print(f"PASS: {cat} cat, {transposed} transpose, {mixed} mixed-column, "
          f"{multiplier} doubled-multiplier phase checks; {graphs} graph overlays.")


if __name__ == "__main__":
    main()
