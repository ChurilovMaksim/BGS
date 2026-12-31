if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json, numpy as np
from scipy.integrate import quad
rng = np.random.default_rng(2026123113)
n = 0
ep = 0.0
eq = 0.0
bounds = 0.0
wrong = 0
for N in (3, 7, 17, 31):
    for a, H in ((0.1, 2), (0.2, 5), (0.7, 12), (1.2, 40)):
        for layout in range(5):
            x = rng.uniform(-N, N, N)
            if layout == 1:
                x[:N // 2] = 0
            if layout == 2:
                x[:] = 0
            if layout == 3:
                x = np.arange(N) - N / 2
            if layout == 4:
                x = np.linspace(-0.01, 0.01, N)
            marks = rng.exponential(size=N)

            def field(r):
                return np.sum(2 * marks / (r - 2j * np.pi * x))
            A = field(H + a)
            C = field(H - a)
            b = A.real
            delta = complex(-(C.imag - A.imag), C.real - A.real)
            if not b > 0:
                raise RuntimeError('original finite predicate failed at line 15')
            const = abs(delta) ** 2 + 2 * b * delta.imag

            def D(y):
                return (-2 * delta.real * y + const) / (y * y + b * b)
            P = quad(lambda y: D(y) + D(-y), 0, np.inf, epsabs=1e-10)[0]
            Q = quad(lambda y: D(y) ** 2, -np.inf, np.inf, epsabs=1e-10)[0]
            p0 = np.pi * const / b
            q0 = np.pi * (4 * delta.real ** 2 / (2 * b) + const ** 2 / (2 * b ** 3))
            ep = max(ep, abs(P - p0))
            eq = max(eq, abs(Q - q0))
            wrong += abs(P + p0) > 1e-08
            if not (abs(P - p0) < 1e-08 and abs(Q - q0) < 1e-08):
                raise RuntimeError('original finite predicate failed at line 20')
            bounds = max(bounds, abs(delta) * H / (a * b))
            n += 1
if not (wrong > 70 and bounds < 6):
    raise RuntimeError('original finite predicate failed at line 22')
print(json.dumps(dict(cases=n, pv_error=ep, squared_jump_error=eq, wrong_pv_sign_rejections=int(wrong), broad_derivative_scaled_ratio_max=bounds), indent=2))
