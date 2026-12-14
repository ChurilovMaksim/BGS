"""Independent D6/D8 check on actual small physical maps; numerical, not intervals.
Use python3 -OO <filename> and normal python3. Requires mpmath.
A uniform 4N-point quadrature gives an exact discrete analogue of the
signed-dual probe. No extrapolation in N or from discrete to continuous.
"""
from fractions import Fraction as F
import mpmath as mp

mp.mp.dps = 130
i, pi = mp.j, mp.pi
tau = mp.mpf("1e-80")
tol = mp.mpf("1e-110")


def check(condition, description):
    if not condition:
        raise ArithmeticError(description)


def e(s):
    return mp.exp(2 * pi * i * s)


def r(x):
    return (1 - mp.cos(14 * pi * x)) * (1 + mp.cos(2 * pi * x))


def unitary(n):
    # Exact ordinary midpoint action of A, with exp(i alpha)=(-3+4i)/5.
    a = mp.matrix(n)
    for j in range(n):
        q = mp.mpf(j) / n
        a[j, j] = (mp.cos(14 * pi * q) + r(q) / 10
                   + r(q) * mp.sin(2 * pi * q) / 100 - mp.mpf("0.1"))
        for l in (-1, 1):
            a[j, (j + l) % n] = (r(q + mp.mpf(l) / (2 * n) + mp.mpf("0.5"))
                                  * (-3 - 4 * i * l) / 1000)
    check(mp.norm(a-a.H) < tol, "Hermitian midpoint")
    mat = mp.matrix(n)
    for j in range(n):
        for k in range(n):
            lab = (-pow(8, -1, n) * (3*j*j-2*j*k+3*k*k)) % n
            mat[j, k] = e(mp.mpf(lab) / n) / mp.sqrt(n)
    u = mp.expm(i * tau * n * a) * mat
    check(mp.norm(u.H * u - mp.eye(n)) < tol, "unitary")
    check(mp.norm(u-mat) > tau, "literal effect visible")
    return u


def trace(a):
    return sum(a[j, j] for j in range(a.rows)) / a.rows


def probe(n):
    u = unitary(n)
    mlist = list(range((5*n+3)//4, (7*n)//4+1))
    q = 4*n
    seq = [4 - 16 * abs(F(m, n) - F(3, 2)) for m in mlist]
    check(all(v > 0 for v in seq), "positive-band clocks")
    check(len({m % q for m in mlist}) == len(mlist), "Bessel labels")
    a = {m: mp.mpf(v.numerator)/v.denominator for m, v in zip(mlist, seq)}
    powers = {m: u**m for m in mlist}
    z = {m: trace(powers[m]) for m in mlist}
    roots = [e(mp.mpf(j)/q) for j in range(q)]
    f = [sum(a[m]*z[m]*roots[l*m % q] for m in mlist) for l in range(q)]
    test = [mp.conj(x)/abs(x) if x else 0 for x in f]
    alpha = {m: a[m]*sum(test[l]*roots[l*m % q] for l in range(q))/q for m in mlist}
    b = sum((alpha[m]*powers[m] for m in mlist), mp.matrix(n))
    signal = sum(map(abs, f))/q
    energy = sum(a[m]**2*abs(z[m])**2 for m in mlist)
    inverse_sign = abs(signal - sum(a[m]*z[m]*sum(
        test[l]*roots[-l*m % q] for l in range(q))/q for m in mlist))
    err = max(abs(trace(b)-signal),
              abs(sum(abs(x)**2 for x in f)/q - energy))
    check(err < tol, "signed dual trace and sampling")
    check(inverse_sign > mp.mpf("1e-4"), "opposite sign not detectable")
    check(sum(abs(alpha[m]/a[m])**2 for m in mlist) <= 1+tol, "Bessel")
    bnorm = mp.sqrt(max(mp.eighe(b.H*b, eigvals_only=True)))
    check(bnorm <= 4+tol, "probe norm")
    # Orthogonal ordinary matrix-entry tests (equivalently scaled matrix units).
    for j in range(n):
        for k in range(n):
            check(abs(b[j,k])**2 <=
                  sum(a[m]**2*abs(powers[m][j,k])**2 for m in mlist)+tol,
                  "weighted contracted point energy")
    print(n, len(mlist), n*n, mp.nstr(signal, 12), mp.nstr(bnorm, 12),
          mp.nstr(err, 6), mp.nstr(inverse_sign, 6))


if __name__ == "__main__":
    for n in (5, 7, 9, 11, 13):
        probe(n)
