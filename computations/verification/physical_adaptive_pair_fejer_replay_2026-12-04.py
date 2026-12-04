"""Exact finite checks of the translated Fejer bound with nonuniform projectors.

Synthetic unitary inputs only: rational orthogonal bases, fourth-root
eigenphases and exact Fraction arithmetic. No physical or asymptotic claims.
"""
from fractions import Fraction as Q
from itertools import product

UNIT = ((1, 0), (0, 1), (-1, 0), (0, -1))


def householder(v):
    den = sum(t*t for t in v)
    return [[Q(int(i == j))-Q(2*v[i]*v[j], den)
             for j in range(len(v))] for i in range(len(v))]


def matmul(a, b):
    return [[sum(t*u for t, u in zip(x, y)) for y in zip(*b)] for x in a]


def energy(a, phases, i, j, m):
    re = im = Q(0)
    for k, phase in enumerate(phases):
        w = a[i][k]*a[j][k]
        x, y = UNIT[(m*phase) % 4]
        re += w*x
        im += w*y
    return re*re+im*im


def demand(condition, where):
    if not condition:
        raise RuntimeError(f"Exact translated Fejer replay failed: {where}")


count = offdiag = block_count = 0
for d in (3, 5, 7):
    for seed, h in product(range(1, 5), (1, 2, 3, 5, 8, 12)):
        v = tuple(1+(2*j+seed) % 11 for j in range(d))
        w = tuple(1+(j*j+3*seed) % 13 for j in range(d))
        a = matmul(householder(v), householder(w))
        phases = tuple((j*j+seed*j+j//2) % 4 for j in range(d))
        fs = [(k, Q(h-abs(k), h)) for k in range(1-h, h)]
        for t in range(4):
            re = sum(f*UNIT[(t*k) % 4][0] for k, f in fs)
            im = sum(f*UNIT[(t*k) % 4][1] for k, f in fs)
            demand(re >= 0 and im == 0, (d, seed, h, t))
        bounds = [sum(f*energy(a, phases, i, i, k) for k, f in fs)
                  for i in range(d)]
        for i, j, center in product(range(d), range(d), (-17,-4,0,1,7,28)):
            translated = sum(f*energy(a, phases, i, j, center+k) for k, f in fs)
            block = sum(energy(a, phases, i, j, center+k)
                        for k in range(-(h//2), h//2+1))
            p = bounds[i]*bounds[j]
            demand(translated >= 0 and translated**2 <= p,
                   (d, seed, h, i, j, center, "weighted"))
            demand(block**2 <= 4*p, (d, seed, h, i, j, center, "unweighted"))
            count += 1
            offdiag += (i != j)
            block_count += 1
print(f"translated weighted {count}; off-diagonal {offdiag}; central block {block_count}")
