"""Exact integer checks for the open derivative, clock sieve and cell quadrature.

These are finite algebra and arithmetic checks, not a proof of the analytic
estimates or evidence of any fixed-strength asymptotic.  No assertion
statements, floating point, numerical roots or external dependencies.
"""


def require(test, label):
    if not test:
        raise ArithmeticError(label)


# Gaussian integer arithmetic.
zero, one = (0, 0), (1, 0)


def scale(k, x):
    return k * x[0], k * x[1]


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def sub(x, y):
    return x[0] - y[0], x[1] - y[1]


def mul(x, y):
    a, b = x
    c, d = y
    return a*c - b*d, a*d + b*c


def total(seq):
    a = b = 0
    for x, y in seq:
        a += x
        b += y
    return a, b


def div(x, k):
    require(x[0] % k == x[1] % k == 0, "integer scaling")
    return x[0] // k, x[1] // k


def prod(a, b, m):
    return total(mul(a[i], b[m-i]) for i in range(max(0, m+1-len(b)), min(m+1, len(a))))


def spectral_checks(roots):
    # lambda_j = roots[j]/65; substitute z=65*N*x throughout.
    N = len(roots)
    require(all(x*x + y*y == 65**2 for x, y in roots), "unit modulus")
    Q = [one]
    for v in roots:
        Q = [sub(x, mul(scale(N, v), y))
             for x, y in zip(Q + [zero], [zero] + Q)]
    D = [div(scale(N-k, x), N) for k, x in enumerate(Q)]
    # Nonzero eigenvalues of (I-vv*)U are those of the compression.
    # Here v is the flat state in the diagonal basis. Update powers
    # directly: each row is scaled, then the common rank-one term removed.
    C = [[one if i == j else zero for j in range(N)] for i in range(N)]
    B, Z, NL = [zero], [one], [zero]
    powers = [one] * N
    for m in range(1, 4*N+1):
        scaled = [[mul(v, x) for x in row] for row, v in zip(C, roots)]
        columns = [total(col) for col in zip(*scaled)]
        C = [[sub(scale(N, x), y) for x, y in zip(row, columns)] for row in scaled]
        NL.append(total(C[j][j] for j in range(N)))
        powers = [scale(N, mul(x, v)) for x, v in zip(powers, roots)]
        Z.append(div(total(powers), N))
        d, q = (D[m], Q[m]) if m <= N else (zero, zero)
        require(prod(Q, Z, m) == d, ("cofactor", N, m))
        require(prod(D, NL, m) == scale(-m, d), ("open trace", N, m))
        B.append(sub(Z[m], prod(Z, B, m)))
        require(prod(D, B, m) == sub(d, q), ("Schur quotient", N, m))
        require(prod(Z, NL, m) == sub(scale(N, sub(prod(Z, Z, m), Z[m])), scale(m, Z[m])),
                ("angular derivative of Z", N, m))
        require(scale(N-m, B[m]) == sub(NL[m], prod(B, NL, m)),
                ("Schur differential", N, m))
    h = N // 3
    if h:
        # Numerators with common denominator h in 2F_{2h}−F_h.
        weights = [max(0, 2*h-m)-max(0, h-m) for m in range(4*N+1)]
        B0 = [scale(w, b) for w, b in zip(weights, B)]
        for m, k in enumerate(weights):
            require(0 <= k <= h and (k == 0 or 3*(N-m) >= N), "frequency gap")
            if m <= h:
                require(k == h and prod(Z, B0, m) == scale(h, Z[m] if m else zero),
                        ("low projection", m))
    return 4*N


roots = [(65, 0), (0, 65), (-65, 0), (0, -65), (39, 52), (39, -52),
         (25, 60), (25, -60), (-39, 52), (-39, -52), (-25, 60), (-25, -60)]
checks = 0
for N in range(2, 17):
    checks += spectral_checks([roots[0]] * N)
    checks += spectral_checks([roots[j % len(roots)] for j in range(N)])
    checks += spectral_checks([roots[(j*j + 3*N) % len(roots)] for j in range(N)])

# Two-clock motifs, including every odd size N=2q+1 in the tested range.
# omega^3 = -1, |1+omega|^2 = 3.  At m=q, the normalized leading
# critical power has squared modulus tending to 3*(1/2)^4 = 3/16.
for q in range(4, 501):
    for N in (2*q, 2*q+1):
        require([j for j in range(1, 5) if 5*N < 4*j*q < 7*N] == [3], "plateau motif")
        if N % 2:
            require(16 * 3 * q*q * (N-q)**2 == 3*(N*N-1)**2, "odd leading term")
        else:
            require(16 * 3 * q*q * (N-q)**2 == 3*N**4, "even leading term")

# Cell identities using half-open intervals on an integer grid; all
# endpoints, duplicates and periodic seams are included.
cells = 0
M = 7
for N in range(2, 14):
    for points in ([0]*N, [M*j for j in range(N)],
                   [(3*j*j + 2*j + 1) % (N*M) for j in range(N)]):
        def count(u, t):
            return sum((x-u) % (N*M) < t for x in points)

        for u in range(N*M):
            first = [(x-u) % (N*M) for x in points if (x-u) % (N*M) < M]
            a = first[0] if len(first) == 1 else 0
            for j in range(-(N//2), N-N//2):
                start = u + M*j
                F = [(v+M*j)**3 for v in range(M+1)]
                delta = [count(start, t) - int(a < t) for t in range(M+1)]
                for t in range(M+1):
                    require(count(start+M, t) - count(start, t)
                            == count(start+t, M) - count(start, M), "sliding interval")
                lhs = sum(F[(x-start) % (N*M)] for x in points if (x-start) % (N*M) < M) - F[a]
                rhs = F[M]*delta[M] - sum((F[t+1]-F[t])*delta[t+1] for t in range(M))
                require(lhs == rhs, "discrete Stieltjes quadrature")
                cells += 1
print(f"PASS gaussian_clock_checks={checks} motif_sizes={2*(501-4)} cell_quadratures={cells}")
