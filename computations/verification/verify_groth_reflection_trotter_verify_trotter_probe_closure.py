"""High precision finite probe-algebra closure only; no asymptotic or BGS claim."""
if not __debug__:
    raise RuntimeError('Assertions required')
import json, random
import mpmath as mp
mp.mp.dps = 120
rng = random.Random(310126)
maxerr = {}
count = {}

def ck(name, a, b, tol=mp.mpf('1e-70')):
    err = abs(a - b) / (1 + abs(a) + abs(b))
    maxerr[name] = max(maxerr.get(name, mp.mpf(0)), err)
    count[name] = count.get(name, 0) + 1
    if not err < tol:
        raise RuntimeError((name, err))
for N in [3, 5, 17]:
    c = mp.pi / N

    def k(t):
        return c * mp.cot(c * t)
    for trial in range(3):
        xs = sorted((mp.mpf(str(rng.random())) * N for _ in range(N)))

        def q(z):
            return sum((k(z - x) for x in xs))

        def qk(z, j):
            return sum((mp.diff(k, z - x, j) for x in xs))
        z = mp.mpc('.3', '.7')
        probes = [(z, mp.mpc('-.6', '1.3')), (z, mp.conj(z)), (z, z + mp.mpf('1e-12')), (mp.mpc('1.2', '-.45'), mp.mpc('.8', '1.4'))]

        def A(z, w):
            return k(w - z) * (q(z) - q(w)) - N * c * c
        for z1, w1 in probes:
            ck('cot_divided_difference', A(z1, w1), sum((k(z1 - x) * k(w1 - x) for x in xs)))
            for r in range(3):
                for s in range(3):
                    exact = sum((mp.diff(k, z1 - x, r + 1) * mp.diff(k, w1 - x, s + 1) for x in xs))
                    deriv = mp.diff(A, (z1, w1), (r + 1, s + 1))
                    ck('mixed_gamma_jet', exact, deriv, tol=mp.mpf('1e-55'))
        for z1 in [z, mp.conj(z)]:
            ck('coincident_A', sum((k(z1 - x) ** 2 for x in xs)), -qk(z1, 1) - N * c * c)
            ck('coincident_gamma', sum((mp.diff(k, z1 - x) ** 2 for x in xs)), -qk(z1, 3) / 6 - 2 * c * c * qk(z1, 1) / 3)
            for r in range(3):
                grad = [-mp.diff(k, z1 - x, r + 1) for x in xs]
                hess = [mp.diff(k, z1 - x, r + 2) for x in xs]
                actual = sum(hess) / 2 + sum((k(xs[i] - xs[j]) * (grad[i] - grad[j]) for i in range(N) for j in range(i + 1, N)))
                expected = -mp.diff(lambda z: q(z) * qk(z, 1), z1, r)
                ck('burgers_jet', actual, expected)
        ww = [mp.mpc('.25', '.31'), mp.mpc('.25', '-.31'), mp.mpc('.25', '1.1'), mp.mpc('.25', '-1.1')]
        sig = [1, 1, -1, -1]
        grad = [-sum((s * k(w - x) for s, w in zip(sig, ww))) for x in xs]
        diag = [sum((s * mp.diff(k, w - x) for s, w in zip(sig, ww))) for x in xs]
        actual = sum((diag[i] + grad[i] ** 2 for i in range(N))) / 2 + sum((k(xs[i] - xs[j]) * (grad[i] - grad[j]) for i in range(N) for j in range(i + 1, N)))
        dual = -sum((s * (s * qk(w, 1) + q(w) ** 2) for s, w in zip(sig, ww))) / 2 + sum((k(ww[i] - ww[j]) * sig[i] * sig[j] * (q(ww[j]) - q(ww[i])) for i in range(4) for j in range(i + 1, 4)))
        ck('product_generator_dual', actual, dual)
        for z1 in [z, mp.conj(z), ww[0]]:
            direct = sum((grad[i] * -mp.diff(k, z1 - xs[i]) for i in range(N)))
            terms = []
            for s, w in zip(sig, ww):
                terms.append(s * (-qk(w, 2) / 2 if z1 == w else mp.diff(lambda t: A(w, t), z1)))
            ck('product_gamma_jet', direct, sum(terms))
N = 7
c = mp.pi / N
xs = [mp.mpf(i) / 3 for i in range(7)]
z = mp.mpc('.2', '.5')
w = mp.mpc('.1', '-.8')
k = lambda t: c * mp.cot(c * t)
q = lambda z: sum((k(z - x) for x in xs))
expected = sum((k(z - x) * k(w - x) for x in xs))
if not abs(expected - (k(z - w) * (q(z) - q(w)) - N * c * c)) > mp.mpf('.1'):
    raise RuntimeError('original finite predicate failed at line 56')
if not abs(expected - k(w - z) * (q(z) - q(w))) > mp.mpf('.1'):
    raise RuntimeError('original finite predicate failed at line 57')
print(json.dumps({'scope': '120-digit finite cot covariance jet identities and exact generator product closure; no asymptotic or native result', 'cases': count, 'max_relative_errors': {k: str(v) for k, v in maxerr.items()}, 'adverse_sign_and_constant_rejected': 2}, indent=2, sort_keys=True))
