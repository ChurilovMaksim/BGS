if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np
import math
from scipy.integrate import quad
from scipy.special import wofz
s = 0.41
eta = 0.65
h = None

def cintegral(a, b, y, r=1):
    q = (a - y) / np.sqrt(2 * s)
    side = 1 if a.imag > b else -1
    p = side * q
    vals = [wofz(p)]
    if r > 1:
        vals.append(-2 * p * vals[0] + 2j / np.sqrt(np.pi))
    for k in range(2, r):
        vals.append(-2 * p * vals[k - 1] - 2 * (k - 1) * vals[k - 2])
    return side * 1j * np.pi * vals[r - 1] * (side / np.sqrt(2 * s)) ** (r - 1) / math.factorial(r - 1)

def integrate_y(fun, b):

    def f(v):
        return fun(v)
    return quad(f, -12, b, complex_func=True, epsabs=2e-08, epsrel=2e-08, limit=150)[0] + quad(f, b, 12, complex_func=True, epsabs=2e-08, epsrel=2e-08, limit=150)[0]

def klines(nodes, x, y, b):
    nodes = np.asarray(nodes, dtype=np.complex128)
    n = len(nodes)
    I = [cintegral(a, b, y) for a in nodes]
    den = [np.prod([a - c for j, c in enumerate(nodes) if j != i]) for i, a in enumerate(nodes)]

    def fun(v):
        z = 1j * v
        L = [np.prod([z - c for j, c in enumerate(nodes) if j != i]) / den[i] for i, a in enumerate(nodes)]
        val = sum((l * w for l, w in zip(L, I))) - cintegral(z, b, y)
        return 1j * np.exp((z - x) ** 2 / (2 * s)) * val
    return integrate_y(fun, b) / ((2j * np.pi) ** 2 * s)

def kuni(n, x, y, b):
    h = 2 * np.pi / n
    a = -np.sign(b) * 2j / h
    I = [cintegral(a, b, y, r) for r in range(1, n + 1)]

    def fun(v):
        z = 1j * v
        val = sum(((z - a) ** (r - 1) * I[r - 1] for r in range(1, n + 1))) - cintegral(z, b, y)
        return 1j * np.exp((z - x) ** 2 / (2 * s)) * val
    return integrate_y(fun, b) / ((2j * np.pi) ** 2 * s)

def residue(x, y):
    if x == y:
        return eta / (np.pi * s)
    return np.exp((x * x - y * y) / (2 * s)) * np.sin(eta * (y - x) / s) / (np.pi * (y - x))

def kdirect(nodes, x, y):
    out = 0.0
    for j, a in enumerate(nodes):
        others = np.delete(nodes, j)
        P = np.poly1d(np.poly(others)) / np.prod(a - others)
        f = P(x)
        for l in range(1, len(others) // 2 + 1):
            f += (-s / 2) ** l / math.factorial(l) * np.polyder(P, 2 * l)(x)
        out += np.exp(-(y - a) ** 2 / (2 * s)) / np.sqrt(2 * np.pi * s) * f
    return out
cases = 0
for aa in [np.array([-1.9, -0.2, 1.3]), np.array([-3.1, -0.9, 0.4, 1.8])]:
    for x in [-0.4, 0.2, 0.9]:
        for y in [-0.5, 0.1]:
            actual = residue(x, y) + klines(aa, x, y, -eta) - klines(aa, x, y, eta)
            if not abs(actual - kdirect(aa, x, y)) < 2e-07:
                raise RuntimeError((actual, kdirect(aa, x, y)))
            cases += 1
angles = np.array([-0.91, 0.54, 2.4])
n = len(angles)
h = 2 * np.pi / n
xy = [-0.3, 0.65]
R = np.array([[residue(x, y) for y in xy] for x in xy])
LM = np.array([[kuni(n, x, y, -eta) for y in xy] for x in xy])
LP = np.array([[kuni(n, x, y, eta) for y in xy] for x in xy])
Aminus = np.zeros((2, 2), complex)
Aplus = Aminus.copy()
Dminus = 0j
Dplus = 0j
detfull = 0j
mixed = 0j
sourcecheck = 0
for q in range(32):
    alpha = 2 * np.pi * (q + 0.371) / 32
    nodes = 2 / h * np.tan((angles - alpha) / 2)
    km = np.array([[klines(nodes, x, y, -eta) for y in xy] for x in xy])
    kp = np.array([[klines(nodes, x, y, eta) for y in xy] for x in xy])
    kk = R + km - kp
    for i, x in enumerate(xy):
        for j, y in enumerate(xy):
            if not abs(kk[i, j] - kdirect(nodes, x, y)) < 2e-07:
                raise RuntimeError('original finite predicate failed at line 73')
            sourcecheck += 1
    Aminus += km / 32
    Aplus += kp / 32
    dm = np.linalg.det(R + km)
    dp = np.linalg.det(R - kp)
    df = np.linalg.det(kk)
    Dminus += dm / 32
    Dplus += dp / 32
    detfull += df / 32
    mixed += (df - dm - dp + np.linalg.det(R)) / 32
print('root quadrature errors', np.max(np.abs(Aminus - LM)), np.max(np.abs(Aplus - LP)), abs(Dminus - np.linalg.det(R + LM)), abs(Dplus - np.linalg.det(R - LP)))
if not np.max(np.abs(Aminus - LM)) < 2e-05:
    raise RuntimeError('original finite predicate failed at line 79')
if not np.max(np.abs(Aplus - LP)) < 2e-05:
    raise RuntimeError('original finite predicate failed at line 80')
if not abs(Dminus - np.linalg.det(R + LM)) < 2e-05:
    raise RuntimeError('original finite predicate failed at line 81')
if not abs(Dplus - np.linalg.det(R - LP)) < 2e-05:
    raise RuntimeError('original finite predicate failed at line 82')
if not abs(detfull - (np.linalg.det(R + LM) + np.linalg.det(R - LP) - np.linalg.det(R) + mixed)) < 4e-05:
    raise RuntimeError('original finite predicate failed at line 83')
print({'direct_residue_cases': cases + sourcecheck, 'root_quadrature_nodes': 32, 'same_side_k1_entries': 8, 'same_side_k2_minors': 2, 'full_k2_decomposition': 1})
