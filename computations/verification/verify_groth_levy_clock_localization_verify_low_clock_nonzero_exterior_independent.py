"""Independent compact lower Fourier guard with genuine nonzero exterior-sector weights."""
if not __debug__:
    raise RuntimeError('Assertions required')
import json, numpy as np
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss
L = 5.0
a = 0.37
b = 1.3
ys, ws = leggauss(500)
ts, tw = leggauss(1200)
ts = ts * 220
tw = tw * 220

def psi(x):
    return np.exp(1 - 1 / (1 - x * x)) if abs(x) < 1 else 0.0
g = np.exp(2 * ys) * np.array([psi(x) for x in ys])
gh = np.exp(-1j * np.outer(ts, ys)) @ (ws * g)
s = L - 1j * ts * L / 2
sw = L + 1j * ts * L / 2
cases = 0
nonzero = 0
wrong = 0
err = 0.0
wrongerr = 0.0
maxref = 0.0
for N in (13, 41, 97):
    for n in range(1, int(N / L) + 2):
        for M in sorted({max(n + 1, N + 1 - n), N, n + N - 1}):
            if not (M > n and M - n < N and (M + n >= N + 1)):
                continue
            wedge = lambda x, y: np.exp(-2 * (y * M + x * n) / N) - np.exp(-2 * (x * M + y * n) / N)
            true = tw * gh @ (wedge(a + s, b) + wedge(a, b + s)) / (2 * np.pi)
            false = tw * gh @ (wedge(a + sw, b) + wedge(a, b + sw)) / (2 * np.pi)
            ref = wedge(a, b) * psi(L * n / N)
            if not psi(L * M / N) == 0:
                raise RuntimeError('original finite predicate failed at line 19')
            e = abs(true - ref)
            err = max(err, e)
            ee = abs(false - ref)
            wrongerr = max(wrongerr, ee)
            cases += 1
            if abs(ref) > 0.0001:
                nonzero += 1
                wrong += ee > 0.0001
                maxref = max(maxref, abs(ref))
if not (err < 5e-07 and nonzero > 25 and (wrong > 25)):
    raise RuntimeError('original finite predicate failed at line 22')
print(json.dumps(dict(cases=cases, nonzero_exterior_weights=int(nonzero), wrong_fourier_sign_rejected=int(wrong), max_correct_error=float(err), max_wrong_error=float(wrongerr), max_nonzero_reference=float(maxref)), indent=2))
