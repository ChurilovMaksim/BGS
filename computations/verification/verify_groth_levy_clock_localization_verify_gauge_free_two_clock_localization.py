if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np, json
from scipy.integrate import quad
from scipy.special import expit
rng = np.random.default_rng(12873)
complex_a = 0
pv = []
wrong = 0
compact = 0
high = 0
for N in [2, 3, 7, 41, 401, 10001]:
    for j in range(160):
        r = float(np.exp(rng.uniform(-2, 3)))
        b = r * (1 + np.exp(rng.uniform(-3, 6)))
        t = float(rng.uniform(-100, 100) * max(N, b))
        a = r + 1j * t
        h = b - a
        H = b + a
        u = np.exp(1j * rng.uniform(-np.pi, np.pi, N))
        if N >= 3:
            u[1] = u[0]
        w = rng.dirichlet(np.ones(N))
        rr = lambda t: np.exp(-t.real / N) * np.exp(-1j * t.imag / N)
        Aq, Cq = (rr(H), rr(h))
        hp = (1 + Cq * u) / (1 - Cq * u)
        hq = (1 + Cq * u.conj()) / (1 - Cq * u.conj())
        Hp = (1 + Aq * u) / (1 - Aq * u)
        Hq = (1 + Aq * u.conj()) / (1 - Aq * u.conj())
        Flog = -2 * r + np.sum(np.log(1 - Cq * u) + np.log(1 - Cq * u.conj()) - np.log(1 - Aq * u) - np.log(1 - Aq * u.conj()))
        if not Flog.real <= 1e-10:
            raise RuntimeError('original finite predicate failed at line 19')
        bp = (w @ Hp).real
        bq = (w @ Hq).real
        zp = 1j * (w @ Hp)
        zq = -1j * (w @ Hq)
        dp = -1j * (w @ hq) - zp
        dq = 1j * (w @ hp) - zq
        C = 2 + 2 * r / (b - r)
        if not abs(dp) <= C * bp * (1 + 1e-07) + 1e-13:
            raise RuntimeError('original finite predicate failed at line 24')
        if not abs(dq) <= C * bq * (1 + 1e-07) + 1e-13:
            raise RuntimeError('original finite predicate failed at line 25')
        wrong += abs(1j * (w @ hp) - zp) > C * bp * (1 + 1e-08) or abs(-1j * (w @ hq) - zq) > C * bq * (1 + 1e-08)
        x = rr(2 * b)
        csch2 = lambda z: 4 * np.exp(-2 * z) / (1 - np.exp(-2 * z)) ** 2
        rec = (csch2(a / N) - csch2(b / N)) / (4 * N * N)
        if max(abs(Aq), abs(Cq)) > 1e-100:
            kinv = Aq * Cq * (1 - Aq * Aq) * (1 - Cq * Cq) / ((Aq - Cq) ** 2 * (1 - Aq * Cq) ** 2 * N * N)
            if not np.isclose(kinv, rec, rtol=1e-07, atol=1e-12):
                raise RuntimeError('original finite predicate failed at line 34')
        if not abs(rec) <= 0.25 * (1 / r ** 2 + 1 / b ** 2) * (1 + 1e-09):
            raise RuntimeError('original finite predicate failed at line 35')
        expr = -1j * np.pi * dp + 1j * np.pi * dq + 2j * np.pi * dp * dq / (zp - zq)
        if not abs(expr) <= np.pi * (abs(dp) + abs(dq) + 2 * abs(dp * dq) / (bp + bq)) * (1 + 1e-12) + 1e-14:
            raise RuntimeError('original finite predicate failed at line 37')
        complex_a += 1
        if j < 4:

            def integrand(z):

                def term(x):
                    return -dp / (x - zp) - dq / (x - zq) + dp * dq / ((x - zp) * (x - zq))
                return term(z) + term(-z)
            qre = quad(lambda z: integrand(z).real, 0, np.inf, epsabs=1e-10, limit=500)[0]
            qim = quad(lambda z: integrand(z).imag, 0, np.inf, epsabs=1e-10, limit=500)[0]
            err = abs(qre + 1j * qim - expr)
            if not err <= 3e-07 * (1 + abs(expr)):
                raise RuntimeError('original finite predicate failed at line 45')
            pv.append(err)

def psi(x):
    x = np.asarray(x)
    out = np.ones_like(x, dtype=float)
    out[x >= 2] = 0
    m = (x > 1) & (x < 2)
    y = x[m] - 1
    out[m] = expit(1 / y - 1 / (1 - y))
    return out
for R in [2.4, 6.1, 10.3]:
    c = 0.2
    a = 0.7
    b = 1.5
    c = 0.2
    a = 0.7
    b = 1.5
    ts = np.linspace(-200, 200, 16001)
    tw = np.full_like(ts, ts[1] - ts[0])
    tw[[0, -1]] *= 0.5
    z = 2 * c + 1j * ts
    e = np.exp(-z * R)
    I = [(1 - e) / z]
    for k in range(1, 6):
        I.append((k * I[-1] - R ** k * e) / z)
    gh = e * (10 * I[3] / R ** 3 - 15 * I[4] / R ** 4 + 6 * I[5] / R ** 5 + e / z)

    def chi(x):
        y = np.clip(x / R - 1, 0, 1)
        return 10 * y ** 3 - 15 * y ** 4 + 6 * y ** 5
    for N in [3, 7, 41]:
        for _ in range(60):
            n = int(rng.integers(1, int(3 * R * N)))
            M = n + int(rng.integers(1, N))
            if M + n < N + 1:
                continue
            s = -c - 1j * ts / 2
            wedge = lambda u, v: np.exp(-2 * (v * M + u * n) / N) - np.exp(-2 * (u * M + v * n) / N)
            val = tw * gh @ (wedge(a + s, b) + wedge(a, b + s)) / (2 * np.pi)
            ref = wedge(a, b) * (chi(M / N) + chi(n / N))
            if not abs(val - ref) < 4e-06:
                raise RuntimeError((R, N, n, M, val, ref))
            high += 1
    for N in [3, 7, 41, 101]:
        for L in [2.5, 6.6, 15.2]:
            for _ in range(1000):
                n = int(rng.integers(1, int(3 * R * N)))
                M = n + int(rng.integers(1, N))
                Lw = float(psi(L * n / N))
                P = (float(psi(M / (R * N))) + float(psi(n / (R * N)))) / 2
                if not np.isclose((1 - Lw) * P, P - Lw, atol=1e-15):
                    raise RuntimeError('original finite predicate failed at line 80')
                compact += 1
print(json.dumps(dict(complex_contrast=complex_a, wrong_unswapped_pole_rejected=int(wrong), pv_cases=len(pv), max_pv_error=max(pv), high_fourier=high, disjoint_combined=compact, pass_all=True), indent=2))
