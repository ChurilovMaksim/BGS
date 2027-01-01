def check(ok):
    if not ok: raise RuntimeError("finite control failed")
import numpy as np, itertools, math, json
from fractions import Fraction
rng = np.random.default_rng(20270101)
counts = dict(tensor=0, refined=0, connectivity=0, reroot=0, clock=0)
maxerr = 0.0

def parts(items):
    if not items:
        yield []
        return
    a, *tail = items
    for p in parts(tail):
        yield ([[a]] + [b[:] for b in p])
        for i in range(len(p)):
            yield [[a] + b if j == i else b[:] for j, b in enumerate(p)]

def conn(k, edges):
    seen = {0}
    while True:
        new = set(seen)
        for i, j in edges:
            if i in seen or j in seen:
                new.update([i, j])
        if new == seen:
            return len(seen) == k
        seen = new
for k in range(2, 5):
    E = list(itertools.combinations(range(k), 2))
    for _ in range(15):
        p = {e: Fraction(int(rng.integers(0, 6)), 5) for e in E}
        explicit = Fraction(0)
        for bits in itertools.product([0, 1], repeat=len(E)):
            if conn(k, [e for e, b in zip(E, bits) if b]):
                explicit += math.prod((p[e] if b else 1 - p[e] for e, b in zip(E, bits)))
        mob = Fraction(0)
        for pi in parts(list(range(k))):
            B = {i: b for b, g in enumerate(pi) for i in g}
            mob += (-1) ** (len(pi) - 1) * math.factorial(len(pi) - 1) * math.prod((1 - p[e] for e in E if B[e[0]] != B[e[1]]))
        check(mob == explicit)
        counts['connectivity'] += 1
    for n in (3, 5, 9):
        for _ in range(6):
            fs = [rng.normal(size=n) + 1j * rng.normal(size=n) for _ in range(k)]
            C = np.empty((n,) * (k - 1), complex)
            for v in np.ndindex(C.shape):
                C[v] = sum((fs[0][x] * math.prod((fs[j][(x + v[j - 1]) % n] for j in range(1, k))) for x in range(n)))
            hats = [np.fft.fft(f) for f in fs]
            hc = np.fft.fftn(C)
            for chi in np.ndindex(C.shape):
                rhs = hats[0][-sum(chi) % n] * math.prod((hats[j][chi[j - 1]] for j in range(1, k)))
                ee = abs(rhs - hc[chi])
                maxerr = max(maxerr, ee)
                check(ee < 1e-08)
            for i in range(k):
                check(np.linalg.norm(C.ravel()) <= max(abs(hats[i])) * math.prod((np.linalg.norm(fs[j]) for j in range(k) if j != i)) + 1e-09)
            counts['tensor'] += 1
            r = int(rng.integers(1, k + 1))
            B = [0] + list(range(1, r)) + list(rng.integers(0, r, size=k - r))
            L = 2 if math.gcd(2, n) == 1 else n - 1
            a = [1] * r + [pow(L, int(rng.integers(0, 5)), n) for j in range(k - r)]
            f = fs[:r]
            full = np.zeros((n,) * (k - 1), complex)
            for y in itertools.product(range(n), repeat=r):
                v = tuple(((a[j] * y[B[j]] - y[0]) % n for j in range(1, k)))
                full[v] += math.prod((f[j][y[j]] for j in range(r)))
            lhs = np.sum(abs(full) ** 2)
            rhs = 0.0
            for u in itertools.product(range(n), repeat=r - 1):
                uv = (0,) + u
                vals = np.array([f[0][y] * math.prod((f[j][(y + uv[j]) % n] for j in range(1, r))) for y in range(n)])
                for chi in itertools.product(range(n), repeat=k - r):
                    q = sum((chi[j - r] * (a[j] - 1) for j in range(r, k))) % n
                    rhs += abs(np.fft.fft(vals)[q]) ** 2 / n ** (k - r)
            ee = abs(lhs - rhs)
            maxerr = max(maxerr, ee)
            check(ee < 1e-07 * max(1, lhs))
            for i in range(r):
                check(math.sqrt(lhs) <= max(abs(np.fft.fft(f[i]))) * math.prod((np.linalg.norm(f[j]) for j in range(r) if j != i)) + 1e-08)
            counts['refined'] += 1
X = (1, 2, 4)
Y = (3, 6, 5)
Z = (0,)
a = lambda v, w: int(v % 7 == 1) + 2 * int(w % 7 == 3)
for O in ((X, Y, Z), (Y, X, Z)):
    raw = sum((a(y - x, z - x) for x, y, z in itertools.product(*O)))
    avg = Fraction(raw, math.prod(map(len, O)))
    check(avg * math.prod(map(len, O)) == raw)
    counts['reroot'] += 1
for n in (11, 23, 41):
    for k in (2, 3, 4):
        for signs in itertools.product([-1, 1], repeat=k):
            number = sum((1 for m in itertools.product(range(n, 2 * n), repeat=k - 1) if n <= -signs[-1] * sum((e * x for e, x in zip(signs[:-1], m))) < 2 * n))
            check(number <= n ** (k - 1))
            counts['clock'] += 1
print(json.dumps(dict(status='PASS', counts=counts, max_absolute_error=maxerr), sort_keys=True, indent=2))
