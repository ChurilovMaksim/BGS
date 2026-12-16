"""Finite integer audit of the bare torus subgroup input; not the physical limit."""
from collections import Counter
from itertools import product
from math import lcm

L = ((3, -4), (-2, 3))

def mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))

def check(ok, *args):
    if not ok:
        raise ArithmeticError(args)

def fixed_group(h):
    a = ((1, 0), (0, 1))
    for _ in range(h):
        a = mul(a, L)
    x, y, z, t = a[0][0] - 1, a[0][1], a[1][0], a[1][1] - 1
    d = abs(x*t-y*z)
    v, w = (t, -z), (-y, x)
    result = {(0, 0)}
    stack = list(result)
    while stack:
        p = stack.pop()
        for g in (v, w):
            q = ((p[0]+g[0]) % d, (p[1]+g[1]) % d)
            if q not in result:
                result.add(q)
                stack.append(q)
    check(len(result) == d, h, "order")
    for p, q in result:
        check((x*p+y*q) % d == 0 and (z*p+t*q) % d == 0, h, "kernel")
    return d, result

def norm(p, den):
    return max(min(x, den - x) for x in p)

groups = {h: fixed_group(h) for h in range(1, 5)}
pairs = vectors = nonzero_packings = nontrivial_intersections = 0
for h, k in product(groups, repeat=2):
    d1, A = groups[h]
    d2, B = groups[k]
    d = lcm(d1, d2)
    a = {(x*(d//d1), y*(d//d1)) for x, y in A}
    b = {(x*(d//d2), y*(d//d2)) for x, y in B}
    C = Counter(((x-u) % d, (y-v) % d)
                for x, y in a for u, v in b)
    intersection = len(a & b)
    nontrivial_intersections += intersection > 1
    check(C[0, 0] == intersection, h, k, "zero character")
    check(all(v == intersection for v in C.values()), h, k, "flat difference")
    for base in (20, 32, 64, 128, 200):
        ball = {p for p in C if base*norm(p,d) <= d}
        nonzero = ball - {(0, 0)}
        if not nonzero:
            continue
        p = min(nonzero, key=lambda x: norm(x, d))
        lifted = tuple(x if x*2 <= d else x-d for x in p)
        rad = norm(p,d)
        j = (3*d + base*rad-1)//(base*rad)
        g = tuple(j*x for x in lifted)
        check(3*d <= base*max(map(abs,g)) <= 4*d, h,k,"step")
        used = set()
        for z in range(base//10):
            translated = {((x+z*g[0]) % d,(y+z*g[1]) % d) for x,y in ball}
            check(not (used & translated), h,k,z,"overlap")
            used |= translated
            check(used <= C.keys(), h,k,z,"outside subgroup")
        nonzero_packings += 1
    pairs += 1
    vectors += d1*d2
print(dict(period_pairs=pairs, exact_ordered_differences=vectors,
           nontrivial_intersections=nontrivial_intersections,
           nonzero_ball_packings=nonzero_packings))
