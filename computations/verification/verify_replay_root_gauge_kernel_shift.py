if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np, math
s = 0.45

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
checks = 0
worst = 0
for L in [10.0, 20.0, 40.0, 80.0, 160.0, 320.0]:
    for near in [np.array([-1.9, -0.2, 1.3]), np.array([-0.8, 0.1, 0.7, 1.8])]:
        for far in [np.array([L + 3, L + 8, -L - 4]), np.array([L + 3, L + 8, L + 4, -L - 9])]:
            full = np.r_[near, far]
            Y = np.sum(far / (1 + far * far))
            u = s * Y
            for x in [-0.5, 0.1]:
                for y in [-0.3, 0.3]:
                    k0 = kdirect(full, x, y)
                    k1 = np.exp(-Y * (x - y)) * kdirect(near, x + u, y + u)
                    budget = np.sum(1 / (far * far))
                    err = abs(k0 - k1)
                    worst = max(worst, err / budget)
                    if not err <= 3 * budget + 1e-10:
                        raise RuntimeError((err, budget))
                    checks += 1
print({'kernel_gauge_clip_cases': checks, 'max_error_over_far_a_minus2': worst})
