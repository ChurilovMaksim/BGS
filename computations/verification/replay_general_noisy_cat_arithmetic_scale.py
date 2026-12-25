#!/usr/bin/env python3
"""Exact integer replay of the two bare-cat arithmetic noise-scale arguments."""
A = ((3, 2), (4, 3))
I = ((1, 0), (0, 1))

def mul(a, b):
    return tuple((tuple((sum((a[i][k] * b[k][j] for k in range(2))) for j in range(2))) for i in range(2)))

def power(a, n):
    z = I
    while n:
        if n & 1:
            z = mul(z, a)
        a = mul(a, a)
        n //= 2
    return z

def minus(a, b):
    return tuple((tuple((a[i][j] - b[i][j] for j in range(2))) for i in range(2)))

def determinant(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]

def vector(a, v):
    return tuple((sum((a[i][j] * v[j] for j in range(2))) for i in range(2)))

def centered(x, n):
    return (x + n // 2) % n - n // 2

def valuation2(a):
    a = abs(a)
    v = 0
    while a % 2 == 0:
        a //= 2
        v += 1
    return v

def periodic_point_replay():
    k0 = 2 ** valuation2(determinant(minus(A, I)))
    if not all(((A[i][j] - I[i][j]) % 2 == 0 for i in range(2) for j in range(2))):
        raise RuntimeError('Exact replay check failed: all(((A[i][j] - I[i][j]) % 2 == 0 for i in range(2) for j in range(2)))')
    print('odd subsequence: k0 =', k0)
    for m in (3, 5, 7, 11, 13, 17, 19):
        B = minus(power(A, m), I)
        delta = determinant(B)
        if not abs(delta) % k0 == 0:
            raise RuntimeError('Exact replay check failed: abs(delta) % k0 == 0')
        N = abs(delta) // k0
        if not (N > 1 and N % 2 == 1):
            raise RuntimeError('Exact replay check failed: N > 1 and N % 2 == 1')
        sign = 1 if delta > 0 else -1
        ell = (sign * B[1][1], -sign * B[1][0])
        if not vector(B, ell) == (N * k0, 0):
            raise RuntimeError('Exact replay check failed: vector(B, ell) == (N * k0, 0)')
        start = tuple((centered(x, N) for x in ell))
        if not start != (0, 0):
            raise RuntimeError('Exact replay check failed: start != (0, 0)')
        orbit = []
        x = start
        for _ in range(m):
            orbit.append(x)
            x = tuple((centered(y, N) for y in vector(A, x)))
        if not (x == start and len(set(orbit)) == m):
            raise RuntimeError('Exact replay check failed: x == start and len(set(orbit)) == m')
        energy = sum((x * x + y * y for x, y in orbit))
        if not energy <= 100 * N * N:
            raise RuntimeError('Exact replay check failed: energy <= 100 * N * N')
        print(f'm={m:2d}  N={N}  exact period={len(set(orbit))}  energy/N^2={energy / (N * N):.8f}')

def prime_tower_replay():
    p, s = (41, 5)
    C0 = minus(power(A, s), I)
    if not all((x % p == 0 for row in C0 for x in row)):
        raise RuntimeError('Exact replay check failed: all((x % p == 0 for row in C0 for x in row))')
    C = tuple((tuple((x // p for x in row)) for row in C0))
    if not C == ((82, 58), (116, 82)):
        raise RuntimeError('Exact replay check failed: C == ((82, 58), (116, 82))')
    if not determinant(C) % p == 37:
        raise RuntimeError('Exact replay check failed: determinant(C) % p == 37')
    print('prime tower: C=', C, 'det C mod p=', determinant(C) % p)
    checked = 0
    for k in (2, 3, 4):
        M = p ** k
        B = power(A, s * p ** (k - 2))
        if not all(((B[i][j] - I[i][j] - p ** (k - 1) * C[i][j]) % M == 0 for i in range(2) for j in range(2))):
            raise RuntimeError('Exact replay check failed: all(((B[i][j] - I[i][j] - p ** (k - 1) * C[i][j]) % M == 0 for i in range(2) for j in range(2)))')
        for a in range(p):
            for b in range(p):
                if (a, b) == (0, 0):
                    continue
                v = ((a + p * (a + 2 * b)) % M, (b + p * (2 * a + b)) % M)
                Cv = vector(C, v)
                i = 0 if Cv[0] % p else 1
                if not Cv[i] % p:
                    raise RuntimeError('Exact replay check failed: Cv[i] % p')
                vals = [centered(v[i] + p ** (k - 1) * t * Cv[i], M) for t in range(p)]
                if not len(set(vals)) == p:
                    raise RuntimeError('Exact replay check failed: len(set(vals)) == p')
                if not sum((4 * abs(x) >= M for x in vals)) >= (p - 1) // 2:
                    raise RuntimeError('Exact replay check failed: sum((4 * abs(x) >= M for x in vals)) >= (p - 1) // 2')
                checked += 1
    print('checked highest-digit p-cycles:', checked)
if __name__ == '__main__':
    periodic_point_replay()
    prime_tower_replay()
