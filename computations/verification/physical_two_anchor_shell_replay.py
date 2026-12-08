#!/usr/bin/env python3
"""Finite combinatorics in the two-anchor shell theorem (standard library only)."""

if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from itertools import product


def clock_placements():
    placements = slivers = 0
    for m in range(6, 64):
        full = (1 << m) - 1
        for a in range(1, m):
            A = (1 << a) - 1
            for b in range(1, m - a + 1):
                u_by_r = [[] for _ in range(min(a, b) + 1)]
                B = (1 << b) - 1
                for u in range(m):
                    u_by_r[(A & B).bit_count()].append(u)
                    B = ((B << 1) & full) | (B >> (m - 1))
                    placements += 1
                assert u_by_r[0] == list(range(a, m - b + 1))
                for r in range(1, min(a, b)):
                    assert u_by_r[r] == [a - r, m - b + r]
                    slivers += 1
    assert (placements, slivers) == (1989371, 307516)
    return placements, slivers


def shell_partition():
    checked = 0
    for m in (5, 6, 7):
        a = m // 3
        for x_tuple in product("01", repeat=m):
            x = "".join(x_tuple)
            for y_tuple in product("01", repeat=m):
                y = "".join(y_tuple)
                rotations = [y[j:] + y[:j] for j in range(m)]
                near = any(sum(s != t for s, t in zip(x, z)) <= 1 for z in rotations)
                anchor_a = any(z.startswith(x[:a]) for z in rotations)
                # Independent longest-prefix measure (not a difference of unions).
                max_prefix = max(next((i for i in range(m - a) if x[a+i] != z[i]),
                                      m - a) for z in rotations)
                previous = False
                for T in range(m - a):
                    b = m - a - T
                    current = not near and (anchor_a or
                                             any(z.startswith(x[a:a+b]) for z in rotations))
                    if T:
                        assert not previous or current
                        assert (current and not previous) == (
                            not near and not anchor_a and max_prefix == b
                        )
                        checked += 1
                    previous = current
    return checked


def wires(p):
    # F_p[i], i^2=-1, p=3 mod 4; every operation uses integer residues.
    assert p % 4 == 3 and all(p % j for j in range(2, int(p**0.5) + 1))
    zero, one, neg, imag = (0, 0), (1, 0), (p - 1, 0), (0, 1)
    def add(x, y):
        return ((x[0] + y[0]) % p, (x[1] + y[1]) % p)
    def mul(x, y):
        return ((x[0]*y[0] - x[1]*y[1]) % p, (x[0]*y[1] + x[1]*y[0]) % p)
    def bar(x):
        return (x[0], -x[1] % p)
    def matrix(A, B):
        return tuple(add(mul(A[2*i], B[j]), mul(A[2*i+1], B[2+j]))
                     for i in (0, 1) for j in (0, 1))
    def tr(A):
        return add(A[0], A[3])
    def adj(A):
        return (bar(A[0]), bar(A[2]), bar(A[1]), bar(A[3]))
    I = (one, zero, zero, one)
    def chain(*factors):
        out = I
        for factor in factors:
            out = matrix(out, factor)
        return out
    def powers(A, top):
        out = [I]
        for _ in range(top):
            out.append(matrix(out[-1], A))
        return out
    # These four unitaries implement exactly the scalar depolarizing twirl.
    paulis = (I, (zero, one, one, zero), (one, zero, zero, neg), (zero, neg, one, zero))
    for j in range(4):
        E = tuple(one if j == i else zero for i in range(4))
        L = [zero]*4
        for A in paulis:
            L = [add(u,v) for u,v in zip(L,chain(A,E,adj(A)))]
        assert tuple(L) == tuple(mul((2,0), mul(tr(E),a)) for a in I)
    def rat5(n):
        return (n * pow(5, -1, p) % p, 0)
    D = (one, zero, zero, imag)
    R = (rat5(3), rat5(4), rat5(-4), rat5(3))
    matrices = (D, R, chain(D,R), chain(R,D), chain(D,R,D))
    assert all(matrix(A, adj(A)) == I for A in matrices)
    assert matrix(D,R) != matrix(R,D)
    checks = nonreal = 0
    for U in matrices:
        U_pow = powers(U, 13)
        for h in matrices:
            H_pow = powers(h, 5)
            for T in range(9):  # Includes no free source tail.
                for r in range(1, 6):
                    H, UT, UTR = H_pow[r], U_pow[T], U_pow[T+r]
                    forward = wrapped = zero
                    for A, B in product(paulis, repeat=2):
                        forward = add(forward, mul(tr(chain(A,H,H,B,UT)),
                                                   bar(tr(chain(A,H,B,UTR)))))
                        wrapped = add(wrapped, mul(tr(chain(A,B,H,UT,H)),
                                                   bar(tr(chain(A,UTR,B,H)))))
                    f = mul(bar(tr(U_pow[r])), tr(H))
                    w = mul(bar(tr(UTR)), tr(matrix(UT,H)))
                    # 16 twirl pairs on the left, two normalized traces on right.
                    assert forward == mul((4,0), f)
                    assert wrapped == mul((4,0), w)
                    nonreal += int(f[1] != 0) + int(w[1] != 0)
                    checks += 2
    return checks, nonreal


if __name__ == "__main__":
    placements, slivers = clock_placements()
    shells = shell_partition()
    tests = [wires(p) for p in (1019, 1031, 1063)]
    checks, nonreal = map(sum, zip(*tests))
    assert (checks, nonreal) == (6750, 1764)
    print(f"PASS: {placements} placements, {slivers} sliver lengths, "
          f"{shells} shell memberships, {checks} exact wire identities "
          f"({nonreal} nonreal).")
