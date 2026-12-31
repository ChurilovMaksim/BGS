if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np, json
from scipy.integrate import quad
rng = np.random.default_rng(21673)
broad = 0
fourier = 0
pv = []
wrong = 0
for N in [2, 3, 7, 41, 401, 10001]:
    for j in range(160):
        a = float(np.exp(rng.uniform(-2, 3)))
        br = a * (3 + np.exp(rng.uniform(-4, 7)))
        bi = float(rng.uniform(-100, 100) * max(N, br))
        b = br + 1j * bi
        h = b - a
        H = b + a
        u = np.exp(1j * rng.uniform(-np.pi, np.pi, N))
        if N >= 3:
            u[1] = u[0]
        w = rng.dirichlet(np.ones(N))
        r = lambda t: np.exp(-t.real / N) * np.exp(-1j * t.imag / N)
        Aq, Cq = (r(H), r(h))
        hp = (1 + Cq * u) / (1 - Cq * u)
        hq = (1 + Cq * u.conj()) / (1 - Cq * u.conj())
        Hp = (1 + Aq * u) / (1 - Aq * u)
        Hq = (1 + Aq * u.conj()) / (1 - Aq * u.conj())
        Flog = -2 * a + np.sum(np.log(1 - Cq * u) + np.log(1 - Cq * u.conj()) - np.log(1 - Aq * u) - np.log(1 - Aq * u.conj()))
        if not Flog.real <= 1e-10:
            raise RuntimeError('original finite predicate failed at line 20')
        bp = (w @ Hp).real
        bq = (w @ Hq).real
        dp = 1j * (w @ (hp - Hp))
        dq = -1j * (w @ (hq - Hq))
        zp = 1j * (w @ Hp)
        zq = -1j * (w @ Hq)
        if not (bp > 0 and bq > 0):
            raise RuntimeError('original finite predicate failed at line 24')
        if not abs(dp) <= 2 * a / (br - a) * bp * (1 + 1e-07) + 1e-13:
            raise RuntimeError('original finite predicate failed at line 25')
        if not abs(dq) <= 2 * a / (br - a) * bq * (1 + 1e-07) + 1e-13:
            raise RuntimeError('original finite predicate failed at line 26')
        x = r(2 * b)
        k = 4 * N * N * np.sinh(a / N) ** 2 * (1 - x) ** 2 / ((1 - x * np.exp(-2 * a / N)) * (1 - x * np.exp(2 * a / N)))
        if not abs(k) >= 2.25 * a * a * (1 - 1e-10):
            raise RuntimeError('original finite predicate failed at line 28')
        expr = -1j * np.pi * dp + 1j * np.pi * dq + 2j * np.pi * dp * dq / (zp - zq)
        if not abs(expr) <= np.pi * (abs(dp) + abs(dq) + 2 * abs(dp * dq) / (bp + bq)) * (1 + 1e-12) + 1e-14:
            raise RuntimeError('original finite predicate failed at line 30')
        broad += 1
        if j < 4:

            def integrand(z):

                def term(x):
                    return -dp / (x - zp) - dq / (x - zq) + dp * dq / ((x - zp) * (x - zq))
                return term(z) + term(-z)
            qre = quad(lambda z: integrand(z).real, 0, np.inf, epsabs=1e-10, limit=500)[0]
            qim = quad(lambda z: integrand(z).imag, 0, np.inf, epsabs=1e-10, limit=500)[0]
            err = abs(qre + 1j * qim - expr)
            if not err <= 3e-07 * (1 + abs(expr)):
                raise RuntimeError('original finite predicate failed at line 41')
            pv.append(err)
for N in [2, 3, 7, 41]:
    a, b = (0.37, 1.3)
    L = 5

    def psi(x):
        return np.exp(1 - 1 / (1 - x * x)) if abs(x) < 1 else 0
    ys, ws = np.polynomial.legendre.leggauss(240)
    g = np.exp(2 * ys) * np.array([psi(x) for x in ys])
    ts, tw = np.polynomial.legendre.leggauss(500)
    ts = ts * 80
    tw = tw * 80
    gh = np.exp(-1j * np.outer(ts, ys)) @ (ws * g)
    for n in range(1, 2 * N + 1):
        for M in range(n + 1, n + min(N, 4)):
            if M + n < N + 1:
                continue
            s = L - 1j * ts * L / 2
            wedge = lambda x, y: np.exp(-2 * (y * M + x * n) / N) - np.exp(-2 * (x * M + y * n) / N)
            val = tw * gh @ (wedge(a + s, b) + wedge(a, b + s)) / (2 * np.pi)
            ref = wedge(a, b) * psi(L * n / N)
            if not abs(val - ref) < 2e-06:
                raise RuntimeError('original finite predicate failed at line 58')
            if not psi(L * M / N) == 0:
                raise RuntimeError('original finite predicate failed at line 59')
            fourier += 1
print(json.dumps(dict(broad_complex=broad, pv_cases=len(pv), max_pv_error=max(pv), fourier_cutoff=fourier, pass_all=True), indent=2))
