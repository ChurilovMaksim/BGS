if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np, itertools as it, math, collections, json
rng = np.random.default_rng(42)

def partitions(n):
    if n == 0:
        yield ()
        return
    for p in partitions(n - 1):
        for i in range(1 + max(p, default=-1) + 1):
            yield (p + (i,))

def mu(p):
    return math.prod(((-1) ** (n - 1) * math.factorial(n - 1) for n in collections.Counter(p).values()))

def frame(n):
    g = rng.normal(size=n) + 1j * rng.normal(size=n)
    g /= np.linalg.norm(g)
    J = np.array([np.conj(np.roll(g, a)) * np.exp(-2j * np.pi * b * np.arange(n) / n) / np.sqrt(n) for a, b in it.product(range(n), repeat=2)])
    U = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))[0]
    if not np.max(abs(J.conj().T @ J - np.eye(n))) < 1e-12:
        raise RuntimeError('original finite predicate failed at line 12')
    return (J, U)

def direct(T, p, inj=False):
    k = max(p) + 1
    D = T[0].shape[0]
    s = 0j
    for xs in it.permutations(range(D), k) if inj else it.product(range(D), repeat=k):
        s += math.prod((t[xs[b], xs[a]] for t, a, b in zip(T, p, p[1:] + p[:1])))
    return s

def graph(p):
    k = max(p) + 1
    M = np.zeros((k, k), int)
    for a, b in zip(p, p[1:] + p[:1]):
        M[a, b] += 1
    return M

def core(M, v):
    n = M.sum(1)
    k = len(n)
    br = np.where(n > 1)[0]
    m = int(n.sum())
    P = M / n[:, None]
    if not len(br):
        return 1 - v ** m
    Q = np.zeros((len(br), len(br)))
    idx = {x: i for i, x in enumerate(br)}
    for i in br:
        for j, mul in enumerate(M[i]):
            if mul:
                l = 1
                while j not in idx:
                    j = int(np.flatnonzero(M[j])[0])
                    l += 1
                    if not l <= m:
                        raise RuntimeError('original finite predicate failed at line 33')
                Q[idx[i], idx[j]] += mul / n[i] * v ** l
    return np.linalg.det(np.eye(len(br)) - Q)
checks = collections.Counter()
errs = collections.defaultdict(float)
max_rat = 0
for n in (2, 3):
    J, U = frame(n)
    for m in range(1, 7):
        ps = [p for p in partitions(m) if max(p) < min(4, n * n)]
        for p in ps:
            k = max(p) + 1
            h = m - k
            T = [J @ np.linalg.matrix_power(U, int(r)) @ J.conj().T for r in rng.integers(-4, 5, size=m)]
            s = direct(T, p)
            si = direct(T, p, True)
            rem = sum((mu(q) * direct(T, tuple((q[i] for i in p))) for q in partitions(k)))
            errs['IE'] = max(errs['IE'], abs(rem - si))
            checks['IE'] += 1
            if not abs(s) <= n ** (1 - h) + 1e-10:
                raise RuntimeError('original finite predicate failed at line 47')
            if not abs(si) <= n ** (1 - h) * math.prod((1 + j / n for j in range(k))) + 1e-10:
                raise RuntimeError('original finite predicate failed at line 48')
            checks['bound'] += 1
            M = graph(p)
            v = np.exp(0.1 / n)
            errs['core'] = max(errs['core'], abs(core(M, v) - np.linalg.det(np.eye(k) - v * M / M.sum(1)[:, None])))
            checks['core'] += 1
            L = sum((np.array_equal(graph(q), M) for q in [])) if False else 0
            for q in it.product(range(k), repeat=m):
                if max(q) + 1 == k and np.array_equal(graph(q), M):
                    L += 1
            fac = math.prod((math.factorial(int(a)) for a in M.flat))
            nn = M.sum(1)
            c = math.prod((math.factorial(int(a)) for a in nn)) / fac
            if not (L > 0 and c / L <= 2 ** h / m + 1e-10):
                raise RuntimeError('original finite predicate failed at line 58')
            checks['rooted_count'] += 1
for k in range(1, 8):
    for q in (2, 3, 7):
        lhs = sum((abs(mu(p)) * q ** (-(k - len(set(p)))) for p in partitions(k)))
        rhs = math.prod((1 + j / q for j in range(k)))
        errs['Stirling'] = max(errs['Stirling'], abs(lhs - rhs))
        checks['Stirling'] += 1
print(json.dumps({'checks': checks, 'max_errors': errs}, indent=2))
if not max(errs.values()) < 1e-09:
    raise RuntimeError('original finite predicate failed at line 63')
