"""Finite exact kernels for reversible marked sine aperture transport.

Gaussian-rational matrix solves at interior disk parameters, independent
spectral sums, singular/inactive ports and noncommuting rotation mutants.
This tests finite formulas only, not a local law or the fixed native map.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
from sympy.polys.domains import QQ_I as K


def q(x=0, y=0):
    return K(x, y)


def cj(x):
    return q(x.x, -x.y)


def eye(n):
    return [[q(int(i == j)) for j in range(n)] for i in range(n)]


def adj(a):
    return [[cj(z) for z in col] for col in zip(*a)]


def mul(a, b):
    return [[sum((x * y for x, y in zip(row, col)), q())
             for col in zip(*b)] for row in a]


def add(a, b, sign=1):
    return [[x + sign*y for x, y in zip(row, col)] for row, col in zip(a, b)]


def scale(a, z):
    return [[z*x for x in row] for row in a]


def diag(zs):
    return [[z if i == j else q() for j in range(len(zs))]
            for i, z in enumerate(zs)]


def inv(a):
    n = len(a)
    aug = [row[:] + unit for row, unit in zip(a, eye(n))]
    for j in range(n):
        k = next(i for i in range(j, n) if aug[i][j] != q())
        aug[j], aug[k] = aug[k], aug[j]
        p = aug[j][j]
        aug[j] = [z/p for z in aug[j]]
        for k in range(n):
            if k != j:
                p = aug[k][j]
                aug[k] = [x-p*y for x, y in zip(aug[k], aug[j])]
    return [row[n:] for row in aug]


def unit(n, variant):
    """Deterministic rational complex Givens products."""
    u = eye(n)
    for k in range(n-1):
        a, b = (k, k+1) if variant%2 else (n-1-k, n-2-k)
        w = eye(n)
        c, s = (F(3, 5), F(4, 5)) if k%2 else (F(5, 13), F(12, 13))
        ph = [q(0, 1), q(F(3, 5), F(4, 5)), q(F(-5, 13), F(12, 13))][(k+variant)%3]
        w[a][a], w[b][b] = q(c), q(c)
        w[a][b], w[b][a] = -q(s)*cj(ph), q(s)*ph
        u = mul(u, w)
    p = [q(0, 1), q(-1), q(F(3, 5), F(4, 5)), q(0, -1), q(F(5, 13), F(-12, 13))]
    u = mul(u, diag([p[(j+variant)%len(p)] for j in range(n)]))
    assert mul(adj(u), u) == eye(n)
    return u


def compressed(u, e, z):
    return mul(adj(e), mul(inv(add(eye(len(u)), scale(adj(u), z), -1)), e))


def dilate(e, b):
    return add(eye(len(e)), mul(e, mul(add(b, eye(len(b)), -1), adj(e))))


def main():
    hits = wrong_order = wrong_phase = inverse_witnesses = hidden = 0
    zlist = [q(F(1, 2), F(-1, 4)), q(F(-12, 13)), q(F(1, 7), F(5, 6))]
    phases = [q(1), q(0, 1), q(F(3, 5), F(-4, 5)), q(F(-5, 13), F(12, 13)), q(-1)]
    for n in (2, 3, 5):
        for r in range(1, min(n, 3)+1):
            for variant in (0, 1):
                t = unit(n, 2) if variant else eye(n)
                f = unit(n, 1) if variant else eye(n)
                e = [row[:r] for row in f]
                lam = phases[:n] if variant else [phases[min(i, n-2)] for i in range(n)]
                u = mul(t, mul(diag(lam), adj(t)))
                b = unit(r, variant+1)
                v = mul(dilate(e, b), u)
                assert mul(dilate(e, adj(b)), v) == u
                er = mul(adj(t), e)
                residues = [mul(adj([row]), [row]) for row in er]
                mass = scale(eye(r), q(0))
                for w in residues:
                    mass = add(mass, w)
                    if w == scale(eye(r), q(0)):
                        hidden += 1
                assert mass == eye(r)
                for z in zlist:
                    g = compressed(u, e, z)
                    s = add(eye(r), inv(g), -1)
                    summed = scale(eye(r), q(0))
                    for phase, w in zip(lam, residues):
                        summed = add(summed, scale(w, (phase+z)/(phase-z)))
                    h = add(scale(g, q(2)), eye(r), -1)
                    assert summed == h
                    # Positive real part independently from a resolvent Gram.
                    a = mul(inv(add(eye(n), scale(adj(u), z), -1)), e)
                    assert add(h, adj(h)) == scale(mul(adj(a), a), q(2)*(q(1)-z*cj(z)))
                    gv = compressed(v, e, z)
                    sv = add(eye(r), inv(gv), -1)
                    assert sv == mul(s, adj(b))
                    assert mul(sv, b) == s
                    assert gv == inv(add(eye(r), mul(s, adj(b)), -1))
                    wrong_order += int(sv != mul(adj(b), s))
                    wrong_phase += int(sv != mul(s, b))
                    inverse_witnesses += int(gv != g)
                    hits += 1
    assert min(wrong_order, wrong_phase, inverse_witnesses, hidden) > 0
    pos = 0
    for a in range(6):
        for b in range(1, 8):
            for y in range(-12, 13):
                if abs(y) >= b:
                    value = q(a, y)/(q(a+b, y))
                    assert 4 * value.x >= 1  # exact in both Python and FLINT rational domains
                    assert q(4)*(q(a*a+y*y+a*b))-q((a+b)**2+y*y) == q(3*a*a+2*a*b+3*y*y-b*b)
                    pos += 1
    print(f"PASS: {hits} exact Gaussian-rational Schur/resolvent/spectral/Gram checks, "
          f"{wrong_order} wrong-order and {wrong_phase} missing-conjugate witnesses, "
          f"{hidden} inactive label residues, {inverse_witnesses} nontrivial inverse rotations; "
          f"{pos} positive Herglotz-tail controls. No asymptotic or native claim tested.")


if __name__ == "__main__":
    main()
