if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import math, json, numpy as np
l = F(291, 50)
a = F('1.414214')
b = F('2.412467')
c = F('.586210')
d = F('.577745')
if not (a * a > 2 and b * b < l and (c * c < 2 / l) and (d * d > 2 / (l + 1 / l))):
    raise RuntimeError('original finite predicate failed at line 4')
bd = a / (b - 1) - c + d
if not bd < F('.994'):
    raise RuntimeError('original finite predicate failed at line 5')
e = F(1, 10 ** 8)
t = F(1, 10 ** 4)
lo = F('5.828')
hi = F('5.829')
if not (F('1.414') ** 2 < 2 and F('1.4145') ** 2 > 2):
    raise RuntimeError('original finite predicate failed at line 8')
if not hi * e + (1 + e) * t / lo < F('0.00002'):
    raise RuntimeError('original finite predicate failed at line 9')
if not (1 - t) * (lo - F('0.000001')) > l:
    raise RuntimeError('original finite predicate failed at line 10')
rng = np.random.default_rng(123)
err = 0
ineq = 0
for n in [3, 5, 7]:
    g = rng.normal(size=n) + 1j * rng.normal(size=n)
    g /= np.linalg.norm(g)
    gs = np.array([np.roll(g, a) * np.exp(2j * np.pi * b * np.arange(n) / n) for a in range(n) for b in range(n)])
    E = np.einsum('xi,xj->xij', gs, gs.conj()) / n
    U = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))[0]
    for j in range(-9, 10):
        V = np.linalg.matrix_power(U, j)
        q = np.einsum('xi,ij,xj->x', gs.conj(), V, gs)
        B = np.einsum('x,xij->ij', q, E)
        M = np.einsum('xij,jk,xkl->il', E, V, E)
        err = max(err, np.max(abs(M - B / n)))
        D = np.einsum('x,xij->ij', abs(q) ** 2, E) - B.conj().T @ B
        if not np.linalg.eigvalsh(D).min() > -1e-12:
            raise RuntimeError('original finite predicate failed at line 23')
        ineq += 1
if not err < 1e-12:
    raise RuntimeError('original finite predicate failed at line 24')
print(json.dumps({'strict_sum_rational_upper': str(bd), 'decimal': float(bd), 'cone_margin': float((1 - t) * (lo - F('0.000001'))), 'finite_memory_checks': ineq, 'max_identity_error': err}, indent=2))
