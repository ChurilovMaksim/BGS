#!/usr/bin/env python3
"""Finite monitored first-return checks; no asymptotic or WKB claim.

Run with computations/verification on PYTHONPATH. U is always the literal
pinned map. V is an explicitly auxiliary phase modification, with or without
an anisotropic row dilation. Neither comparison is substituted for U.
The matrix arithmetic and angular quadrature use mpmath (not intervals).
"""
import mpmath as mp
from replay_native_pinned_cayley_pair_probe import native


def require(ok, *msg):
    if not ok:
        raise ArithmeticError(msg)


def sq(x):
    return mp.fsum(abs(z)**2 for z in x)


def probed(T, z, a, scale, resolvent):
    n = T.rows
    basis = mp.eye(n)[:, a]
    q = mp.eye(n) - basis*basis.H
    left = basis.H*(mp.eye(n)-z*T*q)**-1
    right = (mp.eye(n)-z*q*T)**-1*basis
    f = z*(basis.H*T*right)[0]
    h = resolvent[a, a]
    rp = abs(z)*scale
    # For contraction T/scale the endpoint defect is the norm lost on
    # the dilated rows/columns, so its sign is tested independently.
    loss_l = abs(z)**2 * (scale**2*sq(left) - sq(left*T))
    loss_r = abs(z)**2 * (scale**2*sq(right) - sq(T*right))
    slack_l = 1-abs(f)**2 - (1-rp**2)*sq(left)
    slack_r = 1-abs(f)**2 - (1-rp**2)*sq(right)
    err = [abs(f-z*(left*T*basis)[0]), abs(f-(1-1/h)),
           mp.norm(right-resolvent[:, a]/h), mp.norm(left-resolvent[a, :]/h),
           abs(slack_l-loss_l), abs(slack_r-loss_r)]
    if scale == 1:
        err += [abs(slack_l), abs(slack_r)]
    require(mp.re(h) >= mp.mpf("0.5"), "diagonal resolvent", n, a)
    require(min(slack_l, slack_r) >= -mp.mpf("1e-116"), "endpoint slack", n, a)
    require(max(sq(left), sq(right)) <= 1/(1-rp**2), "endpoint norm", n, a)
    return f, left, right, max(err), slack_l


def coefficients(T, a, scale, count):
    # The normalized coefficients for T/scale have squared sum <=1:
    # each observed entry is removed before the next step.
    basis = mp.eye(T.rows)[:, a]
    values = []
    step = T/scale
    for _ in range(count):
        basis = step*basis
        values.append(basis[a])
        basis[a] = 0
    require(sq(basis)+sq(values) <= 1+mp.mpf("1e-115"), "lost norm")
    return values


def run_case(U, quasi, nodes=96, count=128):
    n = U.rows
    I = mp.eye(n)
    delta = 1/(4*mp.sqrt(n)) if quasi else mp.mpf(0)
    scale = 1+delta
    r = mp.exp(-(2 if quasi else 1)/mp.sqrt(n))
    rp = scale*r
    require(0 < r <= rp < 1, "radius", n, quasi)
    # Comparison ONLY: one row receives a phase; in the second test
    # that same row also receives the sole dilation. ||V||=scale.
    D = mp.eye(n)
    D[0, 0] = scale*mp.exp(mp.j/7)
    V = D*U
    E = V-U
    errors = [mp.norm(U.H*U-I), mp.norm(V*V.H-D*D.H),
              abs(sq(E)-abs(D[0, 0]-1)**2)]
    pref2 = 4*r*r/(n*(1-rp**2)*(1-r**2))
    bound = pref2*sq(E)
    if not quasi:
        require(pref2 <= 1, "unitary prefactor")
    strict = 0
    integral = mp.mpf(0)
    er_norm = mp.mpf(0)
    for k in range(nodes):
        z = r*mp.exp(2*mp.pi*mp.j*k/nodes)
        ru, rv = (I-z*U)**-1, (I-z*V)**-1
        er = E*ru
        er_norm += sq(er)/nodes
        for a in range(n):
            fu, fv = 1-1/ru[a, a], 1-1/rv[a, a]
            diff = fv-fu
            integral += abs(diff)**2/(n*nodes)
            require(abs(diff)**2 <= 4*r*r*sq(er[:, a])/(1-rp**2)
                    + mp.mpf("1e-116"), "pointwise HS bound", n, k, a)
            if k in (0, 7, 23, 49, 88):
                u, _, right, eu, _ = probed(U, z, a, mp.mpf(1), ru)
                v, left, _, ev, slack = probed(V, z, a, scale, rv)
                strict += int(slack > mp.mpf("1e-60"))
                errors += [eu, ev, abs(u-fu), abs(v-fv),
                           abs((v-u)-z*(left*E*right)[0])]
    require(max(errors) < mp.mpf("1e-116"), "identity failure", n, errors)
    require((strict > 0) == quasi, "strict contraction coverage")
    # Parseval gives the exact ER_U integral sq(E)/(1-r^2). At equally
    # spaced nodes only frequency differences divisible by nodes alias.
    # Cauchy on each positive shift j*nodes costs <=r^(j*nodes) times
    # the integral. The negative shifts give the same geometric budget.
    er_exact = sq(E)/(1-r*r)
    alias_er = 2*r**nodes/(1-r**nodes)*er_exact
    require(abs(er_norm-er_exact) <= alias_er+mp.mpf("1e-110"), "ER average")

    # Independent first-return recursion for the site-circle mean.
    # The difference sequence before applying rp^j is
    # b_j(V/scale) - scale^(-j)b_j(U), with l2 norm at most two.
    # Hence a tail budget 4*rp^(2*count+2), and trapezoidal alias
    # error <=8*rp^nodes/(1-rp^nodes). These analytic budgets do not
    # include rounding, and reported finite numerical values are not intervals.
    partial = mp.mpf(0)
    mass_u = mp.mpf(0)
    mass_v = mp.mpf(0)
    for a in range(n):
        cu = coefficients(U, a, 1, count)
        cv = coefficients(V, a, scale, count)
        for j, (u, v) in enumerate(zip(cu, cv), 1):
            x, y = u*r**j, v*rp**j
            partial += abs(x-y)**2/n
            mass_u += abs(x)**2/n
            mass_v += abs(y)**2/n
    tail = 4*rp**(2*count+2)
    alias = 8*rp**nodes/(1-rp**nodes)
    require(abs(integral-partial) <= alias+tail+mp.mpf("1e-110"),
            "quadrature vs recursion", n, quasi)
    require(max(partial+tail, integral+alias) < bound, "averaged HS bound", n)
    if not quasi:
        require(all(E[a,b] == 0 for a in range(1,n) for b in range(n)), "rank-one comparison", n)
        nuclear_bound = 8*r*mp.sqrt(sq(E))/(n*(1-r*r))
        require(max(partial+tail, integral+alias) < nuclear_bound,
                "averaged rank-one nuclear bound", n)
    require((mp.sqrt(mass_u)-mp.sqrt(mass_v))**2 <= partial+mp.mpf("1e-110"),
            "reverse triangle", n)
    print("N", n, "comparison", "dilated phase" if quasi else "phase only",
          "identity max", mp.nstr(max(errors), 4), "strict left", strict,
          "L2^2", mp.nstr(partial, 12), "HS upper", mp.nstr(bound, 12),
          "ratio", mp.nstr(partial/bound, 7),
          "quad diff", mp.nstr(abs(integral-partial), 4),
          "tail budget", mp.nstr(tail, 4), flush=True)


def main():
    mp.mp.dps = 135
    print("Literal tau=1e-80; 135 dps; 96 numerical angles; 128 return coefficients.")
    for n in (3, 5, 7):
        K, M = native(n, mp.mpf("1e-80"))
        U = K*M
        run_case(U, False)
        run_case(U, True)
    print("PASS: finite HS and nuclear stability diagnostics only; no monitored limit tested.")


if __name__ == "__main__":
    main()
