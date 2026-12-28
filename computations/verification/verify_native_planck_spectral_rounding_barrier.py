"""Finite numerical/exact controls, not proofs of asymptotic native gap or Sine2 laws."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction
import itertools
import json
import numpy as np


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def opnorm(A):
    return float(np.linalg.norm(A, 2)) if min(A.shape) else 0.0


def rep(U, p, q):
    out = np.ones((1, 1), dtype=complex)
    for _ in range(p):
        out = np.kron(out, U)
    for _ in range(q):
        out = np.kron(out, np.conjugate(U))
    return out


rng = np.random.default_rng(20261227)
checks = dict(rounding_cases=0, tensor_cases=0, affine_triples=0,
              conjugated_power_cases=0, lattice_cases=0,
              exact_window_cases=0)
worst = dict(unitarity=0.0, rounded_power=0.0,
             rounding_excess=0.0, tensor_excess=0.0,
             affine_excess=0.0, conjugated_power_excess=0.0)
tol = 2e-11
for n in (3, 5, 7, 9, 13, 17):
    d = 3*n//2
    for _ in range(2):
        X = rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))
        S, _ = np.linalg.qr(X)
        theta = rng.uniform(-np.pi, np.pi, size=n)
        h = np.rint(theta*d/(2*np.pi)).astype(int)
        U = (S*np.exp(1j*theta)) @ S.conj().T
        V = (S*np.exp(2j*np.pi*h/d)) @ S.conj().T
        eps = opnorm(V-U)
        err_u = max(opnorm(U.conj().T@U-np.eye(n)),
                    opnorm(V.conj().T@V-np.eye(n)))
        err_p = opnorm(np.linalg.matrix_power(V,d)-np.eye(n))
        worst["unitarity"] = max(worst["unitarity"], err_u)
        worst["rounded_power"] = max(worst["rounded_power"], err_p)
        worst["rounding_excess"] = max(worst["rounding_excess"], eps-np.pi/d)
        require(err_u < tol and err_p < tol and eps <= np.pi/d+tol,
                "spectral rounding bound")
        checks["rounding_cases"] += 1
        if n>7:
            continue
        for p,q in ((1,0),(0,1),(1,1),(2,0),(0,2),(2,1)):
            if (n>5 and p+q>2):
                continue
            W, Wt = rep(U,p,q), rep(V,p,q)
            tbound = (p+q)*eps
            terr = opnorm(Wt-W)
            worst["tensor_excess"] = max(worst["tensor_excess"],terr-tbound)
            require(terr <= tbound+tol, "representation telescoping")
            checks["tensor_cases"] += 1
            coords = np.array(list(itertools.product(range(n),repeat=p+q)))
            csum = (coords[:,:p].sum(1)-coords[:,p:].sum(1))%n
            idx = [np.flatnonzero(csum==r) for r in range(n)]
            require(all(len(ix)==n**(p+q-1) for ix in idx), "affine rank")
            for c0,c1,c2 in rng.integers(0,n,size=(8,3)):
                A = W[np.ix_(idx[c2],idx[c1])] @ W[np.ix_(idx[c1],idx[c0])]
                At = Wt[np.ix_(idx[c2],idx[c1])] @ Wt[np.ix_(idx[c1],idx[c0])]
                aerr = opnorm(At-A)
                worst["affine_excess"] = max(worst["affine_excess"],aerr-2*tbound)
                require(aerr <= 2*tbound+tol,"affine triple telescoping")
                checks["affine_triples"] += 1
            if (p+q)>2:
                continue
            phases = np.exp(2j*np.pi*csum/n)
            for j in (1,2):
                Aj, Atj = np.linalg.matrix_power(W,j), np.linalg.matrix_power(Wt,j)
                for m in (-3,0,n//2,n+1):
                    D = Aj.conj().T @ (phases[:,None]**m * Aj)
                    Dt = Atj.conj().T @ (phases[:,None]**m * Atj)
                    derr=opnorm(Dt-D)
                    worst["conjugated_power_excess"] = max(
                        worst["conjugated_power_excess"], derr-2*j*tbound)
                    require(derr <= 2*j*tbound+tol,"full conjugated power bound")
                    checks["conjugated_power_cases"] += 1

for n in range(3,1000,2):
    d=3*n//2
    a=Fraction(n,d)
    require(a>=Fraction(2,3) and a>Fraction(5,12), "forbidden gap spacing")
    for k in range(-4,5):
        require(not Fraction(1,4)<k*a<Fraction(5,12), "forbidden interval")
        checks["lattice_cases"] += 1
    w=16*max(0,1-4*abs(Fraction(d,n)-Fraction(3,2)))**2
    require(w==16*(1-Fraction(2,n))**2 and 0<w<16, "canonical window")
    checks["exact_window_cases"] += 1
print(json.dumps({"checks": checks,"worst":worst,"status":"PASS"},sort_keys=True))
