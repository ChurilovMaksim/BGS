"""Finite component verification for BGS-TRACE-2007.

Deterministic exact rational/finite residue checks plus an independent small
physical-adjoint matrix replay in double precision (N0=3, a nonnative complex
unitary with the same offset/adjoint symmetries). Enumerates both free seams,
coarse records and subrecord exclusions without using the tensor derivation.
No lower bound for the actual native gap or asymptotic conclusion is tested.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
from itertools import product
import numpy as np


def exact_checks():
    for x, y in product((F(k, 7) for k in range(-9, 10)), repeat=2):
        slack = 3*(x*x+y*y) - (x*x+(x+y)**2)
        assert slack == (x-y)**2+y*y >= 0
        assert (x*x-y*y)**2 + (2*x*y)**2 == (x*x+y*y)**2
    for a in range(3):
        pairs = [(i, j) for i in range(9) for j in range(9) if (i-j)%3 == a]
        assert len(pairs) == 27
        assert len({(i-j)%9 for i, j in pairs}) == 3
    for e in product((False, True), repeat=4):
        ie = sum((-1)**sum(s) for s in product((0, 1), repeat=4)
                 if all((not s[j]) or e[j] for j in range(4)))
        assert ie == int(not any(e))


def fixture():
    # Fixed phases and plane rotations; no RNG, zero duplicate eigenvectors
    # or appeal to a random-unitary heuristic.
    n = 3
    def rot(i, j, a, b, ph):
        mat = np.eye(n, dtype=complex)
        mat[i, i] = mat[j, j] = a
        mat[i, j] = ph*b
        mat[j, i] = -ph.conjugate()*b
        return mat
    u = np.diag([1, (5+12j)/13, (8-15j)/17])
    u = u @ rot(0, 1, 3/5, 4/5, (3+4j)/5)
    u = u @ rot(0, 2, 5/13, 12/13, (5-12j)/13)
    u = u @ rot(1, 2, 8/17, 15/17, 1j)
    np.testing.assert_allclose(u @ u.conj().T, np.eye(n), atol=1e-14)
    basis = [np.diag([1, -1, 0])/np.sqrt(2),
             np.diag([1, 1, -2])/np.sqrt(6)]
    offsets = [0, 0]
    for h in (1, 2):
        for i in range(n):
            e = np.zeros((n, n)); e[i, (i+h)%n] = 1
            basis.append(e); offsets.append(h)
    q = np.array([[np.vdot(a, u @ b @ u.conj().T) for b in basis] for a in basis])
    d = n*n-1
    np.testing.assert_allclose(q @ q.conj().T, np.eye(d), atol=1e-14)
    mats = [np.diag(np.equal(offsets, h)) @ q for h in range(n)]
    np.testing.assert_allclose(sum(a.conj().T @ a for a in mats), np.eye(d), atol=1e-14)
    np.testing.assert_allclose(sum(a @ a.conj().T for a in mats), np.eye(d), atol=1e-14)
    return n, d, q, mats


def word(mats, w):
    out = np.eye(mats[0].shape[0], dtype=complex)
    for a in w:
        out = mats[a] @ out
    return out


def op(x):
    return float(np.linalg.norm(x, 2))


def hs(x):
    return float(np.linalg.norm(x, "fro"))


def close(x, y, atol=2e-10):
    np.testing.assert_allclose(x, y, atol=atol, rtol=2e-10)


def main():
    exact_checks()
    n, d, q, mats = fixture()
    eye = np.eye(d)
    ww = list(product(range(n), repeat=2))
    W = {v:word(mats, v) for v in ww}
    close(sum(hs(w)**2 for w in W.values()), d)
    swap = np.eye(d*d).reshape(d, d, d, d).transpose(1, 0, 2, 3).reshape(d*d, d*d)
    b1, b2 = q, q@q
    C = swap @ np.kron(b1, b2)
    full_words = list(product(range(n), repeat=3))
    B = {u:word(mats, u) for u in full_words}
    VV = np.kron(q, q)
    S = {a:sum(np.kron(mats[x], mats[(x-a)%n]) for x in range(n)) for a in range(n)}
    Tplus = sum(np.kron(a, a.conj()) for a in mats)
    omega = eye.ravel()/np.sqrt(d)
    proj = np.outer(omega, omega)
    close(Tplus @ omega, omega)
    close(Tplus.conj().T @ omega, omega)
    assert op(S[0] @ omega) < 0.99  # wrong sign cannot preserve this vector
    # Unread probes p,s on the two ends of the gap; arbitrary affine AND
    # nonlinear bijections on the whole exterior can entangle both readouts.
    def phi(w):
        p, s = w
        return ((s+1)%n, (p+s*s)%n)
    assert len({phi(w) for w in ww}) == n*n
    checks = 0
    nonzero_signed_fixtures = 0
    sieved_nonzero = 0
    for alpha in ((0,0,0), (0,1,2), (1,2,1)):
        hidden = S[alpha[2]] @ S[alpha[1]] @ S[alpha[0]]
        eps = op(hidden)
        assert eps <= 1+1e-12
        full_pairs = [(u, tuple((x-a)%n for x,a in zip(u,alpha))) for u in full_words]
        variations = 0.0
        for w in ww:
            for v in ww:
                p, s = w; z, t = v
                yp, ys = np.kron(mats[p],mats[z]), np.kron(mats[s],mats[t])
                fold = np.trace(C @ ys @ hidden @ yp)
                brute = 0j; distinct = 0j; direct_ie = 0j
                for u,vh in full_pairs:
                    xw, yw = (p,)+u+(s,), (z,)+vh+(t,)
                    aa = mats[s] @ B[u] @ mats[p]
                    bb = mats[t] @ B[vh] @ mats[z]
                    score = np.trace(b2 @ bb @ b1 @ aa)
                    brute += score
                    ev = (not any(xw), not any(yw), xw==yw,
                          all((x+y)%n==0 for x,y in zip(xw,yw)))
                    if not any(ev):
                        distinct += score
                    mult = sum((-1)**sum(h) for h in product((0,1), repeat=4)
                               if all((not h[j]) or ev[j] for j in range(4)))
                    direct_ie += mult*score
                close(brute, fold)
                close(distinct, direct_ie)
                bound = eps*hs(mats[p])*hs(mats[s])*hs(mats[z])*hs(mats[t])
                assert abs(fold) <= bound + 2e-12
                nonzero_signed_fixtures += int(abs(fold)>1e-8)
                sieved_nonzero += int(abs(distinct)>1e-8)
                if v == phi(w):
                    variations += abs(fold)
                checks += 1
        assert variations <= eps*d*d + 2e-10
    assert nonzero_signed_fixtures and sieved_nonzero
    # Three-target comparison including actual nested subprojections.
    # Parent R_j and nested E_j live in the two-tape offset basis.
    proj_a = [a @ q.conj().T for a in mats]
    for al in product(range(n), repeat=3):
        P = [S[a] @ VV.conj().T for a in al]
        big = op(P[2] @ VV @ P[1] @ VV @ P[0])
        for h in (0, 1):
            E = [sum((np.kron(proj_a[x], proj_a[(x-a)%n])
                      for x in range(n) if (x-i)%n!=h), np.zeros_like(VV))
                 for i,a in enumerate(al)]
            small = op(E[2] @ VV @ E[1] @ VV @ E[0])
            assert 1-small**2 >= (1-big**2)/3 - 3e-12
    # TV identities: brute hidden record sums vs independent tensor trace.
    # Missing gap of length 3, 2 visible dates.
    hp = np.linalg.matrix_power(Tplus,3)
    hm = np.linalg.matrix_power(S[0],3)
    tv_s = tv_p = 0.0
    for v in ww:
        z = np.array([np.trace(B[u]@W[v]) for u in full_words])
        p = sum(abs(z)**2); s = sum(z*z)
        born = hs(W[v])**2/d
        ps = np.trace(hp @ np.kron(W[v], W[v].conj()))
        ss = np.trace(hm @ np.kron(W[v], W[v]))
        close(p,ps); close(s,ss); close(born,np.vdot(omega,np.kron(W[v],W[v].conj())@omega))
        tv_s += abs(s); tv_p += abs(p-born)
    assert tv_s <= d*d*op(hm)+2e-10
    assert tv_p <= d*d*op(hp-proj)+2e-10
    # Long blind interval in this fixture: stationarity for positive square,
    # cancellation for signed square. A sign reversal would fail this test.
    gl = 2048
    lp = np.linalg.matrix_power(Tplus,gl); lm = np.linalg.matrix_power(S[0],gl)
    gap_err = (op(lp-proj), op(lm))
    assert max(gap_err) < 1e-8
    # Removing the gap/data-independence assumption is false already for a
    # two-state identity propagator: every constant record has phase 1,
    # even if arbitrarily many dates are unread. No spectral gap applies.
    toy = [np.diag([1.,0.]),np.diag([0.,1.])]
    z = [np.trace(word(toy,v)) for v in product(range(2),repeat=5)]
    assert sum(abs(i)**2 for i in z)==sum(i*i for i in z)==2
    print("PASS exact loss/IE/coarse cardinality; signed vs conjugate gap;")
    print(f"PASS {checks} folded seam/readout identities, nested losses, nonlinear exterior graph and TV bounds;")
    print("PASS long hidden transfer and identity-propagator counterexample;")
    print("scope: exact rational constituent checks and finite double-precision nonnative adjoint fixture, no asymptotic proof.")


if __name__ == "__main__":
    main()
