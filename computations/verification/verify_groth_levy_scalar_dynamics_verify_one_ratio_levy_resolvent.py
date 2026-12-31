if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json, math, random
from fractions import Fraction as F
import numpy as np
from scipy.integrate import quad
from scipy.special import gammaln
rng = random.Random(310510)
counts = {}
worst = {}

def check(label, error, tolerance):
    if not error <= tolerance:
        raise AssertionError((label, error, tolerance))
    counts[label] = counts.get(label, 0) + 1
    worst[label] = max(worst.get(label, 0), float(error))
wrong = 0
for N in [3, 5, 41, 81, 1681, 68921]:
    for n in [1, 2, N // 2, N, 3 * N]:
        for M in [n + 1, n + min(N - 1, N // 2 + 1)]:
            if M + n < N + 1 or M - n >= N:
                continue
            p, q = (F(2 * n, N), F(2 * M, N))
            for c in [F(1, 100), F(1, 3), F(2), F(7), F(90)]:
                a, b = (c / (c + p), c / (c + q))
                got = (a + b - 2 * a * b) / (1 - a * b)
                expected = c * (p + q) / (c * (p + q) + p * q)
                check('exact_fraction', abs(got - expected), 0)
                wrong += int((a + b - a * b) / (1 - a * b) != expected)
for case in range(90):
    N = rng.choice([5, 41, 81, 1681])
    aa, bb = sorted([rng.uniform(0.1, 2), rng.uniform(0.1, 3)])
    c = 10 ** rng.uniform(-1.6, 0.6)
    omega = 2 * math.pi * c
    data = []
    for j in range(15):
        n = rng.randrange(1, 3 * N + 1)
        M = n + rng.randrange(1, N)
        if M + n < N + 1:
            M = n + N - 1
        if M + n < N + 1:
            continue
        p, q = (2 * n / N, 2 * M / N)
        amp = rng.choice([-1, 1]) * 10 ** rng.uniform(-2, 2)
        w = amp * (math.exp(-p * aa - q * bb) - math.exp(-q * aa - p * bb))
        alpha, beta = (c / (c + p), c / (c + q))
        lam = 2 * math.pi * p * q / (p + q)
        data.append((w, lam, alpha, beta))
    direct = sum((w * omega / (omega + lam) for w, lam, *_ in data))
    numeric_quad = quad(lambda u: sum((w * math.exp(-u * (1 + lam / omega)) for w, lam, *_ in data)), 0, np.inf, epsabs=5e-11)[0]
    check('whole_signed_time_quadrature', abs(direct - numeric_quad), 2e-08)
    geom = 0.0
    state = np.array([alpha * beta for _, _, alpha, beta in data])
    pref = np.array([w * (alpha + beta - 2 * alpha * beta) for w, _, alpha, beta in data])
    terms = np.ones(len(data))
    for j in range(2000):
        geom += float(pref @ terms)
        terms *= state
        if np.max(np.abs(terms)) < 1e-14:
            break
    check('whole_signed_shift_resolvent', abs(direct - geom), 2e-09)
for j in [3, 4, 5, 8, 15, 32, 100]:
    for c in [0.07, 0.4, 1, 7, 30]:
        val = quad(lambda u: math.exp((j - 3) * math.log(u) - u - gammaln(j)) if u > 0 else 0.0, 0, np.inf, epsabs=3e-11)[0] * c * c
        expected = c * c / ((j - 1) * (j - 2))
        check('gamma_negative_moment', abs(val - expected), max(3e-08, expected * 2e-09))
for p in [F(1, 1000), F(1, 9), F(1), F(8), F(100)]:
    for c in [F(1, 10), F(1), F(5), F(200)]:
        a = c / (c + p)
        check('seam_multiplier', abs((a + 1 - 2 * a) / (1 - a) - 1), 0)
        for K in [1, 2, 9, 257]:
            check('seam_partial_telescope', abs(sum((a ** j * (1 - a) for j in range(K))) + a ** K - 1), 0)
for case in range(96):
    N = rng.choice([3, 5, 7, 13])
    h = 10 ** rng.uniform(-0.45, 1.3)
    D = 10 ** rng.uniform(-0.4, 0.4)
    phases = np.array([rng.uniform(-math.pi, math.pi) for _ in range(N)])
    if case % 7 == 0:
        phases[1] = phases[0]
    lam = np.exp(1j * phases)
    rr = math.exp(-h / N)
    z = rr * lam
    parts = (1 + z) / (1 - z)
    der = -2 * z / (N * (1 - z) ** 2)
    w = np.array([rng.expovariate(1) for _ in range(N)])
    w /= sum(w)
    H = np.dot(w, parts)
    Hp = np.dot(w, der)
    b = float(H.real)
    R = float(np.mean(parts.real))
    d = float(Hp.real)
    y = float(Hp.imag)

    def delta(th):
        return 2 * (y * math.sin(th) * math.cos(th) + d * math.cos(th) ** 2) / b

    def sq(th):
        co = math.cos(th)
        return b * (delta(th) / co) ** 2
    exact = 2 * math.pi * abs(Hp) ** 2 / b
    measured = quad(sq, -math.pi / 2, math.pi / 2, epsabs=2e-10)[0]
    check('finite_density_square', abs(exact - measured), max(2e-08, exact * 1e-09))
    check('per_label_derivative', max(0.0, abs(Hp) - b / h), 1e-10)

    def remainder(th):
        co = math.cos(th)
        dz = delta(th)
        if R + dz < -1e-10:
            raise AssertionError(('positive density', R, dz))
        return math.exp(-D * R) * (math.expm1(-D * dz) + D * dz) * b / (co * co)
    measured_r = quad(remainder, -math.pi / 2, math.pi / 2, epsabs=2e-10)[0]
    upper = math.pi * D * D * b / h ** 2
    check('convex_jump_lower', max(0.0, -measured_r), 1e-10)
    check('convex_jump_upper', max(0.0, measured_r - upper), max(1e-10, upper * 1e-10))
    t = 10 ** rng.uniform(-1, 2)
    e = quad(lambda s: math.pi * D * D / (h + 2 * math.pi * (t - s)) ** 2, 0, t, epsabs=1e-09)[0]
    expected = D * D / 2 * (1 / h - 1 / (h + 2 * math.pi * t))
    check('entropy_characteristic', abs(e - expected), max(2e-08, expected * 1e-08))
print(json.dumps({'status': 'PASS', 'counts': counts, 'worst_error': worst, 'wrong_fraction_controls_rejected': wrong}, sort_keys=True))
