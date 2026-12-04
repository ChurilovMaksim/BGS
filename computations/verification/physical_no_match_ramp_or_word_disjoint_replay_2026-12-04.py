"""Exact finite Boolean and Gaussian-integer no-match identities; no physical asymptotic test."""
from itertools import product

ZERO = (0, 0)
ONE = (1, 0)

def add(a, b):
    return (a[0]+b[0], a[1]+b[1])

def mul(a, b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])

def conjugate(a):
    return (a[0], -a[1])

def scale(a, n):
    return (n*a[0], n*a[1])

def amplitude(x):
    y = ONE
    for i, a in enumerate(x):
        b = x[(i+1) % len(x)]
        y = mul(y, ((a+3*b) % 5-2, (2*a+b+1) % 3-1))
    return y

def shifts(x):
    return {x[i:]+x[:i] for i in range(len(x))}

def word_pred(x, t):
    d = {}
    m = len(x)
    for i in range(m):
        u = tuple(x[(i+j) % m] for j in range(t+1))
        d.setdefault(u, set()).add(x[(i-1) % m])
    return d

def require(ok, record):
    if not ok:
        raise RuntimeError(f"No-match/ramp replay failed: {record}")

cases = pairs = shares = repeats = mobius = 0
for n, m_max in ((2, 6), (3, 4)):
    for m, t in product(range(1, m_max+1), range(4)):
        rows = []
        cycles = {}
        for x in product(range(n), repeat=m):
            w = word_pred(x, t)
            amp = amplitude(x)
            root_set = shifts(x)
            is_simple = len(w) == len(root_set)
            rows.append((x, w, amp, root_set, is_simple))
            if is_simple:
                ell = len(root_set)
                cycles[min(root_set)] = scale(mul(amp, conjugate(amp)), ell**2)
        direct = common = disjoint = ZERO
        for x, w, a, root_set, is_simple in rows:
            for y, v, b, _, _ in rows:
                overlap = w.keys() & v.keys()
                no_conflict = not any(len(w[q] | v[q]) > 1 for q in overlap)
                pairs += 1
                if overlap:
                    require(no_conflict == (is_simple and y in root_set), (n, m, t, x, y))
                if no_conflict:
                    wgt = mul(a, conjugate(b))
                    direct = add(direct, wgt)
                    if overlap:
                        shares += 1
                        repeats += len(root_set) < m
                        common = add(common, wgt)
                    else:
                        disjoint = add(disjoint, wgt)
        cyc_sum = ZERO
        for wgt in cycles.values():
            cyc_sum = add(cyc_sum, wgt)
        require(common == cyc_sum and direct == add(disjoint, cyc_sum), (n, m, t))
        words = sorted({q for _, states, _, _, _ in rows for q in states})
        if len(words) <= 9:
            idx = {q:i for i,q in enumerate(words)}
            masks = [(sum(1 << idx[q] for q in w.keys()), a) for _,w,a,_,_ in rows]
            zz = ZERO
            # 0 unused, 1 allowed to x, 2 allowed to y.
            for tags in product((0, 1, 2), repeat=len(words)):
                left = right = ZERO
                aa = sum(1 << i for i,d in enumerate(tags) if d == 1)
                bb = sum(1 << i for i,d in enumerate(tags) if d == 2)
                for mask, a in masks:
                    if mask & ~aa == 0:
                        left = add(left, a)
                    if mask & ~bb == 0:
                        right = add(right, a)
                zz = add(zz, scale(mul(left, conjugate(right)), (-1)**tags.count(0)))
                mobius += 1
            require(zz == disjoint, (n, m, t, "word masks"))
        cases += 1
print(f"cases {cases}; path pairs {pairs}; common pairs {shares}; repeated common {repeats}; masks {mobius}")
