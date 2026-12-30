if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import random, mpmath as mp
mp.mp.dps = 65
random.seed(339200)
mx = mp.mpf(0)
count = 0
for N in [3, 5, 11, 21, 41]:
    for m in [1, 2, 3, 7, 11, 19]:
        for n in range(10):
            x = sorted((mp.mpf(random.uniform(-mp.pi, mp.pi)) for _ in range(N)))
            if n % 4 == 0:
                x[1] = x[0] + mp.mpf('1e-25')
            p = lambda k: sum((mp.e ** (1j * k * t) for t in x))
            radial = -(mp.mpf(m * m) / (2 * N)) * p(m) + 1j * m / (2 * N) * sum((mp.cot((a - b) / 2) * (mp.e ** (1j * m * a) - mp.e ** (1j * m * b)) for i, a in enumerate(x) for b in x[i + 1:]))
            radial = -(mp.mpf(m * m) / (2 * N)) * p(m) + mp.j * m / (2 * N) * sum((mp.cot((a - b) / 2) * (mp.e ** (mp.j * m * a) - mp.e ** (mp.j * m * b)) for i, a in enumerate(x) for b in x[i + 1:]))
            rhs = -mp.mpf(m) / (2 * N) * (N * p(m) + sum((p(a) * p(m - a) for a in range(1, m))))
            err = abs(radial - rhs)
            mx = max(mx, err)
            count += 1
if not mx < mp.mpf('1e-35'):
    raise RuntimeError(mx)
print('exact radial split-join numerical checks', count, 'PASS max residual', mp.nstr(mx, 10))
