if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json
import numpy as np
rng = np.random.default_rng(312029)
err = 0.0
cases = 0
for n in (1, 2, 5, 11, 23):
    for lam in (0.03125, 0.1, 0.4, 1.0, 1.7, 4.0, 17.0):
        for s in (0.05, 0.7, 3.0, 91.0):
            x = rng.normal(size=n)
            x[:n // 2] = 0
            L = 1.2
            xs = x[(x >= -L) & (x <= L)]
            ys = (lam * x)[(lam * x >= -lam * L) & (lam * x <= lam * L)]
            if not np.array_equal(lam * xs, ys):
                raise RuntimeError('original finite predicate failed at line 11')
            r = len(xs)
            A = rng.normal(size=(r, r)) + 1j * rng.normal(size=(r, r))
            H = (A + A.conj().T) * np.sqrt(s) / 2
            B = lam * H
            z = np.linalg.eigvalsh(np.diag(xs) + H) * lam
            z2 = np.linalg.eigvalsh(np.diag(ys) + B)
            if r:
                err = max(err, float(np.max(abs(z - z2))))
            cases += 1
if not err < 1e-10:
    raise RuntimeError('original finite predicate failed at line 18')
w = np.array([0.3, 0.3, 0.2, 0.1, 0.1])
lam = np.array([0.0, 0.1, 0.4, 1.3, 4.0])
mean = float(w @ lam)
if not (mean < 1 and max(lam) > 1):
    raise RuntimeError('original finite predicate failed at line 21')
print(json.dumps(dict(scaling_cases=cases, eigenvalue_scaling_max_error=err, mixture_mean=mean, zero_density_weight=float(w[0]), large_density_max=float(max(lam))), indent=2))
