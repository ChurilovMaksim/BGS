"""Exact integer guards for the single-kick quartic and zero-mask lemmas.
No assertion bypass under -O/-OO; no analytic estimate is numerically certified.
"""
import json

H = (-9, -8, -7, -6, -5, -2, -1, 1, 2, 5, 6, 7, 8, 9)


def check(condition, reason):
    if not condition:
        raise ArithmeticError(reason)


def eval_poly(p, x):
    s = 0
    for a in reversed(p):
        s = x * s + a
    return s


def isolator(k):
    poly = [0, 0, 1]
    for h in H:
        if h != k:
            poly = [-h * x + y for x, y in zip([*poly, 0], [0, *poly], strict=True)]
    return poly


def run():
    rows = []
    for k, expected, size in ((1, 1219276800, 2563730000),
                              (2, -6706022400, 1538238000)):
        p = isolator(k)
        got = eval_poly(p, k)
        check(got == expected, "normalization")
        check(all(eval_poly(p, h) == 0 for h in (*H, 0) if h != k),
              "frequency isolation")
        check(sum(map(abs, p)) == size and size < 14 * abs(got), "coefficient bound")
        rows.append((k, got, size))
    matches = {}
    for q in (3, 5, 7, 13, 49):
        count = sum((b == 0 and d == c) or (d == 0 and b == c)
                    for b in range(q) for c in range(q) for d in range(q))
        check(count * q == 2 * q * q - q, "matching quartets")
        matches[q] = count * q
    fibers = 0
    for q in (49, 343, 2401, 16807):
        step = q // 49
        products = {a * (q // 7) + b * step for a in range(7) for b in range(7)}
        check(products == set(range(0, q, step)), "cyclotomic product")
        for size in (7, 49):
            step = q // size
            for b in range(step):
                seq = tuple(b + j * step for j in range(size))
                check(len(set(seq)) == size and max(seq) < q, "polynomial fiber")
                check(all(x % step == b for x in seq), "fiber recovery")
                fibers += 1
    print(json.dumps({"isolators": rows, "matching_quartets": matches, "fibers": fibers},
                     sort_keys=True))


if __name__ == "__main__":
    run()
