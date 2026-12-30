if not __debug__:
    raise RuntimeError('normal verification required; optimized Python rejected')
import pathlib, hashlib, itertools, math, json
from fractions import Fraction as F
import numpy as np
from scipy.linalg import expm, schur
src = (pathlib.Path(__file__).resolve().parents[2] / 'mathematics' / 'fixed-map' / 'native_fixed_strength_static_planck_echo_poisson_law_and_spectral_width.md')
if not hashlib.sha256(src.read_bytes()).hexdigest() == '311592331f1035a974b6b0fd2804815eda4745c9063cab688724cc57ac0958a8':
    raise RuntimeError('original finite predicate failed at line 7')
rng = np.random.default_rng(625414)
cs = {}

def C(tag, yes):
    if not yes:
        raise AssertionError(tag)
    cs[tag] = cs.get(tag, 0) + 1
adj = lambda x: x.conj().T

def pairing(A):
    if not A:
        yield []
        return
    for j in range(1, len(A)):
        for t in pairing(A[1:j] + A[j + 1:]):
            yield ([(A[0], A[j])] + t)

def determinant(A):
    B = [list(map(F, row)) for row in A]
    d = F(1)
    for i in range(len(B)):
        u = next((k for k in range(i, len(B)) if B[k][i]), None)
        if u is None:
            return F(0)
        if u != i:
            B[i], B[u] = (B[u], B[i])
            d *= -1
        piv = B[i][i]
        d *= piv
        for k in range(i + 1, len(B)):
            fac = B[k][i] / piv
            for j in range(i, len(B)):
                B[k][j] -= fac * B[i][j]
    return d

def W(n, a, b):
    return np.diag(np.exp(2j * np.pi * b * (np.arange(n) + a / 2) / n)) @ np.roll(np.eye(n), -int(a), axis=0)
moms = []
for p in range(1, 6):
    total = F()
    for P in pairing(list(range(2 * p))):
        D = np.zeros((p, p), int)
        for i, j in itertools.combinations(range(p), 2):
            D[i, j] = int(P[i][0] < P[j][0] < P[i][1] < P[j][1])
            D[j, i] = -D[i, j]
        det = determinant([[F(i == j) + F(int(D[i, j]), 2) for j in range(p)] for i in range(p)])
        C('skew_crossing_positive_denominator', det >= 1)
        total += 1 / det
        if p <= 4:
            n = 7
            v = rng.integers(-3, 4, (p, 2))
            seq = [None] * (2 * p)
            for i, (l, r) in enumerate(P):
                seq[l] = W(n, *v[i])
                seq[r] = adj(seq[l])
            Q = np.eye(n, dtype=complex)
            for x in seq:
                Q = Q @ x
            e = np.exp(2j * np.pi * (v[:, 0] @ D @ v[:, 1]) / n)
            C('actual_finite_Weyl_each_crossing_phase', np.linalg.norm(Q - e * np.eye(n)) < 1e-12)
    total /= 2 ** p
    moms.append(str(total))
C('nonGaussian_nonWigner_real_m4_exact', moms[:2] == ['1/2', '7/10'])
for n in (3, 5, 9, 13, 21, 31):
    ce = list(range(-(n // 2), n // 2 + 1))
    labs = list(itertools.product(ce, repeat=2))
    ga = np.array([sum((np.exp(-np.pi * (j + n * a) ** 2 / n) for a in range(-5, 6))) for j in range(n)])
    ga /= np.linalg.norm(ga)
    ws = np.array([W(n, *d) for d in labs])
    q = abs(np.einsum('i,dij,j->d', ga, ws, ga)) ** 4
    q[labs.index((0, 0))] = 0
    d = np.array(labs)
    phase = np.exp(2j * np.pi * (d[:, 0, None] * d[None, :, 1] - d[:, 1, None] * d[None, :, 0]) / n)
    m2 = sum(q) / n
    four = 2 * m2 * m2 + np.real(q @ phase @ q) / n ** 2
    C('periodized_centered_variance', abs(m2 - (0.5 - 1 / n)) < 4 * np.exp(-n / 3))
    C('periodized_centered_fourth', abs(four - (0.7 - 3 / n + 3 / n ** 2)) < 5 * np.exp(-n / 3))
    if n > 13:
        continue
    D = np.diag(np.exp(2j * np.pi * np.arange(n) ** 2 / n))
    F0 = np.exp(2j * np.pi * np.outer(np.arange(n), np.arange(n)) / n) / np.sqrt(n)
    U = F0 @ F0 @ (F0 @ D @ adj(F0)) @ D @ (F0 @ D @ adj(F0))

    def field():
        Z = np.zeros(len(q), complex)
        for k, lab in enumerate(labs):
            ix = labs.index((-lab[0], -lab[1]))
            if k < ix:
                Z[k] = (rng.normal() + 1j * rng.normal()) * np.sqrt(q[k] / 2)
                Z[ix] = Z[k].conjugate()
        return np.einsum('d,dij->ij', Z, ws) / np.sqrt(n)
    for rep in range(3):
        H = field()
        C('centered_H_exact', abs(np.trace(H)) < 1e-13 and np.linalg.norm(H - adj(H)) < 1e-13)
        ee, E = np.linalg.eigh(H)
        base = 0.7
        B = expm(1j * base * H) @ U
        Bt, S0 = schur(B, output='complex')
        z0 = np.diag(Bt)
        for diff in (-0.81, 0.03, 1e-05):
            V = expm(1j * diff * H) @ B
            T, S1 = schur(V, output='complex')
            z1 = np.diag(T)
            weights = abs(adj(S1) @ S0) ** 2 / n
            rel = z1[:, None] * z0.conj()[None, :]
            D_h = E * (np.expm1(1j * diff * ee) / (1j * diff)) @ adj(E)
            for m in (0, 1, 2, 3):
                vm = np.linalg.matrix_power(V, m)
                bm = np.linalg.matrix_power(B, m)
                got = np.sum(weights * rel ** m)
                exact = np.trace(vm @ adj(bm)) / n
                C('exact_unpinched_overlap_two_strengths', abs(got - exact) < 2e-13)
                tau = np.sum(weights * abs(1 - rel) ** 2 * rel ** m) / diff ** 2
                pred = np.trace(adj(D_h) @ vm @ D_h @ adj(bm)) / n
                C('exact_tiny_h_chord_precision', abs(tau - pred) < 1e-08)
        lam = np.array([j // 2 for j in range(n)], dtype=float)
        J = np.diag(lam)
        eps = 0.0001

        def cube(X):
            return X @ X @ X
        fd = np.trace(H @ (cube(J + eps * H) - cube(J - eps * H)) / (2 * eps)).real
        divided = lam[:, None] ** 2 + lam[:, None] * lam[None, :] + lam[None, :] ** 2
        C('Wegner_divided_difference_including_ties', abs(fd - (abs(H) ** 2 * divided).sum()) < 1e-05 and (divided >= 0).all())
for s in (0.05, 0.2, 0.6):
    c = sum(((-1) ** k * float(F(mm)) * s ** (2 * k) / math.factorial(2 * k) for k, mm in enumerate(['1'] + moms)))
    grid = np.arange(4096) * 2 * np.pi / 4096
    R = (1 - c * c) / (1 - 2 * c * np.cos(grid) + c * c)
    for m in (0, 1, 3, 7):
        expect = (c ** m + c ** (4096 - m)) / (1 - c ** 4096)
        C('Poisson_full_geometric_alias', abs(np.mean(R * np.exp(1j * m * grid)) - expect) < 5e-08)
print(json.dumps({'checks': cs, 'total': sum(cs.values()), 'exact_even_moments': moms, 'status': 'PASS', 'seed': 625414}, indent=2, sort_keys=True))
