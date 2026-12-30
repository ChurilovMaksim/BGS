if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Exact polynomial-remainder validation of the low-charge interpolation shoulder."""
import sympy as sp, json
z = sp.symbols('z')
cases = 0
for N in [3, 5, 7]:
    nodes = []
    for i in range(N):
        x = sp.Rational(i + 1, N + 1)
        nodes.append((1 - x * x + 2 * sp.I * x) / (1 + x * x))
    for support in [nodes, [sp.conjugate(x) for x in nodes]]:
        P = sp.Poly(sp.prod((z - x for x in support)), z, extension=sp.I)
        a = P.all_coeffs()
        h = [sp.S(1)]
        for r in range(1, 5):
            h.append(sp.simplify(-sum((a[d] * h[r - d] for d in range(1, min(N, r) + 1)))))
        for u in range(5):
            rem = sp.rem(sp.Poly(z ** (N + u), z, extension=sp.I), P).as_expr()
            for j in range(N):
                d = N + u - j
                expected = -sum(((a[d - r] if d - r <= N else 0) * h[r] for r in range(u + 1)))
                if not sp.simplify(rem.coeff(z, j) - expected) == 0:
                    raise RuntimeError('original finite predicate failed at line 19')
                cases += 1
print(json.dumps({'scope': 'exact rational circle supports (synthetic), positive and inverted interpolation remainders only', 'exact_low_charge_coefficient_cases': cases}, indent=2))
