#!/usr/bin/env python3
"""Replay the bare N=41 coordinate-erasure depth-doubling residue.

Exact arithmetic over F_83.  Coverage: all 41 ports, clocks 52--71,
both embeddings zeta_41 -> 3^(+/-1), and direct compression cross-checks
at the first/canonical-entry/last clocks for one port.  This verifies
nonvanishing of the bare scalar certificate, not a sign at physical
coupling or an asymptotic statement.
"""

P, N, END = 83, 41, 71
ROOT, SQRT_N = 3, 37
EXPECTED_CLOCKS = (
    55, 18, 41, 69, 58, 66, 32, 60, 16, 67, 17, 16, 51, 4, 64, 15, 66, 26, 19, 43
)


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def inv(a):
    return pow(a % P, -1, P)


def bare(sign):
    inv_eight = pow(8, -1, N)
    return [
        [
            inv(SQRT_N)
            * pow(ROOT, (sign * inv_eight * (2 * x * y - 3 * x * x - 3 * y * y)) % N, P)
            % P
            for y in range(N)
        ]
        for x in range(N)
    ]


def powers(a):
    d = len(a)
    out = [[int(i == j) for j in range(d)] for i in range(d)]
    cols = list(zip(*a))
    for _ in range(END):
        out = [[sum(x * y for x, y in zip(row, col)) % P for col in cols] for row in out]
        yield out


def data(sign):
    mat = bare(sign)
    diag = [[1] * (END + 1) for _ in range(N)]
    trace = [N] + [0] * END
    for m, mat_m in enumerate(powers(mat), 1):
        for j in range(N):
            diag[j][m] = mat_m[j][j]
        trace[m] = sum(diag[j][m] for j in range(N)) % P

    cut_trace = [[N - 1] + [0] * END for _ in range(N)]
    for j in range(N):
        # q_m = m [z^m] log G_j from G_j log(G_j)' = G_j'.
        q = [0] * (END + 1)
        for m in range(1, END + 1):
            q[m] = (m * diag[j][m] - sum(q[d] * diag[j][m - d] for d in range(1, m))) % P
            cut_trace[j][m] = (trace[m] - q[m]) % P

    port = 13
    cut = [[mat[x][y] for y in range(N) if y != port] for x in range(N) if x != port]
    for m, cut_m in enumerate(powers(cut), 1):
        if m in (1, 52, END):
            require(sum(cut_m[j][j] for j in range(N - 1)) % P == cut_trace[port][m],
                    f"direct compression embedding {sign} clock {m}")
    return trace, cut_trace


def main():
    require(pow(ROOT, N, P) == 1 and ROOT != 1 and SQRT_N**2 % P == N, "field embedding")
    t, c = data(1)
    tb, cb = data(-1)
    clock_rows = []
    total = 0
    for m in range((5 * N + 3) // 4, (7 * N) // 4 + 1):
        # w(m/N) = 16(1 - 4*abs(m/N-3/2))^2 on the canonical band.
        weight = 16 * (1 - 2 * inv(N) * abs(2 * m - 3 * N)) ** 2 % P
        raw = sum(c[j][m] * (tb[m] - cb[j][m]) + cb[j][m] * (t[m] - c[j][m])
                  for j in range(N))
        normalized = raw * inv(N) ** 3 % P
        clock_rows.append(normalized)
        total = (total + weight * normalized) % P
    require(tuple(clock_rows) == EXPECTED_CLOCKS, "normalized clock residues")
    require(total == 66, "total weighted doubling derivative residue")
    print("BGS native erasure doubling N=41: 41 ports, clocks 52..71, F_83")
    print("normalized clock residues:", ",".join(map(str, clock_rows)))
    print("weighted bare residue:", total)


if __name__ == "__main__":
    main()
