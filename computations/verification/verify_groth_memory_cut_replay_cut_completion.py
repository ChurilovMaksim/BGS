if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np, itertools as it, math, json
rng = np.random.default_rng(2026)

def frame(n):
    g = rng.normal(size=n) + 1j * rng.normal(size=n)
    g /= np.linalg.norm(g)
    gs = np.array([np.roll(g, a) * np.exp(2j * np.pi * b * np.arange(n) / n) for a, b in it.product(range(n), repeat=2)])
    J = gs.conj() / np.sqrt(n)
    U = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))[0]
    E = np.einsum('xi,xj->xij', gs, gs.conj()) / n
    return (U, J @ U @ J.conj().T, E)

def cutmap(U, E, p, cut):
    n = len(U)
    D = len(E)
    k = max(p) + 1
    xs = list(it.product(range(D), repeat=k))
    As = []
    Bs = []
    for x in xs:
        A = np.eye(n, dtype=complex)
        B = A.copy()
        for v in p[:cut]:
            A = U @ E[x[v]] @ A
        for v in p[cut:]:
            B = U @ E[x[v]] @ B
        As.append(A)
        Bs.append(B)
    Am = np.concatenate(As, axis=0)
    Bm = np.concatenate(Bs, axis=1)
    s = k - len(set(p[:cut]) & set(p[cut:]))
    h = len(p) - k
    if not np.linalg.norm(Am, 2) * np.linalg.norm(Bm, 2) <= n ** (-h + s / 2) + 1e-10:
        raise RuntimeError('original finite predicate failed at line 18')
    return (xs, As, Bs, h, s)
checks = 0
maxerr = 0
patterns = [((0, 0), 1), ((0, 1, 0, 1), 2), ((0, 1, 0, 2, 1, 2), 3), ((0, 1, 2, 0, 1), 2), ((0, 0, 1, 2, 1), 3), ((0, 1, 2, 3), 2)]
for n in (2, 3):
    U, K, E = frame(n)
    a = 0.2
    b = 0.7
    A = np.exp(-(b + a) / n)
    C = np.exp(-(b - a) / n)
    for p, c in patterns:
        if max(p) > 2 and n == 3:
            continue
        maps = [cutmap(U, E, p, c)]
        if max(p) == 0:
            maps2 = [cutmap(U, E, (0, 1, 0, 1), 2)]
            families = [maps, maps + maps2]
        else:
            families = [maps]
        for fm in families:
            for z in [0.2 + 0.4j, np.exp(0.8j)]:
                nreg = n ** len(fm)
                total = np.zeros((nreg, nreg), complex)
                expected = 0j
                fmax = 0
                for ids in it.product(*(range(len(t[0])) for t in fm)):
                    xs = sum((t[0][j] for t, j in zip(fm, ids)), ())
                    S = set(xs)
                    if len(S) != len(xs):
                        continue
                    keep = [j for j in range(len(K)) if j not in S]
                    Q = K[np.ix_(keep, keep)]
                    eye = np.eye(len(keep))
                    f = np.linalg.det(eye - C * z * Q) / np.linalg.det(eye - A * z * Q)
                    fmax = max(fmax, abs(f))
                    As = np.array([[1]], complex)
                    Bs = As.copy()
                    prod = 1 + 0j
                    for t, j in zip(fm, ids):
                        As = np.kron(As, t[1][j])
                        Bs = np.kron(Bs, t[2][j])
                        prod *= np.trace(t[2][j] @ t[1][j])
                    total += f * (Bs @ As)
                    expected += f * prod
                maxerr = max(maxerr, abs(np.trace(total) - expected))
                bound = math.prod((n ** (1 - t[3] + t[4] / 2) for t in fm)) * math.exp(a)
                if not (fmax <= math.exp(a) + 1e-10 and abs(expected) <= bound + 1e-10):
                    raise RuntimeError('original finite predicate failed at line 40')
                checks += 1
if not maxerr < 1e-10:
    raise RuntimeError('original finite predicate failed at line 42')
print(json.dumps({'actual_completion_weight_checks': checks, 'max_error': maxerr, 'status': 'PASS'}, indent=2))
