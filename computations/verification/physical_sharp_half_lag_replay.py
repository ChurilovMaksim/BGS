"""Exact integer replay of the arithmetic in the prescribed sharp half-return proof.

Checks Pell seam identities, the corner lifts, and one deterministic mesh of
reflected interior lifts. It does not verify the mixed transfers, operator
inequalities, or the asymptotic signed estimate.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from random import Random


def matmul(x, y):
    return tuple(
        sum(x[2 * i + k] * y[2 * k + j] for k in range(2))
        for i in range(2) for j in range(2)
    )


def mulvec(x, v):
    return tuple(sum(x[2 * i + k] * v[k] for k in range(2)) for i in range(2))


def scale(c, x):
    return tuple(c * v for v in x)


def subtract(x, y):
    return tuple(a - b for a, b in zip(x, y, strict=True))


def powers(x, last):
    result = [(1, 0, 0, 1)]
    for _ in range(last):
        result.append(matmul(result[-1], x))
    return result


def centered(x, denominator):
    return (x + denominator // 2) % denominator - denominator // 2


def check():
    identity = (1, 0, 0, 1)
    a_inverse = (3, -2, -4, 3)
    l_step = (3, -4, -2, 3)
    l_reverse = (3, 4, 2, 3)
    q_grid_matrix = (0, -2, -1, 0)
    a_minus = powers(a_inverse, 512)
    l_pos = powers(l_step, 512)
    n_period = n_corner = n_interior = n_repeated = n_reflected = 0

    for g in range(1, 129):
        q = 2 * l_pos[g][0]
        grid = 2 * -l_pos[2 * g][2]
        assert grid == q * (2 * -l_pos[g][2])
        assert subtract(l_pos[4 * g], identity) == scale(
            grid, matmul(l_pos[2 * g], q_grid_matrix)
        )
        assert subtract(identity, a_minus[4 * g]) == scale(
            q, subtract(a_minus[g], a_minus[3 * g])
        )
        assert all((a + b) % q == 0 for a, b in zip(
            a_minus[2 * g], identity, strict=True
        ))
        n_period += 1

    for b in range(2, 61):
        a, _, u_neg, _ = l_pos[b]
        d = -2 * u_neg
        denominator = 2 * d
        for sigma in (-1, 1):
            for sigma_prime in (-1, 1):
                v = (sigma * d, a * sigma - sigma_prime)
                end = mulvec(l_pos[b], v)
                sign = -1 if sigma == sigma_prime else 1
                assert end[0] == sigma_prime * d
                assert all(x % denominator == 0 for x in subtract(end, scale(sign, v)))
                for i in range(1, b):
                    assert all(4 * abs(x) < denominator for x in mulvec(l_pos[i], v))
                    n_interior += 1
                lifted = v
                for i in range(1, 5 * b + 1):
                    lifted = tuple(centered(x, denominator) for x in mulvec(l_step, lifted))
                    if i % b:
                        assert all(4 * abs(x) < denominator for x in lifted)
                        n_repeated += 1
                n_corner += 1

    rng = Random(20261208)
    for b in range(2, 39):
        a, _, u_neg, _ = l_pos[b]
        d = -2 * u_neg
        edge_den = 6 ** (3 * b)
        for sign in (-1, 1):
            for _ in range(30):
                # q0 approaches the designated seam from the native interior.
                # qb is sampled independently on the same exact rational grid.
                q0 = sign * (edge_den // 2 - 1)
                qb = rng.randrange(-edge_den // 2, edge_den // 2)
                denominator = d * edge_den
                initial = (d * q0, a * q0 - qb)
                reflected = initial
                for _ in range(1, b):
                    reflected = tuple(centered(x, denominator) for x in mulvec(l_reverse, reflected))
                    assert all(4 * abs(x) < denominator for x in reflected)
                    n_reflected += 1

    print(f"PASS: {n_period} Pell grids/twists, {n_corner} corners, "
          f"{n_interior} native interior vertices, {n_repeated} repeated interior vertices, "
          f"{n_reflected} reflected interior vertices.")


if __name__ == "__main__":
    check()
