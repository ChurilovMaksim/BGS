#!/usr/bin/env python3
"""Exact scalar certificate for a native 41-power Cartan band sign; no physical computation."""
from math import comb, factorial
from fractions import Fraction as F


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def add(a, b, m=1, n=1):
    return [m*(a[i] if i < len(a) else 0)+n*(b[i] if i < len(b) else 0)
            for i in range(max(len(a), len(b)))]


def certificate(coef):
    d = 14
    p = [0]
    t = [[1], [-1, 2]]   # T_k(2s-1), power basis in s.
    for k in range(1, d):
        t.append(add(add(t[k], [0]+t[k], -2, 4), t[k-1], 1, -1))
    for k, c in coef.items():
        p = add(p, t[k], 1, c)
    fac = factorial(d)
    initial = [sum(p[i]*comb(k, i)*(fac//comb(d, i)) for i in range(k+1))
               for k in range(d+1)]
    stack = [(initial, 0)]
    leaves = deepest = 0
    while stack:
        b, dep = stack.pop()
        if all(v >= 0 for v in b):
            leaves += 1
            deepest = max(deepest, dep)
            continue
        check(dep < 14, "unresolved Bernstein positivity leaf")
        tri = [b]
        while len(tri[-1]) > 1:
            u = tri[-1]
            tri.append([x+y for x, y in zip(u, u[1:])])
        stack.append(([tri[j][0]*2**(d-j) for j in range(d+1)], dep+1))
        stack.append(([tri[d-j][j]*2**j for j in range(d+1)], dep+1))
    return leaves, deepest


a = F(9249, 10000)
w = {j: (4-16*abs(F(5*j, 41)-F(3, 2)))**2 for j in range(11, 15)}
check(w == {11: F(3600,1681), 12: F(19600,1681),
            13: F(11664,1681), 14: F(784,1681)}, "band weight convention")
simple_b, simple_x = F(1081,2000), F(9,50)
check(a*simple_b > simple_x, "orientation of covariance square root")
check((a*simple_b-simple_x)**2 > (1-a*a)*(1-simple_b*simple_b),
      "strict covariance bound")
simple_s = 2*(a+simple_b-1)
check(w[14]*simple_s/(w[12]+w[14]) < simple_x < simple_s,
      "quadratic cap minimum")
check(w[12]*simple_x**2+w[14]*(simple_s-simple_x)**2+w[13]*simple_b**2 > F(8,3),
      "elementary three-clock witness")
runs = (
    (F(66,125), {0:6622,1:-6324,11:-850,12:4075,13:-4268,14:756},
     1000, (14,7), F(21967777483250481,8232926667578125)),
    (F(5277,10000), {0:607780,1:-578496,11:-87099,12:398796,13:-416501,14:75526},
     100000, (17,10), F(4805547805125545236991,1801535610560115625000)),
)
for b, coef, scale, cover, expected in runs:
    check(certificate(coef) == cover, "Bernstein cover disagrees")
    linear = (-a*coef[1]-b*coef[13]-coef[0])/scale
    dual = sum(F(coef[j],scale)**2/w[j] for j in (11,12,14))
    sq = linear*linear/dual+w[13]*b*b
    check(linear > 0 and sq == expected and sq > F(8,3), "weighted energy guard")
    print(f"PASS: b={b}, leaves={cover[0]}, max_depth={cover[1]}, exact_V_lower={sq}")
