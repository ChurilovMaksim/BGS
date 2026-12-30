if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np
rng = np.random.default_rng(20261230)
cases = 0
worst = 0
mob = 0
for n in [2, 3, 7, 13, 31]:
    for _ in range(40):
        A = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        A /= np.linalg.norm(A, 2)
        E = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) * 0.002 / n
        er = np.linalg.svd(E, compute_uv=False).sum()
        diff = abs(np.linalg.det(A + E) - np.linalg.det(A))
        if not diff <= np.expm1(er) + 1e-12:
            raise RuntimeError('original finite predicate failed at line 8')
        worst = max(worst, diff / np.expm1(er))
        cases += 1
for n in [11, 23, 41, 97]:
    h = 2 * np.pi / n
    for u in [-0.7, 0, 1.3]:
        for b in [-0.8, -0.4, 0, 0.4, 0.8]:
            eta = 0.8
            w = u + 1j * (eta if b >= 0 else -eta)
            z = u + 1j * b
            q = lambda v: (2j + h * v) / (2j - h * v)
            zq = q(z)
            wq = q(w)
            scalar = (h * z - 2j) / (h * w - 2j)
            theta = rng.uniform(-np.pi, np.pi)
            alpha = np.linspace(0, 2 * np.pi, 32000, endpoint=False)
            f = scalar * (1 - zq * np.exp(1j * (theta - alpha))) / (1 - wq * np.exp(1j * (theta - alpha)))
            if not np.max(np.abs(f)) <= 1 + 1e-12:
                raise RuntimeError('original finite predicate failed at line 19')
            derivative = np.abs(scalar) * abs(wq - zq) / np.abs(1 - wq * np.exp(1j * (theta - alpha))) ** 2
            exact = np.abs(scalar) * abs(wq - zq) / abs(1 - abs(wq) ** 2)
            if not abs(derivative.mean() - exact) < 1e-09:
                raise RuntimeError('original finite predicate failed at line 22')
            mob += 1
print({'determinant_contraction_cases': cases, 'max_bound_ratio': worst, 'safe_scalar_derivative_cases': mob})
