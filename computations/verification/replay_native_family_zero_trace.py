#!/usr/bin/env python3
"""High-precision finite zero-coupling check of the odd metaplectic trace.

Requires mpmath only when main() is called. The rational labels, their
winding vectors and all phase numerators are exact Python integers.
The final sums and matrix products are numerical checks, not enclosures.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from collections import Counter
import json


def roots(m):
    """Enumerate (L^m-I)^(-1) Z^2 / Z^2; coordinates are (x,y)/D."""
    a, b, c, d = 1, 0, 0, 1
    for _ in range(m):
        a, b, c, d = 3*a-4*c, 3*b-4*d, -2*a+3*c, -2*b+3*d
    a -= 1
    d -= 1
    D = b*c-a*d
    assert D > 0
    seen = {(0, 0)}
    work = [(0, 0)]
    freqs = Counter()
    for x, y in work:
        for i, j in ((-d, c), (b, -a)):
            w = ((x+i) % D, (y+j) % D)
            if w not in seen:
                seen.add(w)
                work.append(w)
        n, k = a*x+b*y, c*x+d*y
        assert n % D == k % D == 0
        n //= D
        k //= D
        # S_n=(p*n_q-q*n_p)/2 from Euler's identity; odd character separate.
        freqs[((y*n-x*k) % (2*D), (n*k) % 2)] += 1
    assert len(work) == D
    return D, freqs


def run(mp):
    def ei(x):
        return mp.exp(2j*mp.pi*x)
    data = [roots(m) for m in range(1, 7)]
    counts = [D for D, _ in data]
    assert counts == [4, 32, 196, 1152, 6724, 39200]
    err = mp.mpf(0)
    missing = inverted = cases = 0
    for N in (3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 25, 27):
        matrix = mp.matrix(N, N)
        zeta = ei(mp.mpf(3*N-1)/8)
        inv8 = pow(8, -1, N)
        phase = [ei(mp.mpf(k)/N)/mp.sqrt(N) for k in range(N)]
        for x in range(N):
            for y in range(N):
                matrix[x, y] = phase[-inv8*(3*x*x-2*x*y+3*y*y) % N]
        product = mp.eye(N)
        for m, (D, freq) in enumerate(data, 1):
            product = product*matrix
            target = sum(product[i, i] for i in range(N))
            plain = corr = 0
            for (u, parity), mult in freq.items():
                term = mult*ei(mp.mpf((N*u) % (2*D))/(2*D))
                plain += term
                corr += (-1)**parity*term
            raw = corr/mp.sqrt(D)
            err = max(err, abs(target-zeta**m*raw))
            missing += int(abs(target-zeta**m*plain/mp.sqrt(D)) > mp.mpf("1e-50"))
            inverted += int(abs(target-zeta**(-m)*raw) > mp.mpf("1e-50"))
            cases += 1
    assert (cases, missing, inverted) == (72, 36, 18)
    assert err < mp.mpf("1e-70")
    return {"working_digits": mp.mp.dps, "cases": cases, "root_counts": counts,
            "missing_character_rejected": missing, "inverse_zeta_rejected": inverted,
            "max_absolute_error": mp.nstr(err, 10), "checked_error_lt": "1e-70"}


def main():
    import mpmath as mp
    with mp.workdps(85):
        result = run(mp)
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
