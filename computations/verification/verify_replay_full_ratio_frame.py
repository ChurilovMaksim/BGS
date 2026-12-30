if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np, itertools, json
from pathlib import Path
rng = np.random.default_rng(945)
results = []
for N, p in [(5, 2), (7, 2), (7, 3), (9, 3)]:
    L = (N - 1) // 2
    sea = np.arange(N)
    q = np.arange(-180, 181)
    up = q >= N
    for shifted in [False, True]:
        H = np.linspace(1.7, 2.1, p)
        h = np.linspace(0.45, 0.75, p)
        shifts = np.linspace(-0.015, 0.02, p) if shifted else np.zeros(p)
        A = np.exp((-H + 1j * shifts) / N)
        C = np.exp((-h + 1j * shifts) / N)
        cand = np.r_[C, 1 / np.conj(C)]
        K = lambda ids: sorted(((i + p) % (2 * p) for i in ids))
        a = (H - h) / 2
        theta = 2 * np.pi * (np.arange(N) + rng.uniform(-0.35, 0.35, N)) / N
        roots = np.exp(1j * theta)
        CI = np.linalg.solve(roots[:, None] ** sea[None, :], roots[:, None] ** q[None, :])
        t = 0.6 / N
        E = CI * np.exp(-t * ((q[None, :] - L) ** 2 - (sea[:, None] - L) ** 2) / (2 * N))
        v = np.array([np.prod(1 - C / A[i]) / np.prod(1 - np.delete(A, i) / A[i]) * np.prod((1 - np.conj(C) * A[i]) / (1 - np.conj(A) * A[i])) for i in range(p)])
        V = v[:, None] * A[:, None] ** (-sea[None, :])
        J = np.eye(N)[::-1]
        M0 = 8192
        z0 = np.exp(2j * np.pi * np.arange(M0) / M0)
        phi = np.prod(abs((1 - z0[:, None] * C) / (1 - z0[:, None] * A)) ** 2, axis=1)
        phifft = np.fft.fft(phi) / M0

        def phihat(m):
            m = np.asarray(m)
            pos = np.sum(v[:, None] * A[:, None] ** abs(m).ravel()[None, :], axis=0).reshape(m.shape)
            return np.where(m == 0, phifft[0], np.where(m > 0, pos, np.conj(pos)))
        if not np.max(abs(phihat(np.arange(-100, 101)) - phifft[np.arange(-100, 101) % M0])) < 1e-10:
            raise RuntimeError('original finite predicate failed at line 26')
        Theta = phihat(sea[:, None] - sea[None, :])
        R = cand[:, None] ** (-sea[None, :])
        B = A[None, :] ** N * cand[:, None] ** (1 - N) / (A[None, :] - cand[:, None])
        Bm = -cand[:, None] * np.conj(A)[None, :] ** N / (1 - cand[:, None] * np.conj(A)[None, :])
        T = np.c_[B, Bm]
        frame_err = np.max(abs(R @ Theta - T @ np.r_[V, np.conj(V) @ J]))
        if not frame_err < 2e-09:
            raise RuntimeError((N, p, shifted, frame_err))
        inds = list(itertools.combinations(range(2 * p), p))

        def sign(I):
            Ic = [j for j in range(2 * p) if j not in I]
            raw = [(j + p) % (2 * p) for j in Ic]
            parity = sum((i + 1 for i in I)) + p * (p + 1) // 2 + sum((raw[i] > raw[j] for i in range(p) for j in range(i + 1, p)))
            return (-1) ** parity
        constant = {I: np.exp(-2 * sum(a)) * np.linalg.det(Theta) / np.linalg.det(T) * sign(I) * np.prod(cand[[j for j in range(2 * p) if j not in I]] ** (1 - N)) * np.linalg.det(B[list(I)]) * np.conj(np.linalg.det(B[K([j for j in range(2 * p) if j not in I])])) for I in inds}

        def Uplus(z):
            return E[:, up] * z ** (q[None, up] - sea[:, None]) @ A[None, :] ** q[up, None]
        grid = np.exp(2j * np.pi * np.arange(128) / 128)
        errors = []
        eones = []
        zeroerr = []
        vals = []
        pred = []
        fvalues = {I: [] for I in inds}
        for z in grid:
            U = Uplus(z)
            M = E @ (phihat(q[:, None] - sea[None, :]) * z ** (q[:, None] - sea[None, :]))
            direct = np.exp(-2 * sum(a)) * np.linalg.det(M)
            x = V @ np.linalg.solve(Theta, U)
            y = np.conj(V) @ J @ np.linalg.solve(Theta, U)
            block = np.block([[np.eye(p) + x, np.conj(y)], [y, np.eye(p) + np.conj(x)]])
            direct2 = np.exp(-2 * sum(a)) * np.linalg.det(Theta) * np.linalg.det(block)
            errors.append(abs(direct - direct2))
            F = {I: np.linalg.det(B[list(I)] + R[list(I)] @ U) / np.linalg.det(B[list(I)]) for I in inds}
            for I in inds:
                fvalues[I].append(F[I])
            prediction = sum((constant[I] * F[I] * np.conj(F[tuple(K([j for j in range(2 * p) if j not in I]))]) for I in inds))
            pred.append(prediction)
            vals.append(direct)
            errors.append(abs(prediction - direct))
            for I in inds[::max(1, len(inds) // 4)]:
                cc = cand[list(I)]
                vi = np.array([np.prod(1 - cc / A[i]) / np.prod(1 - np.delete(A, i) / A[i]) for i in range(p)])
                m = q[:, None] - sea[None, :]
                positive = np.sum(vi[:, None] * A[:, None] ** np.maximum(m, 0).ravel()[None, :], axis=0).reshape(m.shape)
                coef = np.where(m == 0, 1, np.where(m > 0, positive, 0))
                one = np.linalg.det(E @ (coef * z ** m))
                eones.append(abs(one - F[I]))
        for z in grid[::8]:
            U0 = CI[:, up] * z ** (q[None, up] - sea[:, None]) @ A[None, :] ** q[up, None]
            F0 = {I: np.linalg.det(B[list(I)] + R[list(I)] @ U0) / np.linalg.det(B[list(I)]) for I in inds}
            direct0 = np.exp(-2 * sum(a)) * np.prod(abs((1 - C[:, None] * z * roots) / (1 - A[:, None] * z * roots)) ** 2)
            pred0 = sum((constant[I] * F0[I] * np.conj(F0[tuple(K([j for j in range(2 * p) if j not in I]))]) for I in inds))
            zeroerr.append(abs(pred0 - direct0))
        if not max(zeroerr) < 5e-08:
            raise RuntimeError('original finite predicate failed at line 75')
        if not max(errors) < 2e-09:
            raise RuntimeError((N, p, shifted, max(errors)))
        if not max(eones) < 2e-09:
            raise RuntimeError((N, p, shifted, max(eones)))
        delta = 0.1
        href = 1.0
        radius = np.exp(delta / N)
        ds = np.arange(1, 182 - N)

        def S(D):
            js = np.arange(max(0, N - D), N)
            return np.sum(E[js, js + D + 180])
        means = np.array([S(D) for D in ds])
        max_G = 0.0
        max_F = 0.0
        max_gauge_residual = -np.inf
        max_tail = 0.0
        max_tail_ratio = 0.0
        radial_check = 0.0
        for I in inds:
            sig = (sum((shifts[i % p] for i in I)) - sum(shifts)) / 2
            fg = []
            for z in radius * grid:
                f = np.linalg.det(B[list(I)] + R[list(I)] @ Uplus(z)) / np.linalg.det(B[list(I)])
                ch = 1 + 2 / N * np.sum(means * np.exp(-href * ds / N) * z ** ds)
                gf = np.exp(1j * sig * ch) * f
                max_G = max(max_G, abs(gf))
                max_F = max(max_F, abs(f))
                fg.append(gf)
                direct = np.prod([1 - c * z * roots for c in cand[list(I)]]) / np.prod([1 - aa * z * roots for aa in A])
                rawch = np.mean((1 + np.exp(-href / N) * z * roots) / (1 - np.exp(-href / N) * z * roots))
                max_gauge_residual = max(max_gauge_residual, np.log(abs(direct)) + 0.001 * rawch.real - sig * rawch.imag)
            fhat = np.fft.fft(np.array(fg)) / len(grid)
            fgu = []
            for z in grid:
                ch = 1 + 2 / N * np.sum(means * np.exp(-href * ds / N) * z ** ds)
                fgu.append(np.exp(1j * sig * ch) * np.linalg.det(B[list(I)] + R[list(I)] @ Uplus(z)) / np.linalg.det(B[list(I)]))
            fhat_u = np.fft.fft(np.array(fgu)) / len(grid)
            radial_check = max(radial_check, float(np.max(abs(fhat[:16] - fhat_u[:16] * radius ** np.arange(16)))))
            tail_start = 3 * N
            tail = float(np.sum(abs(fhat_u[tail_start:64]) ** 2))
            max_tail = max(max_tail, tail)
            max_tail_ratio = max(max_tail_ratio, tail / (radius ** (-2 * tail_start) * np.mean(abs(np.array(fg)) ** 2)))
        if not max_gauge_residual < 25:
            raise RuntimeError('original finite predicate failed at line 111')
        if not max_tail_ratio <= 1 + 1e-08:
            raise RuntimeError('original finite predicate failed at line 112')
        if not radial_check < 1e-07:
            raise RuntimeError('original finite predicate failed at line 113')
        results.append(dict(N=N, p=p, shifted=shifted, frame_error=float(frame_err), full_error=float(max(errors)), one_shore_error=float(max(eones)), zero_time_error=float(max(zeroerr)), radial_check=radial_check, high_tail_ratio=max_tail_ratio, max_gauged=float(max_G), max_ungauged=float(max_F), max_raw_bound_residual=float(max_gauge_residual), gauged_upper_grid_mass=max_tail, subset_count=len(inds)))
res = dict(status='PASS', cases=results)
print(json.dumps(res, indent=2))
