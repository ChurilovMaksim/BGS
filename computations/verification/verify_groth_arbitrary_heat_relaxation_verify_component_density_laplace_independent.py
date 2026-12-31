if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np, json
rng = np.random.default_rng(20261231)
count = 0
worst = 0
worstwrong = 0
wrong = 0
bound = 0
cr = 0
deriv = 0
grid = 8192
for N in (3, 7, 17, 31):
    for H in (1.0, 1.5, float(N) / 2, float(N)):
        for layout in range(5):
            th = rng.uniform(-np.pi, np.pi, N)
            if layout == 1:
                th[:N // 2] = 0
            if layout == 2:
                th[:] = 0
            if layout == 3:
                th = np.arange(N) * 2 * np.pi / N
            if layout == 4:
                th = np.linspace(-0.01, 0.01, N)
            x = np.arange(grid) * 2 * np.pi / grid
            z = np.exp(-H / N + 1j * (th[None, :] + x[:, None]))
            C = ((1 + z) / (1 - z)).mean(1)
            CH = (-2 * z / (1 - z) ** 2 / N).mean(1)
            Cx = (2j * z / (1 - z) ** 2 * 2 * np.pi / N).mean(1)
            X = C.real
            Y = C.imag
            XH = CH.real
            Xx = Cx.real
            cr = max(cr, np.max(abs(Cx.imag + 2 * np.pi * XH)))
            deriv = max(deriv, np.max(abs(XH) * H / X))
            if not abs(X.mean() - 1) < 1e-10:
                raise RuntimeError('original finite predicate failed at line 15')
            for D in (0.1, 0.7, 2.0, 9.0):
                E = np.exp(-D * X)
                orig = np.mean(D / (4 * np.pi) * Y * E * Xx)
                correct = -0.5 * np.mean(E * XH)
                false = -correct
                err = abs(orig - correct)
                worst = max(worst, err)
                wrong += abs(orig - false) > 1e-07
                worstwrong = max(worstwrong, abs(orig - false))
                count += 1
                grad2 = np.sum((2j * z / (1 - z) ** 2).real ** 2, axis=1) / N ** 4
                chain = -D * 0.5 * np.mean(E * X * XH) + orig + 0.5 * D * D * np.mean(E * grad2)
                cap = 0.5 * D * (2 / D) ** 2 * np.exp(-2) + 0.5 * D ** (-1) * np.exp(-1) + 8 * D * np.exp(-1) / H ** 2
                if not abs(chain) * H <= cap + 1e-10:
                    raise RuntimeError((N, H, D, chain, cap))
                bound = max(bound, abs(chain) * H / cap)
if not (worst < 1e-09 and cr < 1e-09 and (deriv < 1 + 1e-10) and (wrong > 100)):
    raise RuntimeError('original finite predicate failed at line 25')
print(json.dumps(dict(cases=count, max_correct_integration_error=worst, max_wrong_sign_error=worstwrong, wrong_sign_rejections=int(wrong), cr_max_error=cr, max_H_abs_derivative_over_X=deriv, scaled_generator_bound_ratio=bound), indent=2))
