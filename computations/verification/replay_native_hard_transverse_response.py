"""Exact finite algebra guards; no assertion about the native asymptotic."""
import itertools
import json

P = 277
Z = 16
I = 217


def need(test, context):
    if not test:
        raise ArithmeticError(context)


def inverse(x):
    need(x % P != 0, "zero field divisor")
    return pow(x, P - 2, P)


def diag(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def mul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) % P
             for col in zip(*b)] for row in a]


def add(a, b, scale=1):
    return [[(x + scale * y) % P for x, y in zip(ar, br)]
            for ar, br in zip(a, b)]


def reflector(v):
    scale = -2 * inverse(sum(x * x for x in v))
    return add(diag(len(v)), [[x * y for y in v] for x in v], scale)


def hard_guard(seed, rank, h):
    n = 4
    W = mul(reflector([1, 2, 1, seed]), reflector([1, seed, 3, 1]))
    need(mul(W, transpose(W)) == diag(n), "orthogonality")
    Ws = [diag(n)]
    for _ in range(1, h):
        Ws.append(mul(Ws[-1], W))
    slices = [[row[:rank] for row in transpose(Wj)] for Wj in Ws]
    complement_product = diag(n)
    for cj in slices:
        complement_product = mul(add(diag(n), mul(cj, transpose(cj)), -1),
                                 complement_product)
    C = [[row[:rank] for row in Wj[:rank]] for Wj in Ws]
    G = [diag(rank)]
    for k in range(1, h):
        nxt = [[0] * rank for _ in range(rank)]
        for t in range(1, k + 1):
            nxt = add(nxt, mul(C[t], G[k - t]), -1)
        G.append(nxt)
    recovered = [[0] * n for _ in range(n)]
    for j in range(h):
        for k in range(j + 1):
            recovered = add(recovered,
                            mul(mul(slices[j], G[j - k]), transpose(slices[k])))
    need(recovered == add(diag(n), complement_product, -1), (seed, rank, h))


def root_power(k):
    return pow(Z, k % 23, P)


def fejer_guard(J, q):
    u = [0, 1, 5, -4, 0, 9]
    a = [(i * i + 2 * q + I * (i * J + 1)) % P for i in range(len(u))]
    b = [(i * i + 2 * q - I * (i * J + 1)) % P for i in range(len(u))]
    left = 0
    right = 0
    for t in range(1 - J, J):
        A = sum(v * root_power((q + t) * x) for v, x in zip(a, u)) % P
        B = sum(v * root_power(-(q + t) * x) for v, x in zip(b, u)) % P
        left += (J - abs(t)) * A * B * inverse(J)**2
    for x, ai in zip(u, a):
        for y, bj in zip(u, b):
            d = x - y
            w, wi = root_power(d), root_power(-d)
            K = 1 if w == 1 else (
                (1 - pow(w, J, P)) * (1 - pow(wi, J, P)) *
                inverse(J * J * (1 - w) * (1 - wi))) % P
            right += ai * bj * root_power(q * d) * K
    need(left % P == right % P, (J, q))


def curvature_guard(s, q):
    vals = {j: sum((j * j + j * a + a**3) * root_power(j * a)
                   for a in range(1, 9)) % P
            for j in range(q - s - 1, q + s + 2)}
    left = 2 * vals[q] - vals[q + s] - vals[q - s]
    right = sum((s - abs(j)) * (2 * vals[q + j] -
                               vals[q + j - 1] - vals[q + j + 1])
                for j in range(1 - s, s))
    need(left % P == right % P, (s, q))


def main():
    need(Z != 1 and pow(Z, 23, P) == 1 and I * I % P == P - 1,
         "fixture field constants")
    counts = dict(hard_toeplitz=0, complex_fejer=0, triangular_curvature=0)
    for seed, rank, h in itertools.product(range(1, 19), (1, 2, 3), range(1, 9)):
        hard_guard(seed, rank, h)
        counts["hard_toeplitz"] += 1
    for J, q in itertools.product(range(2, 19), range(1, 20)):
        fejer_guard(J, q)
        curvature_guard(J, q)
        counts["complex_fejer"] += 1
        counts["triangular_curvature"] += 1
    print(json.dumps({"field": P, "guard_counts": counts,
                      "scope": "exact finite identities only"},
                     sort_keys=True))


if __name__ == "__main__":
    main()
